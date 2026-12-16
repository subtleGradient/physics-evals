"""Aberration of starlight for corpuscles of light (Bradley's explanation, 1729).

A corpuscle that comes down a telescope at speed c while the telescope moves sideways at speed v
stays on the axis only if the tube is tilted forward by the angle whose tangent is v / c (rain
falling past a moving carriage).  On a circular orbit of radius c tau, described in the time T,
v / c = 2 pi tau / T: the speed of light cancels.
"""
import math

from pe_theory import observable


@observable("light.annual_aberration")
def annual_aberration(inputs, ctx):
    ratio = 2.0 * math.pi * inputs["light_time_sun_to_earth_s"] / inputs["orbital_period_s"]
    return {"aberration_arcsec": math.degrees(math.atan(ratio)) * 3600.0}
