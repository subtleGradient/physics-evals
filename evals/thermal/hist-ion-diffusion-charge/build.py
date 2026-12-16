"""The charge carried by gaseous ions, from their drift and their diffusion, against electrolysis (J. J. Thomson 1906, Art. 39).

Ions made in a gas by Roentgen rays drift in an electric field with a velocity u per unit field and spread
with a coefficient of diffusion D.  The combination u P / D (P the pressure of the gas) is a charge per unit
volume.  Thomson prints it, as "N e", for four gases: once from Rutherford's velocities with the mean of
Townsend's diffusion coefficients (Table I) and once from Zeleny's velocities with Townsend's coefficients
for positive and negative ions in moist and dry gas (Table II): twenty values.  He compares them with the
charge that liberates one cubic centimetre of hydrogen molecules' worth of atoms in electrolysis,
N E = 1.22e10 electrostatic units.

One case.  Input: the electrolytic N E.  Target: the mean over the four gases of the mean of each gas's five
values.  Error (README, written before any theory was run): the standard deviation of the four gas means
divided by sqrt 4.  The values for one gas share Townsend's diffusion coefficients, so the four gases, not the
twenty values, are taken as the independent replicates.
"""
import math

import yaml

NAMES = ("electrolysis_charge_per_cm3_esu",)
OFF_GRID = [(5.0e9,), (3.0e10,), (1.0e11,)]           # questions with no measured answer; round numbers, not data
GASES = ("air", "oxygen", "carbonic acid", "hydrogen")
COLUMNS = ("table1_air_oxygen_carbonic_hydrogen", "table2_moist_positive", "table2_moist_negative", "table2_dry_positive", "table2_dry_negative")
SCALE = 1.0e10                                         # the tables are N e x 10^-10


def typed(ctx, relative):
    spec = yaml.safe_load(ctx.data(relative).read_text(encoding="utf-8"))
    return {entry["id"]: entry["value"] for entry in spec["numbers"]}


def build(ctx):
    book = typed(ctx, "hist2-thomson-gases/ion_charge.yaml")
    by_gas = {gas: [float(book[column][index]) * SCALE for column in COLUMNS] for index, gas in enumerate(GASES)}
    everything = [value for values in by_gas.values() for value in values]
    grand = sum(everything) / len(everything)
    assert abs(grand - book["mean_of_all_values"]) < 0.01 * SCALE, "the twenty values do not average to the printed 1.24e10"
    gas_means = {gas: sum(values) / len(values) for gas, values in by_gas.items()}
    mean = sum(gas_means.values()) / len(gas_means)
    spread = math.sqrt(sum((value - mean) ** 2 for value in gas_means.values()) / (len(gas_means) - 1))
    error = spread / math.sqrt(len(gas_means))
    spread_all = math.sqrt(sum((value - grand) ** 2 for value in everything) / (len(everything) - 1))
    case = {
        "id": "townsend-rutherford-zeleny-four-gases",
        "inputs": {"electrolysis_charge_per_cm3_esu": float(book["electrolysis_charge_per_cc_esu"])},
        "targets": {"ion_drift_pressure_over_diffusion_esu_cm3": mean},
        "sigma": {"ion_drift_pressure_over_diffusion_esu_cm3": error},
        "meta": {"values_by_gas": by_gas, "gas_means": gas_means, "standard_deviation_of_gas_means": spread,
                 "relative_sigma": error / mean, "mean_of_all_twenty": grand,
                 "error_if_twenty_independent": spread_all / math.sqrt(len(everything)),
                 "thomson_printed_mean": book["mean_of_all_values"]},
    }
    probes = [{"inputs": dict(zip(NAMES, values)), "n": {"ion_drift_pressure_over_diffusion_esu_cm3": 1}} for values in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}


if __name__ == "__main__":            # python3 build.py prints the case
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    from harness.evalspec import BuildContext
    for entry in build(BuildContext(Path(__file__).resolve().parent))["cases"]:
        for name, target in entry["targets"].items():
            print(f"{entry['id']:30s} {name} = {target:.5g} +- {entry['sigma'][name]:.3g}")
        print("  inputs:", entry["inputs"])
        print("  meta:", {key: value for key, value in entry["meta"].items() if key != "values_by_gas"})
