"""Thomson's classical scattering of electromagnetic waves by a free electron.

A plane wave of electric amplitude E_0 and angular frequency w drives a free electron: m a = -e E_0 cos(w t).
An accelerated charge radiates the power  e^2 <a^2> / (6 pi epsilon_0 c^3)  (Larmor), here
e^4 E_0^2 / (12 pi epsilon_0 m^2 c^3).  The wave carries the intensity  epsilon_0 c E_0^2 / 2.  Their ratio is an
area, the same at every frequency:

    sigma_0 = (8 pi / 3) r^2,    r = e^2 / (4 pi epsilon_0 m c^2).

The scattered wave has the frequency of the driving one.
"""
import math

from pe_theory import Abstain, observable


def thomson_cross_section_m2(constants):
    radius = constants["e"] ** 2 / (4.0 * math.pi * constants["epsilon_0"] * constants["m_e"] * constants["c"] ** 2)
    return 8.0 * math.pi / 3.0 * radius ** 2


@observable("photon.incoherent_cross_section")
def scattering_per_electron(inputs, ctx):
    barn = thomson_cross_section_m2(ctx.constants) / 1.0e-28
    energies = inputs["photon_energy_mev"]
    return {"cross_section_b_per_electron": [barn] * len(energies) if isinstance(energies, (list, tuple)) else barn}


@observable("photon.spectrum_feature")
def spectrum_feature(inputs, ctx):
    raise Abstain("a classical wave has no quanta: energy is given to the electron continuously, so there is no Compton edge, "
                  "no escape peak and no annihilation line in this theory")
