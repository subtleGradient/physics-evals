"""A light quantum of energy E and momentum E/c striking an electron that obeys Newton's mechanics.

Electron: kinetic energy T = p^2 / 2m, no rest energy.  Photon before: (E, E/c along x).  After:
energy E' at angle t.  Conservation of energy and momentum:

    E - E' = p^2 / 2m,     (pc)^2 = E^2 + E'^2 - 2 E E' cos t.

With R = m c^2 (here only a unit: the electron's mass times c^2, no energy content implied):

    E'^2 - 2 E' (E cos t - R) + E^2 - 2 R E = 0
    E' = (E cos t - R) + sqrt((E cos t - R)^2 - E^2 + 2 R E).

For E << R this is Compton's formula to first order in E/R.  It departs at gamma-ray energies:
the electron may take any energy up to the point where cos t would have to exceed 1 or E'
would have to be negative, which gives

    T_max = E - E'(t = 180 degrees)   when that E' is positive, i.e. E < 2R,
    T_max = min(E, 2R)                otherwise (the photon can be stopped, or the limit cos t = 1
                                       is reached at E - E' = 2R, whichever comes first).
"""
import math

from pe_theory import Abstain, observable

ANGSTROM_M = 1.0e-10
EV_PER_KEV = 1000.0


def rest_unit_kev(ctx):
    return ctx.constants["m_e"] * ctx.constants["c"] ** 2 / ctx.constants["e"] / EV_PER_KEV


def scattered_energy(energy, cos_angle, rest):
    """E' at a given angle, or None where Newtonian kinematics has no solution."""
    b = energy * cos_angle - rest
    disc = b * b - energy * energy + 2.0 * rest * energy
    if disc < 0:
        return None
    root = b + math.sqrt(disc)
    return root if root > 0 else None


def largest_transfer(energy, rest):
    """Maximum of E - E' over the allowed angles.

    From the two conservation laws, cos t = (E^2 + E'^2 - 2R(E - E')) / (2 E E').  cos t <= 1 needs
    (E - E')^2 <= 2R (E - E'), i.e. E - E' <= 2R.  cos t >= -1 needs (E + E')^2 >= 2R (E - E'),
    which holds for every E' >= 0 once E >= 2R, and down to the backscatter root below that."""
    back = scattered_energy(energy, -1.0, rest)
    if back is not None:
        return energy - back
    return min(energy, 2.0 * rest)


@observable("photon.compton_edge")
def compton_edge(inputs, ctx):
    energy = inputs["gamma_energy_kev"]
    if energy <= 0:
        raise Abstain("no photon: the energy must be positive")
    return {"compton_edge_kev": largest_transfer(energy, rest_unit_kev(ctx))}


@observable("scattering.scattered_wavelength")
def scattered_wavelength(inputs, ctx):
    h, c, e = ctx.constants["h"], ctx.constants["c"], ctx.constants["e"]
    rest = rest_unit_kev(ctx)
    primary = inputs["primary_wavelength_angstrom"]
    energy = h * c / (primary * ANGSTROM_M) / e / EV_PER_KEV
    out = []
    for angle in inputs["scattering_angle_deg"]:
        scattered = scattered_energy(energy, math.cos(math.radians(angle)), rest)
        if scattered is None:
            raise Abstain("Newtonian kinematics has no scattering at this angle and energy")
        out.append(primary * energy / scattered)
    return {"scattered_wavelength_angstrom": out}


@observable("photon.pair_peaks")
def pair_peaks(inputs, ctx):
    raise Abstain("out of scope: Newtonian mechanics gives matter no rest energy; light cannot become an electron pair and a pair cannot become light")
