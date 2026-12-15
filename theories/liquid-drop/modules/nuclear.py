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


@observable("nn.np_total_cross_section")
def np_total_cross_section(inputs, ctx):
    """Two classical drops of radius r0 touch when their centres pass within 2 r0: the geometric
    cross section pi (2 r0)^2, whatever the energy.  1 fm^2 = 10 mb."""
    return {"sigma_tot_mb": 10 * math.pi * (2 * ctx.parameters["r0_fm"]) ** 2}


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
