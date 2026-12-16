"""One case every 10 K along the saturation line of water, 278.16 K to 638.16 K.

Inputs: the temperature, the latent heat (vapour enthalpy minus liquid enthalpy) and the volume change
(vapour volume minus liquid volume), all read from one row of the table.  Target: the slope of the
vapour-pressure curve at that temperature, from the five neighbouring rows of the pressure column.
Stencils of neighbouring cases (T - 2 K ... T + 2 K) do not overlap, so the cases are independent.
"""
import math

FIRST_ROW = 5            # 278.16 K
EVERY = 10               # rows, = 10 K
LAST_TEMPERATURE_K = 640.0   # the stencil stays 6 K below the critical point (647.096 K), where the slope is not smooth
HOLDOUT_ABOVE_K = 523.0      # the top third of the range (p > 4 MPa) is held out

# Questions with no row in any table here: (T in K, latent heat in J/kg, volume change in m^3/kg).
OFF_GRID = [(90.0, 2.13e5, 0.24), (373.15, 2.0e6, 1.0), (4.2, 2.08e4, 0.052), (1234.0, 1.0e5, -1.0e-5)]


def build(ctx):
    shared = ctx.pack_module()
    rows = shared.read(ctx, "saturation")
    cases = []
    for index in range(FIRST_ROW, len(rows) - 2, EVERY):
        row = rows[index]
        temperature = row["Temperature (K)"][0]
        if temperature > LAST_TEMPERATURE_K:
            break
        window = rows[index - 2:index + 3]
        step = window[3]["Temperature (K)"][0] - window[2]["Temperature (K)"][0]
        assert all(abs(window[k + 1]["Temperature (K)"][0] - window[k]["Temperature (K)"][0] - step) < 1e-9 for k in range(4))
        log_pressure = [math.log(item["Pressure (MPa)"][0]) for item in window]
        log_sigma = [item["Pressure (MPa)"][1] / item["Pressure (MPa)"][0] for item in window]
        log_slope, rounding, truncation = shared.derivative(log_pressure, log_sigma, step)
        pressure_pa, pressure_sigma = (1.0e6 * value for value in row["Pressure (MPa)"])
        slope = pressure_pa * log_slope

        latent = 1.0e3 * (row["Enthalpy (v, kJ/kg)"][0] - row["Enthalpy (l, kJ/kg)"][0])
        latent_sigma = 1.0e3 * shared.quadrature(row["Enthalpy (v, kJ/kg)"][1], row["Enthalpy (l, kJ/kg)"][1])
        volume = row["Volume (v, m3/kg)"][0] - row["Volume (l, m3/kg)"][0]
        volume_sigma = shared.quadrature(row["Volume (v, m3/kg)"][1], row["Volume (l, m3/kg)"][1])

        relative = {
            "pressure_rounding_in_the_stencil": rounding / log_slope,
            "truncation_bound": truncation / log_slope,
            "pressure_rounding_at_the_centre": pressure_sigma / pressure_pa,
            "latent_heat_rounding": latent_sigma / latent,
            "volume_change_rounding": volume_sigma / volume,
        }
        sigma = slope * shared.quadrature(*relative.values())
        cases.append({
            "id": f"T{temperature:.2f}K",
            "inputs": {"temperature_k": temperature, "latent_heat_j_kg": latent, "volume_change_m3_kg": volume},
            "targets": {"vapour_pressure_slope_pa_k": slope},
            "sigma": {"vapour_pressure_slope_pa_k": sigma},
            "split": "holdout" if temperature > HOLDOUT_ABOVE_K else "dev",
            "meta": {"pressure_pa": pressure_pa, "relative_sigma": sigma / slope, "relative_sigma_terms": relative},
        })
    probes = [{"inputs": {"temperature_k": t, "latent_heat_j_kg": heat, "volume_change_m3_kg": volume},
               "n": {"vapour_pressure_slope_pa_k": 1}} for t, heat, volume in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
