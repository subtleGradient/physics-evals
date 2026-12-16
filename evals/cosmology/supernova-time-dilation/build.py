"""Two cases: the stretch of DES light curves at the half-sample redshift (a published fit), and the rate of
spectral ageing of the 35 supernovae of Blondin et al. 2008 (a published table)."""
import math

import yaml

PROBE_REDSHIFTS = (0.1, 1.2, 3.0)      # unscored: the two ends of the DES sample, and a redshift beyond it


def light_curve_case(ctx):
    numbers = yaml.safe_load(ctx.data("des-time-dilation/white2024.yaml").read_text(encoding="utf-8"))["white2024"]["numbers"]
    b = numbers["b"]["value"]
    sigma_b = math.hypot(numbers["b_stat"]["value"], numbers["b_sys"]["value"])
    z = numbers["z_half_sample"]["value"]
    ratio = (1.0 + z) ** b
    return {
        "id": "des-sn5yr-light-curve-widths",
        "inputs": {"z": [z]},
        "targets": {"duration_ratio": [ratio]},
        "sigma": {"duration_ratio": [ratio * math.log(1.0 + z) * sigma_b]},
        "meta": {"b": b, "sigma_b": sigma_b, "n_supernovae": numbers["n_supernovae"]["value"],
                 "z_range": [numbers["z_min"]["value"], numbers["z_max"]["value"]]},
    }


def spectral_ageing_case(ctx):
    table = yaml.safe_load(ctx.data("des-time-dilation/blondin2008.yaml").read_text(encoding="utf-8"))
    names, z, rate, sigma = [], [], [], []
    for block in ("low_redshift", "high_redshift"):
        numbers = table[block]["numbers"]
        for key in numbers:
            if key.endswith("_z"):
                name = key[:-2]
                names.append(name[2:])
                z.append(numbers[key]["value"])
                rate.append(numbers[name + "_rate"]["value"])
                sigma.append(numbers[name + "_sigma"]["value"])
    # The paper's own chi-squared of these numbers against its two hypotheses, as a check of the reading.
    printed = {name: entry["value"] for name, entry in table["printed_checks"]["numbers"].items()}
    dilated = sum(((r - 1.0 / (1.0 + x)) / s) ** 2 for x, r, s in zip(z, rate, sigma))
    static = sum(((r - 1.0) / s) ** 2 for r, s in zip(rate, sigma))
    assert len(z) == 35 and abs(dilated - printed["chi2_time_dilation"]) < 0.2 and abs(static - printed["chi2_no_time_dilation"]) < 0.5
    return {
        "id": "blondin2008-spectral-ageing",
        "inputs": {"z": z},
        "targets": {"aging_rate": rate},
        "sigma": {"aging_rate": sigma},
        "meta": {"supernovae": names, "chi2_against_1_over_1_plus_z": dilated, "chi2_against_no_dilation": static},
    }


def build(ctx):
    probes = [{"inputs": {"z": [redshift]}, "n": {"duration_ratio": 1}} for redshift in PROBE_REDSHIFTS]
    return {"cases": [light_curve_case(ctx), spectral_ageing_case(ctx)], "probe_inputs": probes}
