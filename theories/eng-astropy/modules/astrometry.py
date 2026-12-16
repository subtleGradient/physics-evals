"""ERFA, the astrometry library under astropy, answering two questions about the direction of starlight.

ERFA ("Essential Routines for Fundamental Astronomy") is the BSD-licensed twin of the IAU's SOFA
library; astropy's coordinate transformations call it, and so does most observatory software.  Two of
its routines are used here as they stand:

  ld   deflection of light by a solar-system body (first post-Newtonian order of general relativity)
  ab   aberration of starlight for an observer moving at a given fraction of the speed of light

The adapter only prepares their arguments: unit vectors, the mass of the body in solar masses (from the
GM in the request and ERFA's own constants for the Sun), the observer's speed over the speed of light
(circumference of the orbit in light-seconds over the period).
"""
import math

import numpy as np
from pe_theory import observable, Abstain

try:
    import erfa
except Exception as error:  # the virtualenv is absent
    erfa = None
    _WHY = f"library not installed: pyerfa ({type(error).__name__}); see docs/ENGINEERING.md"


def _angle(first, second):
    return math.atan2(float(np.linalg.norm(np.cross(first, second))), float(np.dot(first, second)))


@observable("light.deflection")
def light_deflection(inputs, ctx):
    if erfa is None:
        raise Abstain(_WHY)
    solar_gm = erfa.SRS * erfa.DAU * erfa.CMPS ** 2 / 2.0        # ERFA's Schwarzschild radius of the Sun (in au) as a GM
    elongation = math.radians(inputs["elongation_deg"])
    to_observer = np.array([1.0, 0.0, 0.0])                      # from the body to the observer
    to_source = np.array([-math.cos(elongation), math.sin(elongation), 0.0])   # from the observer; the source is at infinity
    deflected = erfa.ld(inputs["gm_m3_s2"] / solar_gm, to_source, to_source, to_observer,
                        inputs["observer_distance_m"] / erfa.DAU, 1e-12)
    return {"deflection_arcsec": math.degrees(_angle(to_source, deflected)) * 3600.0}


@observable("light.annual_aberration")
def annual_aberration(inputs, ctx):
    if erfa is None:
        raise Abstain(_WHY)
    speed = 2.0 * math.pi * inputs["light_time_sun_to_earth_s"] / inputs["orbital_period_s"]      # in units of c
    star = np.array([0.0, 0.0, 1.0])                             # at the pole of the orbit
    seen = erfa.ab(star, np.array([speed, 0.0, 0.0]), 1.0, math.sqrt(1.0 - speed * speed))
    return {"aberration_arcsec": math.degrees(_angle(star, seen)) * 3600.0}
