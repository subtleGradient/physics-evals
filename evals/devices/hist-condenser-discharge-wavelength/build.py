"""Pierce's Table XII (1910): one Leyden jar discharged across a spark gap through eight known inductances.

One case.  Input: the eight inductances (measured on a bridge).  Target: the eight wave lengths read on
the wave meter.  The capacity of the jar is not given (Pierce computes it from these very numbers), so
the answers are scored up to one common factor: the output has a loguniform prior and a free offset.
Error: Pierce's own statement that the eight capacities computed from the rows agree to +-1 per cent;
the capacity goes as the square of the wave length, so each wave length gets 0.5 per cent.
"""
import yaml

INDUCTANCE_UNIT_H = 1.0e-5         # the column is headed "x 10^-5" henry
CAPACITY_TO_WAVELENGTH = 0.5       # d ln(wave length) / d ln(capacity) at fixed inductance
# Questions with no measured answer: inductances in henry.  Round numbers, not data.
OFF_GRID = [[1.0e-5, 4.0e-5], [2.0e-6, 5.0e-5, 1.0e-3], [7.0e-5]]


def build(ctx):
    spec = yaml.safe_load(ctx.data("hist-pierce-wireless/tables.yaml").read_text(encoding="utf-8"))
    typed = {entry["id"]: entry["value"] for entry in spec["numbers"]}
    rows = [typed[f"jar45_row{k}"] for k in range(1, 9)]
    relative = CAPACITY_TO_WAVELENGTH * typed["jar45_capacity_error_per_cent"] / 100.0
    wavelengths = [float(row[1]) for row in rows]
    case = {
        "id": "leyden-jar-45",
        "inputs": {"inductance_h": [row[0] * INDUCTANCE_UNIT_H for row in rows]},
        "targets": {"wavelength_m": wavelengths},
        "sigma": {"wavelength_m": [relative * value for value in wavelengths]},
        "free_offset": {"wavelength_m": True},
        "meta": {"relative_sigma": relative, "pierce_capacity_farad": [row[2] * 1.0e-6 for row in rows],
                 "pierce_mean_capacity_farad": typed["jar45_mean_capacity_1e-6_farad"] * 1.0e-6},
    }
    probes = [{"inputs": {"inductance_h": values}, "n": {"wavelength_m": len(values)}} for values in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}
