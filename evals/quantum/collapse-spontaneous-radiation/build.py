"""One case: counts above the known radioactive background in a shielded germanium detector underground.

The experiment's sensitivity is published as one coefficient a: an emission rate per unit frequency of

    (2/3) G e^2 N^2 N_atoms / (pi^(3/2) eps0 c^3 L^3 omega)          (Donadi et al., Eq. 4, with R0 written L)

from every component of the set-up gives a / L^3 counts in the window after detection efficiencies and 62 days.
The theory is told a, the window, the duration and how far the nuclei of the germanium crystal are spread about
their lattice sites, and is asked how many counts its spontaneous emission adds.
"""
import math

import yaml

ANGSTROM = 1.0e-10
GAUSSIAN_95_ONE_SIDED = 1.645       # standard normal quantile, the only number here not from the paper
# Unscored questions: (multiple of the sensitivity coefficient, multiple of the nuclear spread)
OFF_GRID = [(10.0, 1.0), (1.0, 3.0), (0.1, 10.0)]


def build(ctx):
    numbers = yaml.safe_load(ctx.data("collapse-underground/donadi2020.yaml").read_text(encoding="utf-8"))["donadi2020"]["numbers"]
    value = {name: entry["value"] for name, entry in numbers.items()}
    spread = math.sqrt(value["debye_waller_b_angstrom2"] / (8.0 * math.pi ** 2)) * ANGSTROM
    limit = value["total_upper_limit_95"] - value["expected_background"]          # 95% upper limit on signal counts
    # Checks of the typing against two results the paper prints.
    assert abs((value["sensitivity_a_m3"] / limit) ** (1.0 / 3.0) / value["r0_lower_limit_m"] - 1.0) < 0.02
    assert abs(spread / value["r0_penrose_m"] - 1.0) < 0.02

    def inputs(a_scale=1.0, spread_scale=1.0):
        return {"sensitivity_m3": value["sensitivity_a_m3"] * a_scale,
                "nuclear_position_spread_m": spread * spread_scale,
                "window_low_kev": value["window_low_kev"], "window_high_kev": value["window_high_kev"],
                "acquisition_days": value["acquisition_days"], "detector_material": "germanium"}

    case = {
        "id": "gran-sasso-hpge-2014-2015",
        "inputs": inputs(),
        "targets": {"signal_counts": 0.0},
        "sigma": {"signal_counts": limit / GAUSSIAN_95_ONE_SIDED},
        "meta": {"measured_counts": value["measured_counts"], "simulated_background_counts": value["simulated_background_counts"],
                 "signal_upper_limit_95": limit, "excess_over_simulation": value["measured_counts"] - value["simulated_background_counts"]},
    }
    probes = [{"inputs": inputs(a, s), "n": {"signal_counts": 1}} for a, s in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}
