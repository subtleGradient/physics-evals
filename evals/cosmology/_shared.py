"""Loading and reduction shared by the cosmology evals.

Supernova compilations   pantheonplus(ctx), des_sn5yr(ctx), des_dovekie(ctx), union3(ctx)
                         each returns {"z_cmb", "z_hel", "mu", "cov", ...} following the
                         compilation's own cosmology-fit recipe (documented per loader)
Node compression         compress_to_nodes(sample, first_node): a compilation reduced,
                         linearly and with its full covariance, to distance moduli at a
                         few redshift nodes -- the form in which Union3 is published
BAO                      bao_gaussian(mean_path, cov_path)
Cosmic chronometers      chronometers(ctx)

Large matrices are parsed once and cached as .npy under .cache/cosmology/,
keyed by the sha256 of the source file.
"""
import csv
import gzip
import hashlib
import os
from pathlib import Path

import numpy as np
import yaml
from scipy import linalg

CACHE = Path(__file__).resolve().parents[2] / ".cache" / "cosmology"

PANTHEONPLUS = "16_datasets-cosmology-galaxies/cosmology/pantheonplus"
DES_SN5YR = "18_datasets-cosmology-addendum/cosmology-addendum/des-sn5yr/original-1.3"
DES_DOVEKIE = "18_datasets-cosmology-addendum/cosmology-addendum/des-sn5yr/dovekie-main"

PANTHEONPLUS_Z_MIN = 0.01      # Brout et al. 2022, Fig. 16: nominal minimum redshift of fits without SH0ES
DES_Z_MIN = 0.025              # Vincenzi et al. 2024, Sec. 2: low-redshift sample restricted to z > 0.025


# ---- cache ------------------------------------------------------------------------------------

def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 22), b""):
            digest.update(block)
    return digest.hexdigest()


def cached_matrix(source, tag, compute):
    """compute(source) -> array, stored as .cache/cosmology/<tag>-<sha256 prefix of source>.npy."""
    target = CACHE / f"{tag}-{sha256_of(source)[:16]}.npy"
    if target.exists():
        return np.load(target)
    matrix = np.asarray(compute(source), dtype=float)
    try:
        CACHE.mkdir(parents=True, exist_ok=True)
        temporary = target.with_name(f"{target.name}.{os.getpid()}.tmp")
        with open(temporary, "wb") as handle:
            np.save(handle, matrix)
        os.replace(temporary, target)
    except OSError:
        pass                    # a read-only tree still gets the data, only slower
    return matrix


def _square_from_column(path):
    """Text file: first line n, then n*n numbers (the SNANA / CosmoSIS covariance format)."""
    opener = gzip.open if str(path).endswith(".gz") else open
    with opener(path, "rt") as handle:
        values = np.loadtxt(handle)
    n = int(values[0])
    if values.size != n * n + 1:
        raise ValueError(f"{path}: expected {n * n + 1} numbers, found {values.size}")
    return values[1:].reshape(n, n)


def _symmetric(matrix):
    return 0.5 * (matrix + matrix.T)


# ---- supernova compilations -------------------------------------------------------------------

def _pantheonplus_table(ctx):
    """(columns as float arrays by name, names, full 1701 x 1701 STAT+SYS covariance)."""
    table = ctx.uploads(f"{PANTHEONPLUS}/Pantheon+SH0ES.dat")
    with open(table, encoding="ascii") as handle:
        header = handle.readline().split()
        rows = [line.split() for line in handle if line.strip()]
    column = {name: index for index, name in enumerate(header)}
    wanted = ("zHD", "zHEL", "m_b_corr", "IS_CALIBRATOR", "USED_IN_SH0ES_HF", "CEPH_DIST")
    columns = {name: np.array([float(row[column[name]]) for row in rows]) for name in wanted}
    names = [row[column["CID"]] for row in rows]
    cov = cached_matrix(ctx.uploads(f"{PANTHEONPLUS}/Pantheon+SH0ES_STAT+SYS.cov"), "pantheonplus-statsys", _square_from_column)
    if cov.shape[0] != len(rows):
        raise ValueError("Pantheon+ table and covariance disagree in length")
    return columns, names, cov


def pantheonplus(ctx):
    """Pantheon+ as its authors fit cosmology without the SH0ES calibrators.

    Brout et al. 2022 (arXiv:2202.04077): chi2 = dD^T C_stat+syst^-1 dD (Eq. 9-10), with the
    peculiar-velocity-corrected CMB-frame redshift zHD in the model distance (Sec. 3.1.2), the
    heliocentric redshift in the (1+z) factor, the standardized magnitude m_b_corr as data with
    the absolute magnitude free, and zHD > 0.01 (Fig. 16).  That keeps 1590 of 1701 light
    curves; the ten light curves of Cepheid-host supernovae above the cut stay in as ordinary
    Hubble-flow objects, as in the public likelihood.
    """
    columns, names, cov = _pantheonplus_table(ctx)
    z_cmb, z_hel, magnitude = columns["zHD"], columns["zHEL"], columns["m_b_corr"]
    keep = z_cmb > PANTHEONPLUS_Z_MIN
    return {"name": "Pantheon+", "z_cmb": z_cmb[keep], "z_hel": z_hel[keep], "mu": magnitude[keep],
            "cov": _symmetric(cov[np.ix_(keep, keep)]), "rows_total": len(names),
            "calibrators_kept": int(np.sum(columns["IS_CALIBRATOR"][keep] > 0)),
            "unique_sne": len({name for name, kept in zip(names, keep) if kept})}


def des_sn5yr(ctx):
    """DES-SN5YR, release 1.3, as in the collaboration's likelihood.

    Vincenzi et al. 2024 (arXiv:2401.02945); README of the release: distances MU against zHD,
    (1 + zHEL) in the luminosity distance, covariance = STAT+SYS.txt.gz (systematics only) plus
    MUERR_FINAL^2 on the diagonal, absolute offset marginalised.  All 1829 supernovae.
    """
    with open(ctx.uploads(f"{DES_SN5YR}/DES-SN5YR_HD.csv"), encoding="ascii", newline="") as handle:
        rows = list(csv.DictReader(handle))
    number = lambda name: np.array([float(row[name]) for row in rows])  # noqa: E731
    systematics = cached_matrix(ctx.uploads(f"{DES_SN5YR}/STAT+SYS.txt.gz"), "des-sn5yr-sys", _square_from_column)
    if systematics.shape[0] != len(rows):
        raise ValueError("DES-SN5YR table and covariance disagree in length")
    cov = _symmetric(systematics) + np.diag(number("MUERR_FINAL") ** 2)
    return {"name": "DES-SN5YR", "z_cmb": number("zHD"), "z_hel": number("zHEL"), "mu": number("MU"), "cov": cov,
            "rows_total": len(rows), "low_z": int(np.sum(number("IDSURVEY") != 10))}


def _dovekie_covariance(path):
    """The release stores the INVERSE of the stat+sys covariance, upper triangle, row-major."""
    archive = np.load(path)
    n = int(np.asarray(archive["nsn"]).ravel()[0])
    upper = np.asarray(archive["cov"], dtype=float)
    if upper.size != n * (n + 1) // 2:
        raise ValueError(f"{path}: {upper.size} numbers for n = {n}")
    inverse = np.zeros((n, n))
    inverse[np.triu_indices(n)] = upper
    inverse = inverse + np.triu(inverse, 1).T
    return _symmetric(np.linalg.inv(inverse))


def des_dovekie(ctx):
    """DES-SN5YR re-analysed with the Dovekie calibration (Popovic et al., arXiv:2511.07517).

    Same recipe as the collaboration's likelihood file shipped with the release
    (DES-Dovekie-SN_Likelihood.py): MU against zHD, (1 + zHEL)(1 + zHD) D_A, all rows with
    zHD > 0, covariance = inverse of the released inverse STAT+SYS matrix.  1820 supernovae.
    """
    columns, rows = None, []
    with open(ctx.uploads(f"{DES_DOVEKIE}/DES-Dovekie_HD.csv"), encoding="ascii") as handle:
        for line in handle:
            if line.startswith("VARNAMES:"):
                columns = line.split()[1:]
            elif line.startswith("SN:"):
                rows.append(line.split()[1:])
    column = {name: index for index, name in enumerate(columns)}
    number = lambda name: np.array([float(row[column[name]]) for row in rows])  # noqa: E731
    cov = cached_matrix(ctx.uploads(f"{DES_DOVEKIE}/STAT+SYS.npz"), "des-dovekie-statsys", _dovekie_covariance)
    if cov.shape[0] != len(rows):
        raise ValueError("DES-Dovekie table and covariance disagree in length")
    return {"name": "DES-Dovekie", "z_cmb": number("zHD"), "z_hel": number("zHEL"), "mu": number("MU"), "cov": cov,
            "rows_total": len(rows), "low_z": int(np.sum(number("IDSURVEY") != 10))}


def union3(ctx):
    """Union3 / UNITY1.5 spline-interpolated distance moduli: 22 nodes and their covariance.

    Rubin et al. 2023 (arXiv:2311.12098), Sec. 5.1: the published product is already a node
    compression (perturbations about flat LCDM with Omega_m = 0.3, second-order spline).
    """
    nodes, moduli = [], []
    for line in ctx.data("union3/lcparam_full.txt").read_text().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        fields = line.split()
        nodes.append(float(fields[1]))
        moduli.append(float(fields[4]))
    cov = _square_from_column(ctx.data("union3/mag_covmat.txt"))
    nodes = np.array(nodes)
    return {"name": "Union3", "z_cmb": nodes, "z_hel": nodes.copy(), "mu": np.array(moduli), "cov": _symmetric(cov)}


def sn_case(sample, case_id, meta=None):
    """One case: the whole compilation, one covariance, the additive constant profiled."""
    return {
        "id": case_id,
        "inputs": {"z_cmb": sample["z_cmb"].tolist(), "z_hel": sample["z_hel"].tolist()},
        "targets": {"mu_mag": sample["mu"].tolist()},
        "cov": {"mu_mag": sample["cov"]},
        "free_offset": {"mu_mag": True},
        "meta": dict(meta or {}, points=int(sample["mu"].size)),
    }


# ---- node compression -------------------------------------------------------------------------

NODE_STEP_LOW, NODE_SWITCH, NODE_STEP_HIGH, NODE_MIN_COUNT = 0.05, 0.8, 0.1, 10


def union3_style_nodes(z, first):
    """The node rule of Rubin et al. 2023, Sec. 5.1, applied to another compilation.

    "Redshift nodes in steps of 0.05 up to z = 0.8, then redshift steps of 0.1 (or every 10
    SNe, whichever is greater in redshift)."  Two things that rule leaves open are fixed here:
    the first node is the compilation's own lower redshift cut, and the last node is the
    redshift of the most distant supernova, merged with its predecessor if fewer than ten
    supernovae would lie between them.
    """
    z = np.sort(np.asarray(z, dtype=float))
    top = float(z[-1])
    nodes = [float(first)]
    steps = int(round(NODE_SWITCH / NODE_STEP_LOW))
    nodes += [round(NODE_STEP_LOW * k, 10) for k in range(1, steps + 1) if first + 1e-9 < NODE_STEP_LOW * k < top]
    while top > NODE_SWITCH:
        above = z[z > nodes[-1]]
        candidate = max(nodes[-1] + NODE_STEP_HIGH, float(above[min(NODE_MIN_COUNT, above.size) - 1]))
        if candidate >= top:
            break
        nodes.append(candidate)
    if np.sum(z > nodes[-1]) < NODE_MIN_COUNT and len(nodes) > 1:
        nodes.pop()
    nodes.append(top)
    return np.array(nodes)


def interpolation_matrix(z, nodes):
    """Piecewise-linear interpolation in z from node values to each supernova."""
    lower = np.clip(np.searchsorted(nodes, z, side="right") - 1, 0, nodes.size - 2)
    weight = (z - nodes[lower]) / (nodes[lower + 1] - nodes[lower])
    matrix = np.zeros((z.size, nodes.size))
    rows = np.arange(z.size)
    matrix[rows, lower] = 1.0 - weight
    matrix[rows, lower + 1] = weight
    return matrix


def compress_to_nodes(sample, first_node):
    """Generalised-least-squares compression of a compilation to distance moduli at nodes.

    Model of the data, with no cosmology in it:

        mu_i - 5 log10[(1 + z_hel,i)/(1 + z_cmb,i)] = 5 log10(z_i) + sum_k A_ik d_k,

    where z_i is z_cmb, A interpolates linearly in z between the nodes and d_k = mu(z_k) -
    5 log10(z_k).  Subtracting 5 log10(z), Hubble's law itself, leaves a function that is
    linear in z at small z for every theory with a Hubble law, so that linear interpolation
    is accurate.  The estimate and its covariance are

        d = (A^T C^-1 A)^-1 A^T C^-1 y,      Cov(d) = (A^T C^-1 A)^-1,

    and the node moduli are mu_k = d_k + 5 log10(z_k) with the same covariance.  For a theory
    whose mu(z) - 5 log10(z) is piecewise linear on the nodes, chi2 against the full
    compilation equals chi2 against the nodes plus the constant chi2_min returned here.
    """
    z, nodes = sample["z_cmb"], union3_style_nodes(sample["z_cmb"], first_node)
    design = interpolation_matrix(z, nodes)
    data = sample["mu"] - 5.0 * np.log10((1.0 + sample["z_hel"]) / (1.0 + z)) - 5.0 * np.log10(z)
    factor = linalg.cho_factor(sample["cov"])
    weighted = linalg.cho_solve(factor, design)
    normal = _symmetric(design.T @ weighted)
    normal_factor = linalg.cho_factor(normal)
    estimate = linalg.cho_solve(normal_factor, weighted.T @ data)
    cov = _symmetric(linalg.cho_solve(normal_factor, np.eye(nodes.size)))
    residual = data - design @ estimate
    return {"name": f"{sample['name']} nodes", "z_cmb": nodes, "z_hel": nodes.copy(),
            "mu": estimate + 5.0 * np.log10(nodes), "cov": cov,
            "chi2_min": float(residual @ linalg.cho_solve(factor, residual)),
            "counts": np.histogram(z, nodes)[0].tolist(), "points_compressed": int(z.size)}


SHOES_Z_MIN = 0.023            # Brout et al. 2022, Sec. 1 and 4.2: the SH0ES Hubble-flow sample is 0.023 < z < 0.15


def distance_ladder_nodes(ctx):
    """Cepheid-calibrated absolute distance moduli of the SH0ES Hubble-flow supernovae, at nodes.

    The likelihood is the one of Brout et al. 2022, Eq. 14-15: for a supernova in a Cepheid host
    the residual is m - M - mu_Cepheid, for a Hubble-flow supernova m - M - mu_model(z), with
    one absolute magnitude M and the STAT+SYS covariance, which extends to the calibrators and
    contains the covariance of the Cepheid host distances.  Rows: the 277 light curves flagged
    USED_IN_SH0ES_HF (0.023 < z < 0.15) and the 77 flagged IS_CALIBRATOR.

    The Hubble-flow part is reduced to nodes exactly as in compress_to_nodes, now with M as one
    more unknown tied down by the calibrators:

        Hubble flow:  m_i - 5 log10[(1 + z_hel,i)/(1 + z_i)] - 5 log10(z_i) = M + sum_k A_ik d_k
        calibrators:  m_c - mu_Cepheid,c                                    = M

    Generalised least squares for (M, d); the node moduli mu_k = d_k + 5 log10(z_k) are absolute,
    5 log10(d_L / 10 pc), and their covariance (M marginalised) carries the calibration
    uncertainty as a common mode.
    """
    columns, _, cov = _pantheonplus_table(ctx)
    flow, calibrator = columns["USED_IN_SH0ES_HF"] > 0, columns["IS_CALIBRATOR"] > 0
    if np.any(flow & calibrator):
        raise ValueError("a light curve is flagged both Hubble-flow and calibrator")
    rows = np.concatenate([np.flatnonzero(flow), np.flatnonzero(calibrator)])
    covariance = _symmetric(cov[np.ix_(rows, rows)])
    z, z_hel = columns["zHD"][flow], columns["zHEL"][flow]
    nodes = union3_style_nodes(z, SHOES_Z_MIN)
    n_flow, n_cal = int(flow.sum()), int(calibrator.sum())
    design = np.zeros((n_flow + n_cal, 1 + nodes.size))
    design[:, 0] = 1.0
    design[:n_flow, 1:] = interpolation_matrix(z, nodes)
    data = np.concatenate([columns["m_b_corr"][flow] - 5.0 * np.log10((1.0 + z_hel) / (1.0 + z)) - 5.0 * np.log10(z),
                           columns["m_b_corr"][calibrator] - columns["CEPH_DIST"][calibrator]])
    factor = linalg.cho_factor(covariance)
    weighted = linalg.cho_solve(factor, design)
    normal_factor = linalg.cho_factor(_symmetric(design.T @ weighted))
    estimate = linalg.cho_solve(normal_factor, weighted.T @ data)
    full = _symmetric(linalg.cho_solve(normal_factor, np.eye(1 + nodes.size)))
    residual = data - design @ estimate
    return {"name": "SH0ES distance ladder nodes", "z_cmb": nodes, "z_hel": nodes.copy(),
            "mu": estimate[1:] + 5.0 * np.log10(nodes), "cov": full[1:, 1:],
            "absolute_magnitude": float(estimate[0]), "absolute_magnitude_sigma": float(np.sqrt(full[0, 0])),
            "chi2_min": float(residual @ linalg.cho_solve(factor, residual)),
            "counts": np.histogram(z, nodes)[0].tolist(), "hubble_flow": n_flow, "calibrators": n_cal,
            "rows": {"z_cmb": z, "z_hel": z_hel, "m_flow": columns["m_b_corr"][flow],
                     "calibrator_offset": columns["m_b_corr"][calibrator] - columns["CEPH_DIST"][calibrator], "cov": covariance}}


def compress_to_nodes_cached(sample, first_node):
    """compress_to_nodes, remembered under .cache/ by a digest of the data and of this file."""
    digest = hashlib.sha256(Path(__file__).read_bytes())
    digest.update(repr(float(first_node)).encode())
    for key in ("z_cmb", "z_hel", "mu", "cov"):
        digest.update(np.ascontiguousarray(sample[key], dtype=float).tobytes())
    target = CACHE / f"nodes-{digest.hexdigest()[:20]}.npz"
    if target.exists():
        with np.load(target) as stored:
            return {"name": f"{sample['name']} nodes", "z_cmb": stored["z"], "z_hel": stored["z"].copy(), "mu": stored["mu"],
                    "cov": stored["cov"], "chi2_min": float(stored["chi2_min"]), "counts": stored["counts"].tolist(),
                    "points_compressed": int(stored["points"])}
    nodes = compress_to_nodes(sample, first_node)
    try:
        CACHE.mkdir(parents=True, exist_ok=True)
        temporary = target.with_name(f"{target.name}.{os.getpid()}.tmp")
        with open(temporary, "wb") as handle:
            np.savez(handle, z=nodes["z_cmb"], mu=nodes["mu"], cov=nodes["cov"], chi2_min=nodes["chi2_min"],
                     counts=np.array(nodes["counts"]), points=nodes["points_compressed"])
        os.replace(temporary, target)
    except OSError:
        pass
    return nodes


def profiled_chi2(residual, cov):
    """chi2 of a residual vector after profiling one additive constant (as the scorer does)."""
    factor = linalg.cho_factor(cov)
    ones = np.ones_like(residual)
    solved_r, solved_1 = linalg.cho_solve(factor, residual), linalg.cho_solve(factor, ones)
    shifted = residual - (ones @ solved_r) / (ones @ solved_1)
    return float(shifted @ linalg.cho_solve(factor, shifted))


# ---- baryon acoustic oscillations -------------------------------------------------------------

BAO_NAMES = {"DM_over_rs": "DM_over_rd", "DH_over_rs": "DH_over_rd", "DV_over_rs": "DV_over_rd"}


def bao_gaussian(mean_path, cov_path):
    """A Gaussian BAO summary in the CosmoMC/cobaya format: rows 'z value quantity' and a covariance.

    The files call the ruler r_s; it is the sound horizon at the drag epoch, r_d.
    """
    z, value, quantity = [], [], []
    for line in Path(mean_path).read_text().splitlines():
        if line.startswith("#") or not line.strip():
            continue
        fields = line.split()
        z.append(float(fields[0]))
        value.append(float(fields[1]))
        quantity.append(BAO_NAMES[fields[2]])
    cov = np.atleast_2d(np.loadtxt(cov_path))
    if cov.shape != (len(z), len(z)):
        raise ValueError(f"{cov_path}: covariance {cov.shape} for {len(z)} measurements")
    return {"z_eff": np.array(z), "value": np.array(value), "quantity": quantity, "cov": _symmetric(cov)}


def bao_join(blocks):
    """Statistically independent blocks stacked into one vector with a block-diagonal covariance."""
    return {"z_eff": np.concatenate([block["z_eff"] for block in blocks]),
            "value": np.concatenate([block["value"] for block in blocks]),
            "quantity": [name for block in blocks for name in block["quantity"]],
            "cov": linalg.block_diag(*[block["cov"] for block in blocks])}


def bao_case(block, case_id, meta=None):
    """One case for the whole survey: a single free scale (the ruler) has to serve every point."""
    return {
        "id": case_id,
        "inputs": {"z_eff": block["z_eff"].tolist(), "quantity": list(block["quantity"])},
        "targets": {"distance_over_rd": block["value"].tolist()},
        "cov": {"distance_over_rd": block["cov"]},
        "free_offset": {"distance_over_rd": True},
        "meta": dict(meta or {}, points=int(block["value"].size)),
    }


def grid_correlation(path):
    """Correlation coefficient of a likelihood tabulated as rows (x, y, likelihood)."""
    x, y, weight = np.loadtxt(path, unpack=True)
    weight = weight / weight.sum()
    mean_x, mean_y = weight @ x, weight @ y
    var_x, var_y = weight @ (x - mean_x) ** 2, weight @ (y - mean_y) ** 2
    return float(weight @ ((x - mean_x) * (y - mean_y)) / np.sqrt(var_x * var_y))


def sdss_eboss(ctx):
    """The SDSS-I to -IV BAO-only measurements that have a Gaussian summary: 13 numbers at 6 redshifts.

    BOSS DR12 (z = 0.38, 0.51), eBOSS LRG (0.698) and eBOSS quasars (1.48) come with mean and
    covariance files.  The Main Galaxy Sample (0.15) and the two Lyman-alpha measurements (2.33)
    are the Gaussian approximations printed in Table III of arXiv:2007.08991, typed in
    data/sdss-bao/eboss_dr16_table3.yaml; the D_M-D_H correlation of each Lyman-alpha
    measurement, which the table does not give, is the correlation coefficient of its published
    likelihood grid.  The emission-line galaxies (0.85) are left out: their likelihood is not
    Gaussian and a Gaussian scorer would misrepresent it.
    """
    typed = yaml.safe_load(ctx.data("sdss-bao/eboss_dr16_table3.yaml").read_text())["measurements"]

    def typed_block(tracer, correlation=0.0):
        rows = [row for row in typed if row["tracer"] == tracer]
        sigma = np.array([row["sigma"] for row in rows])
        cov = np.diag(sigma ** 2)
        if len(rows) == 2:
            cov[0, 1] = cov[1, 0] = correlation * sigma[0] * sigma[1]
        return {"z_eff": np.array([row["z_eff"] for row in rows]), "value": np.array([row["value"] for row in rows]),
                "quantity": [row["quantity"] for row in rows], "cov": cov}

    data = lambda name: ctx.data(f"sdss-bao/{name}")  # noqa: E731
    blocks = [
        ("MGS", typed_block("MGS")),
        ("BOSS DR12", bao_gaussian(data("sdss_DR12_LRG_BAO_DMDH.dat"), data("sdss_DR12_LRG_BAO_DMDH_covtot.txt"))),
        ("eBOSS LRG", bao_gaussian(data("sdss_DR16_LRG_BAO_DMDH.dat"), data("sdss_DR16_LRG_BAO_DMDH_covtot.txt"))),
        ("eBOSS QSO", bao_gaussian(data("sdss_DR16_QSO_BAO_DMDH.txt"), data("sdss_DR16_QSO_BAO_DMDH_covtot.txt"))),
        ("Lya-Lya", typed_block("Lya-Lya", grid_correlation(data("sdss_DR16_LYAUTO_BAO_DMDHgrid.txt")))),
        ("Lya-Quasar", typed_block("Lya-Quasar", grid_correlation(data("sdss_DR16_LYxQSO_BAO_DMDHgrid.txt")))),
    ]
    joined = bao_join([block for _, block in blocks])
    joined["tracers"] = [name for name, block in blocks for _ in block["quantity"]]
    return joined


# ---- CMB temperature at z > 0 -------------------------------------------------------------------

def cmb_temperature_cases(ctx):
    """Cases for T_CMB(z): statistically independent blocks of data/cmb-temperature/tcmb_measurements.csv.

    planck-sz   one case, 18 redshift bins: statistical errors on the diagonal plus the systematic
                error, "fully correlated from one redshift bin to the next" (Hurier et al. 2014, Table 4)
    spt-sz      one case, 12 bins, diagonal (no covariance is given in the compilation)
    absorber    one case per absorption system
    Asymmetric errors are symmetrised to the mean of the upper and lower error; the eval says so
    and uses a chi2-per-degree-of-freedom verdict for that reason.
    """
    lines = [line for line in ctx.data("cmb-temperature/tcmb_measurements.csv").read_text().splitlines() if not line.startswith("#")]
    rows = list(csv.DictReader(lines))
    number = lambda row, key: float(row[key])  # noqa: E731
    cases = []
    for group in ("planck-sz", "spt-sz"):
        block = [row for row in rows if row["group"] == group]
        statistical = np.array([0.5 * (number(row, "err_plus_K") + number(row, "err_minus_K")) for row in block])
        systematic = np.array([number(row, "err_sys_K") for row in block])
        cases.append({"id": group,
                      "inputs": {"z": [number(row, "z") for row in block]},
                      "targets": {"T_K": [number(row, "T_K") for row in block]},
                      "cov": {"T_K": np.diag(statistical ** 2) + np.outer(systematic, systematic)},
                      "meta": {"points": len(block), "method": block[0]["method"], "source": block[0]["source"]}})
    for row in rows:
        if row["group"] != "absorber":
            continue
        cases.append({"id": row["id"],
                      "inputs": {"z": [number(row, "z")]},
                      "targets": {"T_K": [number(row, "T_K")]},
                      "sigma": {"T_K": [0.5 * (number(row, "err_plus_K") + number(row, "err_minus_K"))]},
                      "meta": {"points": 1, "method": row["method"], "source": row["source"],
                               "err_plus_K": number(row, "err_plus_K"), "err_minus_K": number(row, "err_minus_K")}})
    return cases


# ---- cosmic chronometers ----------------------------------------------------------------------

def chronometers(ctx):
    """Moresco's 15 differential-age measurements with the covariance of Moresco et al. 2020.

    Exactly the recipe of the authors' notebook (CCcovariance/examples/CC_covariance.ipynb):

        Cov = diag(errHz^2) + Cov_IMF + Cov_SPS(odd one out),
        Cov_X,ij = H_i f_X(z_i) H_j f_X(z_j),

    with the fractional systematic f_X(z) interpolated linearly from data_MM20.dat (percent),
    held constant outside its redshift range.  errHz already contains the statistical and
    metallicity terms.  H(z) here are the values obtained with the BC03 population models.
    """
    table = np.genfromtxt(ctx.data("cosmic-chronometers/HzTable_MM_BC03.dat"), delimiter=",", comments="#", usecols=(0, 1, 2))
    references = [line.split(",")[5].strip() for line in ctx.data("cosmic-chronometers/HzTable_MM_BC03.dat").read_text().splitlines()
                  if line.strip() and not line.startswith("#")]
    model = np.loadtxt(ctx.data("cosmic-chronometers/data_MM20.dat"))
    z, hubble, error = table[:, 0], table[:, 1], table[:, 2]
    imf = np.interp(z, model[:, 0], model[:, 1]) / 100.0
    sps_odd_one_out = np.interp(z, model[:, 0], model[:, 4]) / 100.0
    cov = np.diag(error ** 2) + np.outer(hubble * imf, hubble * imf) + np.outer(hubble * sps_odd_one_out, hubble * sps_odd_one_out)
    return {"z": z, "H": hubble, "cov": cov, "error_diagonal": error, "references": references}
