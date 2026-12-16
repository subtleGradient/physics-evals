"""Cases every 10 K on the 0.1 MPa isobar of water, liquid and steam.

Inputs: the state (temperature, pressure, density), the two heat capacities, and the thermal expansion
coefficient alpha = -(d ln rho / dT) at constant pressure, taken from the five neighbouring rows of the
density column (T - 4 K ... T + 4 K, all in one phase).  Target: the tabulated speed of sound.
Stencils of neighbouring cases do not overlap.

A case is kept when the error model gives the comparison better than MAX_RELATIVE_SIGMA; this drops the
cold liquid, where the expansion coefficient passes through zero (277 K) and five printed figures do
not determine it.  The rule uses the inputs only, never a theory's answer.
"""
import math

EVERY_K = 10.0
MAX_RELATIVE_SIGMA = 0.01
PRESSURE_PA_PER_MPA = 1.0e6
J_PER_KG_K = 1.0e3        # the table gives heat capacities in J/(g K)

# Questions with no row in the table: (T, p, rho, cp, cv, alpha), SI units.  Round numbers, not data.
OFF_GRID = [(300.0, 1.0e5, 1.2, 1000.0, 700.0, 1.0 / 300.0),
            (300.0, 1.0e5, 13500.0, 140.0, 120.0, 1.8e-4),
            (20.0, 1.0e5, 71.0, 9700.0, 5700.0, 0.016),
            (1000.0, 1.0e7, 22.0, 2500.0, 1900.0, 1.1e-3)]
NAMES = ("temperature_k", "pressure_pa", "density_kg_m3", "cp_j_kg_k", "cv_j_kg_k", "thermal_expansion_per_k")


def sound_speed_sensitivities(cp, cv):
    """d ln w / d cp and d ln w / d cv of w^2 = cp (cp - cv) / (cv T alpha^2); d ln w / d ln alpha = -1."""
    return 0.5 * (1.0 / cp + 1.0 / (cp - cv)), -0.5 * (1.0 / cv + 1.0 / (cp - cv))


def build(ctx):
    shared = ctx.pack_module()
    rows = shared.read(ctx, "isobar")
    by_phase = {}
    for row in rows:
        by_phase.setdefault(row["Phase"], {})[round(row["Temperature (K)"][0], 2)] = row
    cases, dropped = [], []
    for phase in ("liquid", "vapor"):
        table = by_phase[phase]
        for temperature in sorted(table):
            if temperature % EVERY_K:
                continue
            stencil = [round(temperature + 2.0 * k, 2) for k in (-2, -1, 0, 1, 2)]
            if not all(t in table for t in stencil):
                continue
            window = [table[t] for t in stencil]
            row = window[2]
            log_density = [math.log(item["Density (kg/m3)"][0]) for item in window]
            log_sigma = [item["Density (kg/m3)"][1] / item["Density (kg/m3)"][0] for item in window]
            slope, rounding, truncation = shared.derivative(log_density, log_sigma, 2.0)
            alpha = -slope
            cp, cp_sigma = (J_PER_KG_K * value for value in row["Cp (J/g*K)"])
            cv, cv_sigma = (J_PER_KG_K * value for value in row["Cv (J/g*K)"])
            speed, speed_sigma = row["Sound Spd. (m/s)"]
            d_cp, d_cv = sound_speed_sensitivities(cp, cv)
            relative = {
                "density_rounding_in_the_stencil": rounding / abs(alpha),
                "truncation_bound": truncation / abs(alpha),
                "cp_rounding": abs(d_cp) * cp_sigma,
                "cv_rounding": abs(d_cv) * cv_sigma,
                "sound_speed_rounding": speed_sigma / speed,
            }
            total = shared.quadrature(*relative.values())
            if not (alpha > 0 and cp > cv and total < MAX_RELATIVE_SIGMA):
                dropped.append((phase, temperature, total))
                continue
            values = (temperature, PRESSURE_PA_PER_MPA * row["Pressure (MPa)"][0], row["Density (kg/m3)"][0], cp, cv, alpha)
            cases.append({
                "id": f"{phase}-{temperature:.0f}K",
                "inputs": dict(zip(NAMES, values)),
                "targets": {"sound_speed_m_s": speed},
                "sigma": {"sound_speed_m_s": speed * total},
                "meta": {"phase": phase, "relative_sigma": total, "relative_sigma_terms": relative,
                         "heat_capacity_ratio": cp / cv},
            })
    probes = [{"inputs": dict(zip(NAMES, values)), "n": {"sound_speed_m_s": 1}} for values in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
