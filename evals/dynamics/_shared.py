"""Shared by the evals of the dynamics pack: data files, constants of the reductions, reduction formulas.

The pack asks what a static field cannot answer: how fast gravity travels, how
binaries lose energy, whether self-gravitating bodies fall like test bodies,
whether a rest frame shows.  Almost none of these is published as "the quantity
was X +- dX".  They are published as bounds, as fitted multipliers of a
standard formula, or as parameters of a timing model.  Every step from a
published number to a scored target is a function in this file, with its
source, so that what the data reduction assumed can be read in one place.

No number from a paper is typed here.  They are in data/gravity-tests/ (typed
and machine-checked by the gravity pack) and data/dynamics-tests/ (typed by
this pack; python3 evals/dynamics/check_typed_numbers.py).
"""
import math
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from harness.constants import CONSTANTS  # noqa: E402

C = CONSTANTS["c"][0]
G = CONSTANTS["G"][0]
GM_SUN = CONSTANTS["GM_sun"][0]
AU = CONSTANTS["au"][0]
PC = CONSTANTS["pc"][0]
ARCSEC = CONSTANTS["arcsec"][0]
DAY = CONSTANTS["day"][0]
JULIAN_YEAR = CONSTANTS["julian_year"][0]
MPC = 1.0e6 * PC
T_SUN = GM_SUN / C ** 3                   # G M_sun / c^3 in seconds (nominal solar mass parameter)

_CACHE = {}


def load(ctx, name, source="gravity-tests"):
    """data/<source>/<name>.yaml"""
    key = (source, name)
    if key not in _CACHE:
        _CACHE[key] = yaml.safe_load(ctx.data(f"{source}/{name}.yaml").read_text(encoding="utf-8"))
    return _CACHE[key]


def own(ctx, name):
    """data/dynamics-tests/<name>.yaml"""
    return load(ctx, name, "dynamics-tests")


def symmetric(entry):
    """[value, sigma] or [value, +, -]  ->  (value, sigma); asymmetric errors are averaged."""
    if len(entry) == 2:
        return float(entry[0]), float(entry[1])
    value, plus, minus = entry
    return float(value), 0.5 * (float(plus) + float(minus))


# --- gravitational-wave speed from one coincident event --------------------------------------------

def slowness_window(arrival_delay_s, emission_lags_s, distance_mpc):
    """c/v_gw - 1 for the two ends of an assumed window of emission lags.

    The light left  lag  seconds after the gravitational wave and arrived  delay  seconds after
    it, so the wave took  lag - delay  seconds longer than the light over the distance D:
        c/v_gw - 1 = (lag - delay) c / D        (first order in the difference).
    """
    light_time = distance_mpc * MPC / C
    return [(lag - arrival_delay_s) / light_time for lag in emission_lags_s]


def box_as_gaussian(lo, hi, extra_sigma=0.0):
    """Mean and standard deviation of a flat distribution on [lo, hi], with an independent Gaussian error added."""
    return 0.5 * (lo + hi), math.sqrt((hi - lo) ** 2 / 12.0 + extra_sigma ** 2)
