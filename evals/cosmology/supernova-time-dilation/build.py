"""One case: the stretch of type Ia supernova light curves at the half-sample redshift of DES-SN5YR."""
import math

import yaml

PROBE_REDSHIFTS = (0.1, 1.2, 3.0)      # unscored: the two ends of the sample, and a redshift beyond it


def build(ctx):
    numbers = yaml.safe_load(ctx.data("des-time-dilation/white2024.yaml").read_text(encoding="utf-8"))["white2024"]["numbers"]
    b = numbers["b"]["value"]
    sigma_b = math.hypot(numbers["b_stat"]["value"], numbers["b_sys"]["value"])
    z = numbers["z_half_sample"]["value"]
    ratio = (1.0 + z) ** b
    case = {
        "id": "des-sn5yr-light-curve-widths",
        "inputs": {"z": [z]},
        "targets": {"duration_ratio": [ratio]},
        "sigma": {"duration_ratio": [ratio * math.log(1.0 + z) * sigma_b]},
        "meta": {"b": b, "sigma_b": sigma_b, "n_supernovae": numbers["n_supernovae"]["value"],
                 "z_range": [numbers["z_min"]["value"], numbers["z_max"]["value"]]},
    }
    probes = [{"inputs": {"z": [redshift]}, "n": {"duration_ratio": 1}} for redshift in PROBE_REDSHIFTS]
    return {"cases": [case], "probe_inputs": probes}
