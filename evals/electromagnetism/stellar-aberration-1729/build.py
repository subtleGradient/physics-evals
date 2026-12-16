"""One case: the aberration of starlight predicted from the Sun-Earth light-time.

Input: the middle of Newton's 'seven or eight minutes', and the Earth's period from the Principia.
Target: the 20 arcsec of Lodge's lecture.  Sigma: the half-range of the light-time as a fraction of
the target, and half a unit of the printed angle, in quadrature.  Fixed before any theory was run.
"""
import math

import yaml


def build(ctx):
    data = yaml.safe_load(ctx.data("roemer-bradley/light_time_and_aberration.yaml").read_text(encoding="utf-8"))
    planets = yaml.safe_load(ctx.data("principia/phenomena.yaml").read_text(encoding="utf-8"))["planets"]
    period_days = planets["periods_days"][planets["order"].index("earth")]
    low, high = data["light_time_sun_to_earth_minutes"]["low"], data["light_time_sun_to_earth_minutes"]["high"]
    light_time = 0.5 * (low + high) * 60.0
    fraction = (high - low) / (high + low)
    target = float(data["aberration_arcsec"]["value"])
    sigma = math.hypot(fraction * target, 0.5)
    inputs = {"light_time_sun_to_earth_s": light_time, "orbital_period_s": period_days * 86400.0}
    case = {
        "id": "pole-of-the-ecliptic",
        "inputs": inputs,
        "targets": {"aberration_arcsec": target},
        "sigma": {"aberration_arcsec": sigma},
        "meta": {"light_time_minutes": [low, high], "input_fraction": fraction},
    }
    # Off-grid, asked and not scored: Mars and Jupiter as observing platforms (light-times and periods made up in proportion).
    probes = [
        {"inputs": {"light_time_sun_to_earth_s": 690.0, "orbital_period_s": 59355000.0}, "n": {"aberration_arcsec": 1}},
        {"inputs": {"light_time_sun_to_earth_s": 2340.0, "orbital_period_s": 374330000.0}, "n": {"aberration_arcsec": 1}},
    ]
    return {"cases": [case], "probe_inputs": probes}
