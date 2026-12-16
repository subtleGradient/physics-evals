"""Compton's quantum theory of scattering, May 1923 (Phys. Rev. 21, 483).

Kinematics (pp. 485-486).  A quantum of energy h nu_0 and momentum h nu_0 / c is scattered through the angle
theta by a free electron at rest.  Conservation of energy and momentum with the relativistic electron gives

    nu_theta = nu_0 / (1 + 2 alpha sin^2(theta / 2)),     alpha = h nu_0 / m c^2              (Eq. 3)
    lambda_theta - lambda_0 = (2 h / m c) sin^2(theta / 2)                                     (abstract)

Rate (pp. 487-493).  Not derived from a quantum law of radiation: the scattering electron is taken to radiate
classically while moving forward with the speed beta = alpha / (1 + alpha) that makes the Doppler shift equal
to Eq. (3), and the number of quanta is fixed by requiring the classical intensity in the forward direction.
The energy removed from the beam per electron is then

    sigma = sigma_0 / (1 + 2 alpha),     sigma_0 = (8 pi / 3) (e^2 / m c^2)^2  (Thomson)       (Eq. 28)

(Gaussian units in the paper; SI below.)
"""
import math

from pe_theory import Abstain, observable


def quantum_over_rest_energy(energy_ev, constants):
    """alpha of the paper: h nu / m c^2."""
    return energy_ev * constants["eV"] / (constants["m_e"] * constants["c"] ** 2)


@observable("photon.scattered_wavelength_shift")
def wavelength_shift(inputs, ctx):
    c = ctx.constants
    half = math.radians(inputs["scattering_angle_deg"]) / 2.0
    return {"wavelength_shift_m": 2.0 * c["h"] / (c["m_e"] * c["c"]) * math.sin(half) ** 2}


@observable("photon.spectrum_feature")
def spectrum_feature(inputs, ctx):
    if inputs["feature"] != "compton_edge":
        raise Abstain("the theory of 1923 has one quantum and one electron: no positron, no creation or annihilation of pairs")
    energy_kev = inputs["photon_energy_kev"]
    alpha = quantum_over_rest_energy(energy_kev * 1.0e3, ctx.constants)
    return {"feature_energy_kev": energy_kev - energy_kev / (1.0 + 2.0 * alpha)}      # Eq. (3) at theta = 180 degrees


@observable("photon.incoherent_cross_section")
def scattering_per_electron(inputs, ctx):
    c = ctx.constants
    radius = c["e"] ** 2 / (4.0 * math.pi * c["epsilon_0"] * c["m_e"] * c["c"] ** 2)
    thomson_barn = 8.0 * math.pi / 3.0 * radius ** 2 / 1.0e-28
    energies = inputs["photon_energy_mev"]
    scalar = not isinstance(energies, (list, tuple))
    values = [thomson_barn / (1.0 + 2.0 * quantum_over_rest_energy(energy * 1.0e6, c)) for energy in ([energies] if scalar else energies)]
    return {"cross_section_b_per_electron": values[0] if scalar else values}
