"""One case: the ratio of lensing mass to dynamical mass of SLACS early-type lens galaxies,
in five bins of lens redshift.

Per lens, the published tables give the velocity dispersion sigma_SIE of the
singular isothermal ellipsoid that reproduces the Einstein radius (light
bending) and the central stellar velocity dispersion sigma_* (motion of
matter).  For an isothermal galaxy in which light and matter respond to the
same potential as in general relativity the two are equal.  The mass ratio is

    (sigma_SIE / sigma_*)^2  =  lensing mass / dynamical mass .
"""
import math

import numpy as np
from scipy.optimize import brentq

N_BINS = 5


def read_tables(path):
    """{table name: (columns, rows)} of a VizieR TSV file with several tables."""
    tables, name, columns = {}, None, None
    for line in path.read_text().splitlines():
        if line.startswith("#Table"):
            name, columns = line.split("\t")[1].rstrip(":"), None
            tables[name] = ([], [])
            continue
        if line.startswith("#") or not line.strip() or name is None:
            continue
        fields = line.split("\t")
        if columns is None:
            columns = [field.strip() for field in fields]
            tables[name] = (columns, [])
            continue
        if not fields[0].strip() or set(line.replace("\t", "")) <= set("- "):
            continue                                       # units row and dashed row
        tables[name][1].append([field.strip() for field in fields])
    return tables


def lenses(ctx):
    columns, rows = read_tables(ctx.data("slacs/Treu2009_SLACS-VIII.tsv"))["J_ApJ_690_670_table1"]
    col = {name: index for index, name in enumerate(columns)}
    raw_columns, raw_rows = read_tables(ctx.data("slacs/Bolton2008_SLACS-V.tsv"))["J_ApJ_682_964_table4"]
    raw_col = {name: index for index, name in enumerate(raw_columns)}
    raw = {row[raw_col["Name"]]: row[raw_col["sigma"]] for row in raw_rows}
    chosen = []
    for row in rows:
        if not row[col["sig*"]] or not row[col["sigSIE"]]:
            continue
        chosen.append({"name": row[col["Lens"]], "z": float(row[col["zL"]]), "sigma": float(row[col["sig*"]]),
                       "e_sigma": float(row[col["e_sig*"]]), "sigma_sie": float(row[col["sigSIE"]]),
                       "sigma_raw": float(raw[row[col["Lens"]]]) if raw.get(row[col["Lens"]]) else None})
    return chosen


def build(ctx):
    sample = lenses(ctx)
    sigma = np.array([lens["sigma"] for lens in sample])
    redshift = np.array([lens["z"] for lens in sample])
    y = 2.0 * np.log([lens["sigma_sie"] / lens["sigma"] for lens in sample])          # ln(mass ratio)
    error = 2.0 * np.array([lens["e_sigma"] / lens["sigma"] for lens in sample])

    # Galaxy-to-galaxy scatter beyond the measurement errors (departures from an isothermal, isotropic
    # galaxy): the value that makes chi-squared about the weighted mean equal to N - 1.
    def excess(scatter):
        weight = 1.0 / (error ** 2 + scatter ** 2)
        mean = (weight * y).sum() / weight.sum()
        return (weight * (y - mean) ** 2).sum() - (y.size - 1)
    intrinsic = brentq(excess, 0.0, 1.0)

    # Systematic of the population mean: as large as the aperture correction the authors applied to the
    # measured dispersions (ln of corrected over uncorrected, squared for the mass), averaged over the lenses.
    corrections = [2.0 * math.log(lens["sigma"] / lens["sigma_raw"]) for lens in sample if lens["sigma_raw"]]
    systematic = float(np.mean(corrections))

    # Bins of lens redshift.  (Binning by sigma_* would be wrong: its measurement error enters the ratio,
    # so lenses whose dispersion scattered high land in the high bins with a low ratio.  With bins of
    # sigma_* the means run from 1.19 to 0.82 for that reason alone.)
    order = np.argsort(redshift, kind="stable")
    mean_sigma, mean_z, ratio, variance, counts = [], [], [], [], []
    for chunk in np.array_split(order, N_BINS):
        weight = 1.0 / (error[chunk] ** 2 + intrinsic ** 2)
        value = (weight * y[chunk]).sum() / weight.sum()
        mean_sigma.append(float(sigma[chunk].mean()))
        mean_z.append(float(redshift[chunk].mean()))
        ratio.append(math.exp(value))
        variance.append(1.0 / weight.sum())
        counts.append(int(chunk.size))
    ratio = np.array(ratio)
    cov_log = np.diag(variance) + systematic ** 2 * np.ones((N_BINS, N_BINS))
    weight = 1.0 / (error ** 2 + intrinsic ** 2)
    return {"cases": [{
        "id": "slacs-five-bins",
        "inputs": {"sigma_star_kms": mean_sigma, "redshift_lens": mean_z},
        "targets": {"lensing_to_dynamical_mass_ratio": ratio.tolist()},
        "cov": {"lensing_to_dynamical_mass_ratio": (cov_log * np.outer(ratio, ratio)).tolist()},
        "meta": {"lenses": len(sample), "lenses_per_bin": counts, "intrinsic_scatter_ln": intrinsic,
                 "systematic_ln": systematic, "lenses_with_uncorrected_dispersion": len(corrections),
                 "sample_mean_ratio": math.exp((weight * y).sum() / weight.sum()),
                 "sample_mean_statistical_error_ln": float(1.0 / math.sqrt(weight.sum()))},
    }]}
