"""The null tests and the polarization of gravitational waves in the polarizable vacuum.

K is a scalar and multiplies the permittivity and the permeability alike.  A region of uniform K
is therefore the ordinary vacuum with rescaled units: Maxwell's equations keep their form, with
c/K for c, and matter, which the model takes to be held together electromagnetically, rescales
with them.  A uniform scalar singles out no frame, so a laboratory cannot detect its motion and
the calculations are those of special relativity; they are borrowed from theories/status-quo,
not rewritten.  The one place the scalar shows is its waves.
"""
from pe_theory import borrow, observable

borrow("status-quo", "modules/lorentz.py", exclude=["gw.polarization_content"])


@observable("gw.polarization_content")
def polarization_content(inputs, ctx):
    """The only gravitational degree of freedom is K.  A wave of K changes all lengths by 1/sqrt(K) and
    all rates by 1/sqrt(K) at once: it is a scalar wave, with no transverse-traceless part, for every source."""
    answer = {"no_tensor_scalar_only": 1.0, "no_tensor_vector_only": 0.0, "no_tensor_vector_and_scalar": 0.0}
    return {name: answer[name] for name in ctx.outputs}
