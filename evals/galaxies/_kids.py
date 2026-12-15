"""Reading the Brouwer et al. 2021 lensing files (shared by the lensing eval and the preregistration checks)."""
import numpy as np
import yaml

PC_M = 3.0856775814913673e16                  # exact (IAU 2012 au)
GM_SUN = 1.3271244e20                         # m^3/s^2, IAU 2015 nominal


def paper_values(ctx):
    document = yaml.safe_load(ctx.data("kids-brouwer2021/paper_values.yaml").read_text(encoding="utf-8"))
    return {name: entry["value"] for name, entry in document["values"].items()}


def read_profile(path):
    """(abscissa, ESD corrected for the multiplicative bias, its error); Msun/pc^2 for h70 = 1."""
    table = np.loadtxt(path, comments="#", ndmin=2)
    return table[:, 0], table[:, 1] / table[:, 4], table[:, 3] / table[:, 4]


def read_covariance(path, n_bins, n_points):
    """Covariance of the concatenated profiles (bin after bin), corrected for the multiplicative bias."""
    table = np.loadtxt(path, comments="#", ndmin=2)
    if table.shape[0] != (n_bins * n_points) ** 2:
        raise ValueError(f"{path.name}: {table.shape[0]} rows, expected {(n_bins * n_points) ** 2}")
    lows = np.unique(table[:, 0])
    points = np.unique(table[:, 2])
    if lows.size != n_bins or points.size != n_points:
        raise ValueError(f"{path.name}: {lows.size} observable bins and {points.size} abscissae")
    m = np.searchsorted(lows, table[:, 0]) * n_points + np.searchsorted(points, table[:, 2])
    n = np.searchsorted(lows, table[:, 1]) * n_points + np.searchsorted(points, table[:, 3])
    cov = np.full((n_bins * n_points, n_bins * n_points), np.nan)
    cov[m, n] = table[:, 4] / table[:, 6]
    if np.isnan(cov).any() or not np.allclose(cov, cov.T, rtol=1e-8, atol=0.0):
        raise ValueError(f"{path.name}: covariance incomplete or asymmetric")
    return cov


def acceleration(esd_msun_pc2):
    """4 G DeltaSigma in m/s^2."""
    return 4.0 * GM_SUN * np.asarray(esd_msun_pc2, dtype=float) / PC_M ** 2


def stellar_mass_from_galaxy_mass(log_galaxy_mass, relation):
    """Invert M_gal = M* (1 + f_cold(M*)), log f_cold = slope log M* + intercept (Brouwer+21, Eq. 23)."""
    log_star = log_galaxy_mass
    for _ in range(200):
        log_star = log_galaxy_mass - np.log10(1.0 + 10.0 ** (relation["slope"] * log_star + relation["intercept"]))
    return log_star
