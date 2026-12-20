# Copied in turn 5 from theories/status-quo/modules/tabletop.py with only the answers this row gives (photoelectric.stopping_potential_difference, scattering.scattered_wavelength); the docstring is the original module's.
"""Table-top electromagnetism in the status quo (evals/electromagnetism).  Owner: pk-tabletop.

Five short calculations.  Three are kinematics of light quanta and of special relativity and are
derived here in full; one (magnetization by rotation) rests on two adopted results, named below;
one (the sign of contact charge) is equilibrium thermodynamics with an assumption about its
applicability.  For the charge density of a named polymer the status quo has no calculation and
says so.
"""
import math

from pe_theory import observable

ANGSTROM_M = 1.0e-10


# ---------------------------------------------------------------------------------------------
# Photoelectric effect
# ---------------------------------------------------------------------------------------------
@observable("photoelectric.stopping_potential_difference")
def stopping_potential_difference(inputs, ctx):
    """One quantum of energy h nu is absorbed by one electron.  The fastest electron leaves the metal
    with h nu - W, W being the least work of escape; a retarding potential V stops it when
    e V = h nu - W - (contact potential terms that do not depend on the light).  Between two lines
    everything but h nu drops out:  V2 - V1 = (h/e)(nu2 - nu1), the same for every metal.
    Frequencies are c over the given wavelengths; these are air wavelengths, and the refractive
    index of air (3 parts in 10^4) is neglected."""
    h, e, c = ctx.constants["h"], ctx.constants["e"], ctx.constants["c"]
    nu_first = c / (inputs["reference_wavelength_angstrom"] * ANGSTROM_M)
    nu_second = c / (inputs["wavelength_angstrom"] * ANGSTROM_M)
    return {"stopping_potential_difference_v": h / e * (nu_second - nu_first)}


# ---------------------------------------------------------------------------------------------
# Scattering of a quantum by a free electron (Compton)
# ---------------------------------------------------------------------------------------------
def compton_wavelength_m(constants):
    return constants["h"] / (constants["m_e"] * constants["c"])


@observable("scattering.scattered_wavelength")
def scattered_wavelength(inputs, ctx):
    """A quantum of energy hc/L and momentum h/L meets a free electron at rest.  Energy and momentum
    are conserved with the relativistic energy of the electron, E^2 = (pc)^2 + (mc^2)^2.  With the
    quantum leaving at angle t: p_e^2 = (h/L)^2 + (h/L')^2 - 2 (h/L)(h/L') cos t from momentum, and
    (hc/L - hc/L' + mc^2)^2 = (p_e c)^2 + (mc^2)^2 from energy.  Subtracting gives
        L' - L = (h/mc)(1 - cos t),
    independent of L.  Electrons bound more tightly than the energy transferred scatter without this
    shift; the question asks for the shifted line."""
    shift_angstrom = compton_wavelength_m(ctx.constants) / ANGSTROM_M
    primary = inputs["primary_wavelength_angstrom"]
    return {"scattered_wavelength_angstrom": [primary + shift_angstrom * (1.0 - math.cos(math.radians(angle)))
                                              for angle in inputs["scattering_angle_deg"]]}
