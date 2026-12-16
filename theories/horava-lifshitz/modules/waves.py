"""Tensor waves in the low-energy limit of Horava gravity.

Gumrukcuoglu, Saravani and Sotiriou, arXiv:1711.08845, Eq. (4): the two tensor polarizations travel
at c_T^2 = 1 / (1 - beta) in the infrared, in units of the speed of light of matter.  beta is a free
coupling of the action; see theory.yaml for the value declared.
"""
import math

from pe_theory import observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    return {"c_over_vgw_minus_1": math.sqrt(1.0 - ctx.parameters["beta"]) - 1.0}
