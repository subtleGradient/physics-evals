"""The nucleus as a drop of incompressible, uniformly charged liquid.

Weizsaecker (1935), Bethe & Bacher (1936).  Three terms are continuum mechanics:

    volume    + a_v A                     every element of the medium is bound alike
    surface   - a_s A^(2/3)               surface tension: 4 pi R^2 sigma with R = r0 A^(1/3)
    Coulomb   - (3/5) (Ze)^2 / (4 pi eps0 R)   electrostatic self-energy of the same sphere

and two are not, and are declared as additions (see README):

    asymmetry - a_a (N - Z)^2 / A         the medium has two components that prefer equal density
    pairing   +/- a_p / A^(1/2)           even-even nuclei are more bound, odd-odd less

The drop has one length, r0.  It fixes the radius, R = r0 A^(1/3), and therefore the
Coulomb energy: there is no separate Coulomb coefficient.
"""
import math

from pe_theory import Abstain, observable


def coulomb_coefficient_mev(ctx):
    """(3/5) e^2 / (4 pi eps0 r0) in MeV."""
    constants = ctx.constants
    joule_metre = constants["e"] ** 2 / (4 * math.pi * constants["epsilon_0"])
    mev_fm = joule_metre / (1e6 * constants["eV"]) / 1e-15
    return 3 / 5 * mev_fm / ctx.parameters["r0_fm"]


def parity(count):
    """+1 for an even count, -1 for an odd one."""
    return math.cos(math.pi * count)


def binding(z, n, ctx):
    """Binding energy in MeV of a drop of Z protons and N neutrons; a single nucleon is not a drop."""
    a = z + n
    if z < 0 or n < 0 or a < 1:
        raise Abstain("no such nucleus")
    if a == 1:
        return 0.0
    p = ctx.parameters
    return (p["a_volume_mev"] * a
            - p["a_surface_mev"] * a ** (2 / 3)
            - coulomb_coefficient_mev(ctx) * z * z / a ** (1 / 3)
            - p["a_asymmetry_mev"] * (n - z) ** 2 / a
            + p["a_pairing_mev"] * (parity(z) + parity(n)) / 2 / math.sqrt(a))


def with_sigma(outputs, sigma):
    return outputs, {"sigma": {name: sigma for name in outputs}}


@observable("nucleus.binding_energy")
def binding_energy(inputs, ctx):
    value = binding(inputs["Z"], inputs["N"], ctx)
    return with_sigma({"binding_energy_mev": value}, ctx.parameters["sigma_binding_mev"])


@observable("nucleus.charge_radius")
def charge_radius(inputs, ctx):
    """rms radius of a uniformly charged sphere of radius R: sqrt(3/5) R."""
    a = inputs["Z"] + inputs["N"]
    radius = ctx.parameters["r0_fm"] * a ** (1 / 3)
    return with_sigma({"charge_radius_fm": math.sqrt(3 / 5) * radius}, ctx.parameters["sigma_radius_fm"])


@observable("nucleus.mirror_binding_difference")
def mirror_difference(inputs, ctx):
    """Only the Coulomb term changes when Z and N are exchanged."""
    z, n = inputs["Z"], inputs["N"]
    value = binding(z, n, ctx) - binding(n, z, ctx)
    return with_sigma({"mirror_difference_mev": value}, ctx.parameters["sigma_mirror_mev"])


def phonon_energy_mev(multipole, z, n, ctx):
    """hbar omega of the surface oscillation of order lambda of a charged incompressible drop with
    irrotational flow (Rayleigh 1879; Bohr & Mottelson, Nuclear Structure II, appendix 6A):

        C = (lambda - 1)(lambda + 2) R^2 S - (3 / 2 pi) (lambda - 1)/(2 lambda + 1) (Ze)^2 / (4 pi eps0 R)
        B = (3 / 4 pi lambda) A m R^2,        hbar omega = hbar sqrt(C / B)

    with the surface tension S fixed by the surface energy, 4 pi R^2 S = a_s A^(2/3).  No new number."""
    constants, p = ctx.constants, ctx.parameters
    a = z + n
    mev = 1e6 * constants["eV"]
    radius = p["r0_fm"] * a ** (1 / 3)
    surface = p["a_surface_mev"] * a ** (2 / 3) / (4 * math.pi)                       # R^2 S
    coulomb = coulomb_coefficient_mev(ctx) * 5 / 3 * z * z / a ** (1 / 3)             # (Ze)^2 / (4 pi eps0 R)
    stiffness = ((multipole - 1) * (multipole + 2) * surface
                 - 3 / (2 * math.pi) * (multipole - 1) / (2 * multipole + 1) * coulomb)
    if stiffness <= 0:
        raise Abstain("the drop is unstable against this deformation")
    rest_energy = (z * constants["m_p"] + n * constants["m_n"]) * constants["c"] ** 2 / mev
    inertia = 3 / (4 * math.pi * multipole) * rest_energy * radius ** 2               # B c^2, MeV fm^2
    hbar_c = constants["hbar"] * constants["c"] / mev / 1e-15
    return hbar_c * math.sqrt(stiffness / inertia)


@observable("nucleus.excitation_energy")
def excitation_energy(inputs, ctx):
    """Harmonic surface phonons.  2+_1 and 3-_1 are one phonon of order 2 and 3; the first excited 0+ is
    the two-quadrupole-phonon state (an incompressible drop has no breathing mode); the lowest 4+ is the
    lower of two quadrupole phonons and one phonon of order 4."""
    z, n = inputs["Z"], inputs["N"]
    state = (inputs["J"], inputs["parity"], inputs["order"])
    if state == (2, 1, 1):
        value = phonon_energy_mev(2, z, n, ctx)
    elif state == (3, -1, 1):
        value = phonon_energy_mev(3, z, n, ctx)
    elif state == (0, 1, 2):
        value = 2 * phonon_energy_mev(2, z, n, ctx)
    elif state == (4, 1, 1):
        value = min(2 * phonon_energy_mev(2, z, n, ctx), phonon_energy_mev(4, z, n, ctx))
    else:
        raise Abstain("only the lowest surface-phonon states of an even-even drop are worked out")
    return with_sigma({"excitation_energy_mev": value}, value * ctx.parameters["sigma_excitation_fraction"])


@observable("nucleus.separation_energies")
def separation_energies(inputs, ctx):
    z, n = inputs["Z"], inputs["N"]
    here = binding(z, n, ctx)
    outputs = {}
    if "s_n_mev" in ctx.outputs:
        outputs["s_n_mev"] = here - binding(z, n - 1, ctx)
    if "s_p_mev" in ctx.outputs:
        outputs["s_p_mev"] = here - binding(z - 1, n, ctx)
    return with_sigma(outputs, ctx.parameters["sigma_separation_mev"])


@observable("nucleus.shell_gaps")
def shell_gaps(inputs, ctx):
    """Second differences of a smooth surface: curvature, and no shells."""
    z, n = inputs["Z"], inputs["N"]
    here = binding(z, n, ctx)
    outputs = {}
    if "gap_2n_mev" in ctx.outputs:
        outputs["gap_2n_mev"] = 2 * here - binding(z, n - 2, ctx) - binding(z, n + 2, ctx)
    if "gap_2p_mev" in ctx.outputs:
        outputs["gap_2p_mev"] = 2 * here - binding(z - 2, n, ctx) - binding(z + 2, n, ctx)
    return with_sigma(outputs, ctx.parameters["sigma_gap_mev"])
