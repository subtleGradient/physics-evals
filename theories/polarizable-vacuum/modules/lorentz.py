"""The null tests and the polarization of gravitational waves in the polarizable vacuum.

K is a scalar and multiplies the permittivity and the permeability alike.  A region of uniform K
is therefore the ordinary vacuum with rescaled units: Maxwell's equations keep their form, with
c/K for c, and matter, which the model takes to be held together electromagnetically, rescales
with them (P2).  The model is an ether theory of Lorentz's kind: a medium at rest in one frame,
light at one speed in it, and matter whose internal forces propagate at that same speed.  The
calculation of what a moving laboratory then measures is the one in theories/ether-lorentz and is
borrowed from it, not rewritten.  Two statements are the model's own: all bodies fall alike, by
assumption, and its waves are scalar.
"""
from pe_theory import borrow, observable

borrow("ether-lorentz", "modules/lorentz.py")


@observable("freefall.eotvos_parameter")
def eotvos_parameter(inputs, ctx):
    """P2: every mass scales with the same power of K, whatever it is made of.  Zero by assumption; the
    model has no calculation that could respond to the eval's handle."""
    return {"eotvos_parameter": 0.0}


@observable("gw.polarization_content")
def polarization_content(inputs, ctx):
    """The only gravitational degree of freedom is K.  A wave of K changes all lengths by 1/sqrt(K) and
    all rates by 1/sqrt(K) at once: it is a scalar wave, with no transverse-traceless part, for every source."""
    answer = {"no_tensor_scalar_only": 1.0, "no_tensor_vector_only": 0.0, "no_tensor_vector_and_scalar": 0.0}
    return {name: answer[name] for name in ctx.outputs}
