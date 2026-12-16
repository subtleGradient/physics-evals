"""Newton's Moon test (Principia, Book III, Proposition IV), as one question.

Inputs: the Moon's mean distance in radii of the Earth (the mean of the five values Newton lists, his
correction of Tycho's included), the sidereal month, and the circumference of the Earth in Paris feet.
Target: the distance a body falls from rest in its first second at the surface, from Huygens's
seconds pendulum, as Newton prints it.  The error is that of the Moon's distance (the spread of the
five astronomers), which enters as its cube; the pendulum's own error is negligible beside it.
"""
import math

import yaml

LINES_PER_FOOT = 144.0       # 12 inches of 12 lines
# Questions with no measured answer: (distance in radii, period in seconds, circumference).  Round numbers, not data.
OFF_GRID = [(30.0, 1.0e6, 1.0e8), (6.6, 86164.0, 1.3e8), (400.0, 3.0e7, 5.0e7)]
NAMES = ("orbit_radius_in_body_radii", "orbital_period_s", "body_circumference_paris_feet")


def build(ctx):
    spec = yaml.safe_load(ctx.data("hist-principia/book3.yaml").read_text(encoding="utf-8"))
    typed = {entry["id"]: entry["value"] for entry in spec["numbers"]}
    distances = [typed[f"moon_distance_{name}"] for name in ("ptolemy", "vendelin_huygens", "copernicus", "street", "tycho_corrected")]
    distance = sum(distances) / len(distances)
    spread = math.sqrt(sum((value - distance) ** 2 for value in distances) / (len(distances) - 1))
    days, hours, minutes = typed["moon_period"]
    period = 86400.0 * days + 3600.0 * hours + 60.0 * minutes
    feet, inch, line, fraction = typed["fall_huygens_feet_inch_lines"]
    fall = feet + inch / 12.0 + (line + fraction) / LINES_PER_FOOT
    pendulum_feet, pendulum_lines, pendulum_fraction = typed["seconds_pendulum_feet_lines"]
    pendulum = pendulum_feet + (pendulum_lines + pendulum_fraction) / LINES_PER_FOOT
    # The pendulum is printed to half a line; a uniform rounding error of that step.
    pendulum_relative = (0.5 / LINES_PER_FOOT) / math.sqrt(12.0) / pendulum
    distance_relative = 3.0 * spread / distance          # the fall goes as the cube of the distance in radii
    relative = math.hypot(distance_relative, pendulum_relative)
    case = {
        "id": "moon-and-seconds-pendulum",
        "inputs": dict(zip(NAMES, (distance, period, float(typed["earth_circumference_paris_feet"])))),
        "targets": {"fall_first_second_paris_feet": fall},
        "sigma": {"fall_first_second_paris_feet": relative * fall},
        "meta": {"moon_distances_listed": distances, "moon_distance_sd": spread, "newton_adopted_distance": typed["moon_distance_adopted"],
                 "newton_printed_fall": typed["fall_newton_paris_feet"], "seconds_pendulum_paris_feet": pendulum,
                 "fall_from_pendulum_check": math.pi ** 2 * pendulum / 2.0,
                 "relative_sigma_terms": {"moon_distance_cubed": distance_relative, "pendulum_rounding": pendulum_relative}},
    }
    probes = [{"inputs": dict(zip(NAMES, values)), "n": {"fall_first_second_paris_feet": 1}} for values in OFF_GRID]
    return {"cases": [case], "probe_inputs": probes}
