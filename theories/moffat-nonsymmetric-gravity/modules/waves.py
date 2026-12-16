"""Waves in Moffat's massive nonsymmetric gravity, linear approximation (gr-qc/9411006, Sec. 3).

"The antisymmetric and symmetric field equations ... decouple to lowest order; the symmetric
equations are the usual Einstein field equations in the linear approximation.  The skew equations
are (box + mu^2) psi = J" (Eqs. 3.6-3.7).  So the long-range radiation is that of linearized general
relativity: two tensor polarizations on the light cone.  The antisymmetric field is a massive
spin-1+ field (Eq. 3.13-3.14); a massive field is dispersive and of range 1/mu, and the paper gives
no value of mu, so nothing is said here about an admixture of it in a detector.
"""
from pe_theory import observable


@observable("gw.speed")
def gw_speed(inputs, ctx):
    return {"c_over_vgw_minus_1": 0.0}


@observable("gw.polarization_content")
def polarization_content(inputs, ctx):
    return {name: 0.0 for name in ctx.outputs}
