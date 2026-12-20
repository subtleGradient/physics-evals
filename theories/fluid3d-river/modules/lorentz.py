"""Motion through the fluid is undetectable (borrowed from ether-lorentz, the row this draft extends: all matter is waves of the fluid, R2); waves are longitudinal."""
from pe_theory import borrow, observable

borrow("ether-lorentz", "modules/lorentz.py")


@observable("freefall.eotvos_parameter")
def eotvos_parameter(inputs, ctx):
    # R2: every excitation moves on the acoustic metric of the flow, whatever it is made of.
    # The draft has no room for a composition dependence, so it does not respond to the handle.
    return {"eotvos_parameter": 0.0}


@observable("gw.polarization_content")
def polarization_content(inputs, ctx):
    # An ideal fluid carries no shear: its waves are longitudinal (scalar) only.
    return {name: (1.0 if name == "no_tensor_scalar_only" else 0.0) for name in ctx.outputs}
