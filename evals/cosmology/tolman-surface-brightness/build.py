"""Two cases, one per published analysis.  They disagree about what they show; the eval is a record, not a test."""
import math

import yaml

PAIRS = ("NUVB", "NUVV", "NUVi", "NUVz", "FUVB", "FUVV", "FUVi", "FUVz")
OFF_GRID = [(0.0, 0.3), (0.1, 2.0), (0.05, 8.0)]      # unscored (z_low, z_high)


def lerner_case(ctx):
    """Ultraviolet disk galaxies: the printed difference of mean AB surface brightness of each pair, turned into the
    exponent of bolometric dimming.  In AB magnitudes a bolometric law (1 + z)^-n dims by (1 + z)^-(n - 1), so
    n = 1 + delta / (2.5 log10((1 + z_high)/(1 + z_low))).  The error of each difference is recovered from the
    printed chi-squared of that difference, sigma = |delta| / sqrt(chi2)."""
    numbers = yaml.safe_load(ctx.data("tolman-surface-brightness/lerner2014.yaml").read_text(encoding="utf-8"))["pairs"]["numbers"]
    z_low, z_high, exponent, sigma, delta_mag, weight = [], [], [], [], [], []
    for name in PAIRS:
        low, high = numbers[name + "_z_low"]["value"], numbers[name + "_z_high"]["value"]
        delta, chi2 = numbers[name + "_delta_mean_sb"]["value"], numbers[name + "_chi2_mean"]["value"]
        lever = 2.5 * math.log10((1.0 + high) / (1.0 + low))
        z_low.append(low)
        z_high.append(high)
        exponent.append(1.0 + delta / lever)
        sigma.append(abs(delta) / math.sqrt(chi2) / lever)
        delta_mag.append(delta)
        weight.append(numbers[name + "_n_low"]["value"] + numbers[name + "_n_high"]["value"])
    mean = sum(w * d for w, d in zip(weight, delta_mag)) / sum(weight)
    return {
        "id": "lerner2014-uv-disk-galaxies",
        "inputs": {"z_low": z_low, "z_high": z_high},
        "targets": {"sb_dimming_exponent": exponent},
        "sigma": {"sb_dimming_exponent": sigma},
        "meta": {"pairs": list(PAIRS), "delta_mean_sb_ab_mag": delta_mag, "weighted_mean_delta_recomputed": mean,
                 "weighted_mean_delta_printed": "0.027 +- 0.033"},
    }


def lubin_sandage_case(ctx):
    """Early-type cluster galaxies: the printed exponent in two bands, before any correction for evolution."""
    numbers = yaml.safe_load(ctx.data("tolman-surface-brightness/lubin_sandage2001.yaml").read_text(encoding="utf-8"))["lubin_sandage2001"]["numbers"]
    value = {name: entry["value"] for name, entry in numbers.items()}
    z_mean = (value["z_cl1324"] + value["z_cl1604_4304"] + value["z_cl1604_4321"]) / 3.0
    return {
        "id": "lubin-sandage2001-early-type-galaxies",
        "inputs": {"z_low": [0.0, 0.0], "z_high": [z_mean, z_mean]},
        "targets": {"sb_dimming_exponent": [value["n_r_band"], value["n_i_band"]]},
        "sigma": {"sb_dimming_exponent": [value["n_r_band_sigma"], value["n_i_band_sigma"]]},
        "meta": {"bands": ["R", "I"], "cluster_redshifts": [value["z_cl1324"], value["z_cl1604_4304"], value["z_cl1604_4321"]],
                 "range_over_q0": {"R": [value["n_r_low_q0"], value["n_r_high_q0"]], "I": [value["n_i_low_q0"], value["n_i_high_q0"]]}},
    }


def build(ctx):
    probes = [{"inputs": {"z_low": [low], "z_high": [high]}, "n": {"sb_dimming_exponent": 1}} for low, high in OFF_GRID]
    return {"cases": [lerner_case(ctx), lubin_sandage_case(ctx)], "probe_inputs": probes}
