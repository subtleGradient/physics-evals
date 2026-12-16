"""Thomson's second method (1897), one tube, 7 runs: the deflexion of cathode rays by an electric field
when a crossed magnetic field is adjusted to deflect them equally.

One case.  Inputs: the electric intensity F between the plates, the magnetic force H that gives the same
deflexion, the length l of the plates, the gas.  Target: the decimal logarithm of the deflexion theta (scale reading over 110).
All raw measurements; theta goes as 1 / (m/e).  Error model in evals/electromagnetism/_hist_thomson.py.
"""
import math

# Questions with no measured answer: (F in e.m.u., H in gauss), l = 5 cm.  Round numbers, not data.
OFF_GRID = [([1.0e10], [4.0]), ([2.0e10, 2.0e10], [5.0, 8.0]), ([5.0e9, 1.0e10, 3.0e10], [2.0, 6.0, 9.0])]


def build(ctx):
    shared = ctx.pack_module("_hist_thomson")
    apparatus = shared.read(ctx)
    within, between, means = shared.error_model(apparatus)
    rows = apparatus["crossed-fields"]
    targets = [math.log10(row["deflexion"]) for row in rows]
    case = {
        "id": "crossed-fields",
        "inputs": {"electric_intensity_emu": [row["electric"] for row in rows],
                   "magnetic_force_gauss": [row["magnetic"] for row in rows],
                   "plate_length_cm": rows[0]["length"],
                   "gas": shared.GAS_SEPARATOR.join(row["gas"] for row in rows)},
        "targets": {"log10_deflexion_rad": targets},
        "cov": {"log10_deflexion_rad": shared.covariance(len(targets), -1.0, within, between)},
        "meta": {"mean_log10_mass_to_charge": means["crossed-fields"], "sd_within_dex_of_m_over_e": within, "sd_between_dex_of_m_over_e": between,
                 "cathode": [row["cathode"] for row in rows],
                 "thomson_mass_to_charge_g_per_emu": [row["printed_mass_to_charge"] for row in rows]},
    }
    assert all(row["length"] == rows[0]["length"] for row in rows)
    probes = [{"inputs": {"electric_intensity_emu": electric, "magnetic_force_gauss": magnetic, "plate_length_cm": 5.0,
                          "gas": shared.GAS_SEPARATOR.join(["air"] * len(electric))},
               "n": {"log10_deflexion_rad": len(electric)}} for electric, magnetic in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}
