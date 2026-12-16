"""One case: Barnett's 1915 result for the magnetization of a steel rod by rotation, eq. (13) of his paper.

The target is the printed H/n, asked at one revolution per second.  Error model (fixed before any
theory was run, see README): 12 percent, the scatter of a single set that Barnett prints.
Off-grid questions at other speeds are asked and not scored.
"""
import yaml


def build(ctx):
    data = yaml.safe_load(ctx.data("tabletop-originals/barnett1915.yaml").read_text(encoding="utf-8"))
    final = data["final_series"]
    target = final["field_per_speed_gauss_per_rps"]
    sigma = final["single_set_scatter_fraction"] * abs(target)
    case = {
        "id": "steel-rod-final-series",
        "inputs": {"material": "steel", "rotation_rate_rps": 1.0},
        "targets": {"intrinsic_field_gauss": target},
        "sigma": {"intrinsic_field_gauss": sigma},
        "meta": {"printed": "H/n = -3.15e-7 gauss per r.p.s., eq. (13), printed p.268",
                 "classical_expectation_printed": data["classical_expectation"]["field_per_speed_gauss_per_rps"],
                 "uncompensated_series": -0.5 * final["deflection_per_speed_uncompensated_mm_per_rps"] * final["intensity_per_deflection_gauss_per_mm"]},
    }
    probes = [{"inputs": {"material": "steel", "rotation_rate_rps": speed}} for speed in (20.0, 45.0, 90.0)]
    return {"cases": [case], "probe_inputs": probes}
