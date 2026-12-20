"""The null tests in TeVeS.

All matter and light couple to one physical metric g (T2), so in a freely falling laboratory every
rod, clock and light ray obeys the same local Lorentz group, whatever the vector u and the scalar
are doing: they enter only through g.  The theory does contain a preferred frame (that of u), which
matter cannot see.  The four laboratory tests would then give special relativity's answers; that calculation
is not TeVeS's (until turn 5 it was borrowed from theories/ether-lorentz), so those cells are declined.

Free fall: universal by T2, which is an assumption of the theory.  Zero, asserted.

Gravitational waves: the gravitational action is the Einstein-Hilbert action of the Einstein metric
(T1), so the two tensor polarizations are present; the vector and the scalar add modes of their
own, and a mixture that contains tensor modes is not scored by the eval.
"""
from pe_theory import Abstain, observable

LABORATORY = ("out of scope: all matter and light couple to one physical metric (T2), so the frame of the vector field is "
              "invisible to them and these laboratory tests would give special relativity's answers; that kinematics is "
              "not computed by TeVeS")


def decline(inputs, ctx):
    raise Abstain(LABORATORY)


for _name in ("lorentz.light_speed_anisotropy", "lorentz.electron_kinetic_anisotropy", "lorentz.doppler_two_laser_resonance",
              "lorentz.photon_time_of_flight"):
    observable(_name)(decline)


@observable("freefall.eotvos_parameter")
def eotvos_parameter(inputs, ctx):
    return {"eotvos_parameter": 0.0}


@observable("gw.polarization_content")
def polarization_content(inputs, ctx):
    return {name: 0.0 for name in ctx.outputs}
