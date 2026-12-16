"""Pierce's Table XIII (1910): two condenser circuits coupled by mutual inductance; eleven settings.

A case is one setting of the primary coil.  Inputs: the self-inductances of the two coils and their
mutual inductance (bridge), and the wave length of each circuit oscillating alone (wave meter).
Targets: the two wave lengths observed when the circuits are coupled.  Pierce's own calculated values
are in meta and are not used.

Error (README): a wave-meter reading is good to 0.5 per cent (half of the +-1 per cent Pierce states for
a capacity found with the same meter, Table XII).  The target is one reading; the two uncoupled wave
lengths are readings too, and the predicted wave length is homogeneous of degree one in them, so they add
at most another 0.5 per cent.  Each target gets 0.5 x sqrt(2) per cent.  The bridge errors are not printed
and are not included.

One number is dropped: the observed shorter wave at 40 turns is printed 465 between 685 and 660, a
misprint (data/hist-pierce-wireless/PROVENANCE.md).
"""
import math

import yaml

INDUCTANCE_UNIT_H = 1.0e-5
TURNS = (50, 45, 40, 35, 30, 25, 20, 15, 10, 5, 3)
MISPRINT = {(40, "shorter_wavelength_m")}
NAMES = ("primary_inductance_h", "secondary_inductance_h", "mutual_inductance_h", "primary_wavelength_m", "secondary_wavelength_m")
# Questions with no measured answer, same order as NAMES.  Round numbers, not data.
OFF_GRID = [(1.0e-4, 1.0e-4, 5.0e-5, 1000.0, 1000.0), (2.0e-4, 5.0e-5, 1.0e-5, 2000.0, 800.0), (3.0e-5, 9.0e-5, 4.0e-5, 500.0, 1500.0)]


def build(ctx):
    spec = yaml.safe_load(ctx.data("hist-pierce-wireless/tables.yaml").read_text(encoding="utf-8"))
    typed = {entry["id"]: entry["value"] for entry in spec["numbers"]}
    reading = 0.5 * typed["jar45_capacity_error_per_cent"] / 100.0
    relative = reading * math.sqrt(2.0)
    secondary_inductance = typed["coupled_secondary_inductance_1e-5_henry"] * INDUCTANCE_UNIT_H
    secondary_wavelength = float(typed["coupled_secondary_wavelength_m"])
    cases = []
    for turns in TURNS:
        _, primary_inductance, mutual, printed_coupling_squared = typed[f"coupled_bridge_{turns}"]
        _, primary_wavelength, calculated_longer, calculated_shorter, observed_longer, observed_shorter = typed[f"coupled_waves_{turns}"]
        targets = {"longer_wavelength_m": float(observed_longer), "shorter_wavelength_m": float(observed_shorter)}
        targets = {name: value for name, value in targets.items() if (turns, name) not in MISPRINT}
        values = (primary_inductance * INDUCTANCE_UNIT_H, secondary_inductance, mutual * INDUCTANCE_UNIT_H, float(primary_wavelength), secondary_wavelength)
        cases.append({
            "id": f"primary-{turns:02d}-turns",
            "inputs": dict(zip(NAMES, values)),
            "targets": targets,
            "sigma": {name: relative * value for name, value in targets.items()},
            "meta": {"turns_primary": turns, "pierce_calculated_m": [calculated_longer, calculated_shorter],
                     "pierce_coupling_squared": printed_coupling_squared, "relative_sigma": relative,
                     "dropped": sorted(name for t, name in MISPRINT if t == turns)},
        })
    probes = [{"inputs": dict(zip(NAMES, values)), "n": {"longer_wavelength_m": 1, "shorter_wavelength_m": 1}} for values in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
