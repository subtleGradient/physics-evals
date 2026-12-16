"""Thomson's first method (1897), three tubes, 26 runs: the magnetic rigidity of cathode rays from the
energy they deliver per unit charge.

A case is one tube.  Input: W/Q of each run (heat delivered to a thermo-junction over the charge
delivered to an electrometer), and the gas.  Target: the decimal logarithm of I = H rho of each run, the field
times the radius of the path.  Both are raw measurements; Thomson's reduction m/e = I^2 Q / 2W is not used for the
targets, only for the error model (evals/electromagnetism/_hist_thomson.py).  I goes as (m/e)^(1/2).
"""
import math

# Questions with no measured answer: W/Q in erg per electromagnetic unit.  Round numbers, not data.
OFF_GRID = [[1.0e11, 1.0e12], [3.0e10], [5.0e11, 2.0e12, 8.0e12]]


def build(ctx):
    shared = ctx.pack_module("_hist_thomson")
    apparatus = shared.read(ctx)
    within, between, means = shared.error_model(apparatus)
    cases = []
    for name in ("tube-1", "tube-2", "tube-3"):
        rows = apparatus[name]
        targets = [math.log10(row["rigidity"]) for row in rows]
        cases.append({
            "id": name,
            "inputs": {"energy_per_charge_erg_per_emu": [row["energy_per_charge"] for row in rows],
                       "gas": shared.GAS_SEPARATOR.join(row["gas"] for row in rows)},
            "targets": {"log10_magnetic_rigidity_gauss_cm": targets},
            "cov": {"log10_magnetic_rigidity_gauss_cm": shared.covariance(len(targets), 0.5, within, between)},
            "meta": {"mean_log10_mass_to_charge": means[name], "sd_within_dex_of_m_over_e": within, "sd_between_dex_of_m_over_e": between,
                     "thomson_mass_to_charge_g_per_emu": [row["printed_mass_to_charge"] for row in rows]},
        })
    probes = [{"inputs": {"energy_per_charge_erg_per_emu": values, "gas": shared.GAS_SEPARATOR.join(["air"] * len(values))},
               "n": {"log10_magnetic_rigidity_gauss_cm": len(values)}} for values in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
