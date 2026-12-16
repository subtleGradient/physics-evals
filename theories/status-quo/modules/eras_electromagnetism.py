"""The electric-era evals of the electromagnetism pack (evals/electromagnetism/hist-*).

Maxwell's equations in a medium of dielectric capacity K and magnetic capacity mu have transverse
wave solutions of speed V = 1 / sqrt(K mu) (Treatise, art. 786; in modern symbols 1 / sqrt(eps mu)).
The force between charges defines the electrostatic unit of charge (K = 1 in air), the force between
currents the electromagnetic unit (mu = 1 in air); written in either system the product K mu for air
is 1 / v^2, where v is the number of electrostatic units in one electromagnetic unit.  So V = v.
Nothing else is needed, and no value of the speed of light is taken from optics: the answer is the
bench measurement returned as a speed.
"""
import math

from pe_theory import Abstain, observable

# Thomson's units are C.G.S. electromagnetic; the constants arrive in SI.
EMU_OF_CHARGE_IN_COULOMB = 10.0
GRAM_PER_KILOGRAM = 1000.0
CM_PER_M = 100.0


@observable("light.speed_from_unit_ratio")
def light_speed_from_unit_ratio(inputs, ctx):
    ratios = inputs["units_ratio_m_s"]
    ratios = ratios if isinstance(ratios, list) else [ratios]
    if any(ratio <= 0 for ratio in ratios):
        raise Abstain("the ratio of the units is a positive velocity")
    relative_permittivity = relative_permeability = 1.0        # air, to three parts in ten thousand
    return {"light_speed_m_s": [ratio / (relative_permittivity * relative_permeability) ** 0.5 for ratio in ratios]}


def electron_mass_to_charge_g_per_emu(ctx):
    return ctx.constants["m_e"] * GRAM_PER_KILOGRAM / (ctx.constants["e"] / EMU_OF_CHARGE_IN_COULOMB)


@observable("cathode_rays.magnetic_rigidity")
def cathode_ray_rigidity(inputs, ctx):
    """Cathode rays are electrons, whatever the gas and the cathode.  A particle of charge e and kinetic
    energy T has momentum p with p^2 = 2 m T (1 + T / (2 m c^2)) (special relativity; the bracket is
    1.01 to 1.02 for the fastest rays of 1897), and moves in a field H on a circle of radius rho with
    H rho = p / e in electromagnetic units.  With T / e = W/Q as measured:

        H rho = sqrt( 2 (m/e) (W/Q) (1 + (W/Q) / (2 (m/e) c^2)) ).
    """
    energies = inputs["energy_per_charge_erg_per_emu"]
    energies = energies if isinstance(energies, list) else [energies]
    if any(energy <= 0 for energy in energies):
        raise Abstain("the energy per unit charge must be positive")
    ratio = electron_mass_to_charge_g_per_emu(ctx)
    rest = ratio * (ctx.constants["c"] * CM_PER_M) ** 2                    # m c^2 / e, erg per e.m.u.
    return {"log10_magnetic_rigidity_gauss_cm": [0.5 * math.log10(2.0 * ratio * energy * (1.0 + energy / (2.0 * rest))) for energy in energies]}


@observable("cathode_rays.equal_deflexion_angle")
def cathode_ray_equal_deflexion(inputs, ctx):
    """Between plates of length l an electric intensity F gives an electron of speed v the transverse
    momentum e F l / v, so the angle is theta = e F l / (gamma m v^2); a magnetic force H over the same
    length gives phi = e H l / (gamma m v).  When H is adjusted so that phi = theta, v = F / H and

        theta = (e/m) H^2 l / (gamma F),     gamma = 1 / sqrt(1 - (F/H)^2 / c^2).

    Uniform fields over the length of the plates and none outside, small angles.
    """
    electric, magnetic, length = inputs["electric_intensity_emu"], inputs["magnetic_force_gauss"], inputs["plate_length_cm"]
    electric = electric if isinstance(electric, list) else [electric]
    magnetic = magnetic if isinstance(magnetic, list) else [magnetic]
    if len(electric) != len(magnetic) or length <= 0 or any(value <= 0 for value in electric + magnetic):
        raise Abstain("one positive electric intensity and one positive magnetic force per run are needed")
    ratio = electron_mass_to_charge_g_per_emu(ctx)
    light = ctx.constants["c"] * CM_PER_M
    angles = []
    for field, force in zip(electric, magnetic):
        beta = field / force / light
        if beta >= 1:
            raise Abstain("the fields given would need a speed above that of light")
        angles.append(math.log10(force ** 2 * length * math.sqrt(1.0 - beta ** 2) / (ratio * field)))
    return {"log10_deflexion_rad": angles}
