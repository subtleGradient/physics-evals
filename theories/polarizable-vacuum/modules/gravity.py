"""Gravity as a variable refractive index of the vacuum (Dicke 1957, Puthoff 2002).

A mass polarizes the vacuum: permittivity and permeability both become K times their free values, so
light travels at c/K, and every rod shrinks by 1/sqrt(K) and every clock slows by 1/sqrt(K).  Around
a static spherical mass the model's field equation has the solution

    K(r) = exp(2 G M / (r c^2)) .

Measured with such rods and clocks, space-time has the line element (the "exponential metric")

    ds^2 = -(1/K) c^2 dt^2 + K (dx^2 + dy^2 + dz^2) ,

in which light moves on null curves (speed c/K) and a test particle, whose Lagrangian is
-(m c^2 / sqrt(K)) sqrt(1 - K^2 v^2 / c^2), moves on timelike geodesics.  Written in the form
pe_geodesics wants, with r the isotropic radius:  A = 1/K,  B = K,  C = r^2 K.

To first post-Newtonian order this is the Schwarzschild geometry (gamma = beta = 1); it differs at
the next order, has no horizon (A > 0 everywhere) and a circular light orbit at r = 2GM/c^2 with
critical impact parameter 2e GM/c^2, against sqrt(27) GM/c^2.

The metric is all that is supplied here; every number comes out of sdk/python/pe_geodesics.py.
A static scalar K has no gravitomagnetic part: the frame-dragging question is declined.
"""
from pe_geodesics import StaticMetric, exp
from pe_gravity import register


def exponential_metric(gm, c):
    def index(r):
        """K(r), the refractive index of the vacuum."""
        return exp(2 * gm / (r * c ** 2))
    return StaticMetric(lambda r: 1 / index(r), index, lambda r: r * r * index(r), "exponential metric (polarizable vacuum)")


register(exponential_metric)
