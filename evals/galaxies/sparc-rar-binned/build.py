"""One case: the binned radial acceleration relation of SPARC (Lelli et al. 2017, data behind Fig. 2).

The published table gives, per bin of baryonic acceleration, the mean observed
acceleration, the standard deviation of the points and their number.  The error
of each mean is taken as  sd / sqrt(number of galaxies contributing to the bin),
counted from the rotation curves with the same cuts (points of one galaxy are
not independent), plus one mode common to all bins for the overall stellar-mass
scale.
"""
import math

import numpy as np


def read_bins(path):
    lines = path.read_text().splitlines()
    start = max(index for index, line in enumerate(lines) if line.startswith("-----")) + 1
    return np.array([[float(field) for field in line.split()] for line in lines[start:] if line.strip()])


def recount(shared, ctx, values, centres):
    """(points, galaxies, mean log g_obs) per published bin, from the vendored rotation curves."""
    step = (centres[-1] - centres[0]) / (len(centres) - 1)
    edges = np.concatenate([[centres[0] - step / 2], 0.5 * (centres[1:] + centres[:-1]), [centres[-1] + step / 2]])
    log_bar, log_obs, owner = [], [], []
    for index, (_, _, table) in enumerate(shared.galaxies(ctx)):
        squared = shared.baryonic_speed_squared(table, values)
        keep = squared > 0
        radius = table[keep, 0] * shared.KPC_M
        log_bar.extend(np.log10(squared[keep] * 1e6 / radius))
        log_obs.extend(np.log10(table[keep, 1] ** 2 * 1e6 / radius))
        owner.extend([index] * int(keep.sum()))
    log_bar, log_obs, owner = np.array(log_bar), np.array(log_obs), np.array(owner)
    which = np.digitize(log_bar, edges) - 1
    points = np.array([(which == k).sum() for k in range(len(centres))])
    galaxies = np.array([len(set(owner[which == k])) for k in range(len(centres))])
    means = np.array([log_obs[which == k].mean() for k in range(len(centres))])
    return points, galaxies, means


def build(ctx):
    shared = ctx.pack_module()
    values = shared.adopted(ctx)
    bins = read_bins(ctx.data("sparc/RARbins.mrt"))
    log_bar, log_obs, scatter, published_points = bins.T
    points, galaxies, means = recount(shared, ctx, values, log_bar)
    statistical = scatter / np.sqrt(galaxies)                       # dex
    low, high = values["upsilon_normalization_range"]
    scale_dex = 0.5 * (math.log10(high) - math.log10(low))          # common stellar-mass scale, one sigma
    local_slope = np.gradient(log_obs, log_bar)                     # d log g_obs / d log g_bar of the data
    common = local_slope * scale_dex                                # dex, fully correlated between bins
    cov_log = np.diag(statistical ** 2) + np.outer(common, common)
    g_obs = 10.0 ** log_obs
    jacobian = g_obs * math.log(10.0)
    return {"cases": [{
        "id": "sparc-binned",
        "inputs": {"g_bar_m_s2": (10.0 ** log_bar).tolist()},
        "targets": {"g_obs_m_s2": g_obs.tolist()},
        "cov": {"g_obs_m_s2": (cov_log * np.outer(jacobian, jacobian)).tolist()},
        "meta": {"published_points": published_points.astype(int).tolist(), "recounted_points": points.tolist(),
                 "galaxies_per_bin": galaxies.tolist(), "recounted_mean_log_g_obs": np.round(means, 3).tolist(),
                 "statistical_dex": np.round(statistical, 4).tolist(), "common_mode_dex": np.round(common, 4).tolist()},
    }]}
