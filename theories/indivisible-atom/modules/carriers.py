"""Electricity carried by whole atoms: what was expected of cathode rays before 1897.

Dalton's atoms are not divided.  Faraday's laws of electrolysis say that a fixed quantity of electricity
goes with each chemical equivalent; read atomically (Helmholtz 1881), each monovalent ion carries one
atom of electricity.  A stream of negative electricity through a gas is then a stream of charged atoms or
molecules, and the lightest possible carrier is the hydrogen ion, with the mass-to-charge ratio that
electrolysis measures (Thomson 1897, p. 310: "the value 10^-4, which is the smallest value of this
quantity previously known, and which is the value for the hydrogen ion in electrolysis").

The answers below take the hydrogen ion in every gas.  That is the case most favourable to the theory:
in air or carbonic acid the carriers would be at least twelve times heavier.  The mechanics is
Newton's, as it would have been in 1897.
"""
import math

from pe_theory import Abstain, observable

EMU_OF_CHARGE_IN_COULOMB = 10.0
GRAM_PER_KILOGRAM = 1000.0


def hydrogen_ion_mass_to_charge_g_per_emu(ctx):
    return ctx.constants["m_p"] * GRAM_PER_KILOGRAM / (ctx.constants["e"] / EMU_OF_CHARGE_IN_COULOMB)


@observable("cathode_rays.magnetic_rigidity")
def cathode_ray_rigidity(inputs, ctx):
    """(1/2) m v^2 = e (W/Q) and m v = e H rho give H rho = sqrt(2 (m/e) (W/Q))."""
    energies = inputs["energy_per_charge_erg_per_emu"]
    energies = energies if isinstance(energies, list) else [energies]
    if any(energy <= 0 for energy in energies):
        raise Abstain("the energy per unit charge must be positive")
    ratio = hydrogen_ion_mass_to_charge_g_per_emu(ctx)
    return {"log10_magnetic_rigidity_gauss_cm": [0.5 * math.log10(2.0 * ratio * energy) for energy in energies]}


@observable("cathode_rays.equal_deflexion_angle")
def cathode_ray_equal_deflexion(inputs, ctx):
    """theta = (e/m) F l / v^2 and phi = (e/m) H l / v; equal when v = F/H, and then theta = (e/m) H^2 l / F."""
    electric, magnetic, length = inputs["electric_intensity_emu"], inputs["magnetic_force_gauss"], inputs["plate_length_cm"]
    electric = electric if isinstance(electric, list) else [electric]
    magnetic = magnetic if isinstance(magnetic, list) else [magnetic]
    if len(electric) != len(magnetic) or length <= 0 or any(value <= 0 for value in electric + magnetic):
        raise Abstain("one positive electric intensity and one positive magnetic force per run are needed")
    ratio = hydrogen_ion_mass_to_charge_g_per_emu(ctx)
    return {"log10_deflexion_rad": [math.log10(force ** 2 * length / (ratio * field)) for field, force in zip(electric, magnetic)]}
