"""Motion through the fluid is detectable (borrowed from ether-rigid, the row this draft extends: absolute time, S1, and light at c relative to the fluid, S4); free fall is universal; waves are longitudinal."""
from pe_theory import borrow, observable

borrow("ether-rigid", "modules/lorentz.py")


@observable("freefall.eotvos_parameter")
def eotvos_parameter(inputs, ctx):
    # S3: a body's acceleration is that of the fluid around it, whatever the body is made of.
    # The draft has no room for a composition dependence, so it does not respond to the handle.
    return {"eotvos_parameter": 0.0}


@observable("gw.polarization_content")
def polarization_content(inputs, ctx):
    # An ideal fluid carries no shear: its waves are longitudinal (scalar) only.
    return {name: (1.0 if name == "no_tensor_scalar_only" else 0.0) for name in ctx.outputs}
