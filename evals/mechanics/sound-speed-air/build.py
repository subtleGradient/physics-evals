"""One case: the speed of sound in air, from the numbers of the Scholium to Book II, Prop. L of the Principia.

The book gives the barometer height (30 inches of quicksilver) and two ratios of specific gravity
(quicksilver to rain-water 13 2/3, rain-water to air 870).  They are turned into a pressure and a
density in SI units; rain-water is taken as 1000 kg/m^3, which cancels in pressure/density, and
gravity comes from the book's seconds pendulum.  The target is the measured 1142 English feet per
second.  Error model (fixed before any theory was run, see eval.yaml): 2 %.
"""
import math

import yaml

INCH_M = 0.0254       # modern definitions of the inch and the foot
FOOT_M = 0.3048
WATER_KG_M3 = 1000.0  # nominal; cancels in pressure/density
SIGMA_FRACTION = 0.02


def _value(v):
    return float(v) if not isinstance(v, list) else v[0] + v[1] / v[2]


def build(ctx):
    data = yaml.safe_load(ctx.data("principia/sound.yaml").read_text(encoding="utf-8"))
    gravity = math.pi ** 2 * _value(data["seconds_pendulum_inches"]) * INCH_M          # half-period of one second
    mercury = WATER_KG_M3 * _value(data["quicksilver_to_rainwater"])
    pressure = mercury * gravity * data["barometer_height_inches"] * INCH_M
    density = WATER_KG_M3 / data["rainwater_to_air"]
    target = data["measured_sound_speed_english_feet_per_second"] * FOOT_M
    case = {
        "id": "air-30-inches-of-quicksilver",
        "inputs": {"gas": "air", "pressure_pa": round(pressure, 2), "density_kg_m3": round(density, 6)},
        "targets": {"sound_speed_m_s": target},
        "sigma": {"sound_speed_m_s": SIGMA_FRACTION * target},
        "meta": {"measured_english_feet_per_second": data["measured_sound_speed_english_feet_per_second"],
                 "gravity_from_pendulum_m_s2": gravity,
                 "isothermal_feet_per_second": math.sqrt(pressure / density) / FOOT_M,
                 "newton_printed_feet_per_second": data["newton_computed_feet_per_second"]},
    }
    # Off-grid, asked and not scored: thinner air on a mountain, and a denser state.
    probes = [
        {"inputs": {"gas": "air", "pressure_pa": 70000.0, "density_kg_m3": 0.9}, "n": {"sound_speed_m_s": 1}},
        {"inputs": {"gas": "air", "pressure_pa": 200000.0, "density_kg_m3": 2.4}, "n": {"sound_speed_m_s": 1}},
    ]
    return {"cases": [case], "probe_inputs": probes}
