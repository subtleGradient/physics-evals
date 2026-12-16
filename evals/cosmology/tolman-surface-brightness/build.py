"""One case, two bands: the Tolman exponent in the paper's q0 = 1/2 reduction, the evolution band as one common systematic."""
import math

import numpy as np
import yaml


def mattig_half(z):
    """Angular-size distance in units of c/H0 for q0 = 1/2 (Mattig): 2 [1 - (1 + z)^(-1/2)] / (1 + z)."""
    return 2.0 * (1.0 - (1.0 + z) ** -0.5) / (1.0 + z)


def build(ctx):
    data = yaml.safe_load(ctx.data("tolman-surface-brightness/lubin_sandage2001.yaml").read_text())
    order = ["R", "I"]
    bands = [data["bands"][label] for label in order]
    redshifts = [sorted(band["clusters"].values()) for band in bands]
    midpoint = [0.5 * sum(band["evolution_exponent_models"]) for band in bands]
    half_width = [0.5 * (band["evolution_exponent_models"][1] - band["evolution_exponent_models"][0]) for band in bands]
    statistical = np.array([band["n_sigma"] for band in bands])
    systematic = np.array(half_width) / math.sqrt(3.0)             # a uniform band read as a Gaussian (ours)
    case = {
        "id": "lubin-sandage-2001",
        "inputs": {"bands": ",".join(order),
                   "redshift_r": redshifts[0], "redshift_i": redshifts[1],
                   "reference_distance_c_over_h0_r": [mattig_half(z) for z in redshifts[0]],
                   "reference_distance_c_over_h0_i": [mattig_half(z) for z in redshifts[1]],
                   "exponent_per_dex_of_radius": data["slope_printed"],
                   "passive_evolution_exponent": midpoint},
        "targets": {"apparent_exponent": [band["n"] for band in bands]},
        "cov": {"apparent_exponent": np.diag(statistical ** 2) + np.outer(systematic, systematic)},
        "meta": {"points": 2, "sigma_statistical": statistical.tolist(), "sigma_evolution": systematic.tolist()},
    }
    return {"cases": [case]}
