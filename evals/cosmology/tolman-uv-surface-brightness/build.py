"""One case, eight matched pairs: the surface-brightness differences of Lerner, Falomo & Scarpa 2014, Table 5."""
import math

import numpy as np
import yaml


def build(ctx):
    data = yaml.safe_load(ctx.data("tolman-surface-brightness/lerner2014.yaml").read_text())
    names, z_high, z_low, difference, sigma = [], [], [], [], []
    for name, high, _n_high, low, _n_low, _mu_high, _mu_low, delta, chi2 in data["pairs"]:
        names.append(name)
        z_high.append(high)
        z_low.append(low)
        difference.append(delta)
        sigma.append(abs(delta) / math.sqrt(chi2))          # the table prints the chi-squared of each difference
    ratio, ratio_sigma = data["resolution_ratio"], data["resolution_ratio_sigma"]
    common = data["sb_per_dex_of_resolution"] * math.log10((ratio + ratio_sigma) / ratio)
    sigma = np.array(sigma)
    case = {
        "id": "hudf-galex-pairs",
        "inputs": {"pair": ",".join(names), "redshift_high": z_high, "redshift_low": z_low,
                   "reduction_distance": "c z / H0",
                   "sb_per_mag_of_luminosity": data["sb_per_mag_of_luminosity"],
                   "sb_per_dex_of_resolution": data["sb_per_dex_of_resolution"]},
        "targets": {"sb_difference_mag": difference},
        "cov": {"sb_difference_mag": np.diag(sigma ** 2) + common ** 2 * np.ones((len(sigma), len(sigma)))},
        "meta": {"points": len(names), "sigma_statistical": sigma.tolist(), "sigma_common": common},
    }
    return {"cases": [case]}
