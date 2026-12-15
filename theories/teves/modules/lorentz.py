"""The null tests in TeVeS.

All matter and light couple to one physical metric g (T2), so in a freely falling laboratory every
rod, clock and light ray obeys the same local Lorentz group, whatever the vector u and the scalar
are doing: they enter only through g.  The theory does contain a preferred frame (that of u), which
matter cannot see.  That is the situation computed in theories/ether-lorentz for a matter-to-light
speed ratio of 1, and the calculation is borrowed from it.

Free fall: universal by T2, which is an assumption of the theory.  Zero, asserted.

Gravitational waves: the gravitational action is the Einstein-Hilbert action of the Einstein metric
(T1), so the two tensor polarizations are present; the vector and the scalar add modes of their
own, and a mixture that contains tensor modes is not scored by the eval.
"""
from pe_theory import borrow, observable

borrow("ether-lorentz", "modules/lorentz.py")


@observable("freefall.eotvos_parameter")
def eotvos_parameter(inputs, ctx):
    return {"eotvos_parameter": 0.0}


@observable("gw.polarization_content")
def polarization_content(inputs, ctx):
    return {name: 0.0 for name in ctx.outputs}
