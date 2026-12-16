"""Two cases from Juffmann et al. (2012): the first diffraction order of two molecules behind a 100 nm grating."""
import math

import yaml

OFF_GRID = [(720.0, 200.0, 100.0e-9), (514.0, 300.0, 100.0e-9), (1298.0, 150.0, 266.0e-9), (10000.0, 100.0, 100.0e-9)]   # (mass u, speed m/s, period m)


def build(ctx):
    data = yaml.safe_load(ctx.data("quantum-lab/juffmann2012.yaml").read_text(encoding="utf-8"))
    setup, figure, molecules = data["figure_4_setup"], data["figure_4"], data["molecules"]
    period = setup["grating_period_nm"]["value"] * 1.0e-9
    distance = setup["grating_to_screen_mm"]["value"] * 1.0e-3
    fast, slow = figure["band_velocity_m_s"]
    speed = 0.5 * (fast + slow)
    # The speed that belongs to the maximum of the first order inside the band is known no better than the band.
    # Relative error of the speed: a uniform distribution over the printed width of the band, Delta v / v = 0.27.
    speed_fraction = setup["velocity_band_fraction"]["value"] / math.sqrt(12.0)
    cases = []
    for name, mass_key in (("pch2", "pch2_mass_amu"), ("f24pch2", "f24pch2_mass_amu")):
        position = figure["first_order_position_um"][name]["half_separation"] * 1.0e-6
        sigma = math.hypot(figure["position_reading_sigma_um"] * 1.0e-6, speed_fraction * position)
        cases.append({
            "id": f"juffmann2012-{name}",
            "inputs": {"mass_u": float(molecules[mass_key]["value"]), "speed_m_s": speed, "grating_period_m": period},
            "targets": {"first_order_angle_rad": position / distance},
            "sigma": {"first_order_angle_rad": sigma / distance},
            "meta": {"first_order_position_um": position * 1.0e6, "grating_to_screen_m": distance, "speed_band_m_s": [fast, slow]},
        })
    probes = [{"inputs": {"mass_u": mass, "speed_m_s": speed, "grating_period_m": period}, "n": {"first_order_angle_rad": 1}}
              for mass, speed, period in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
