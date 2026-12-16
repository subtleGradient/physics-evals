"""One electron outside a closed core: the next member of a series from two measured ones (quantum-defect theory).

Outside the core the potential is Coulomb's with charge z = Z - N.  A bound level of the valence electron is
then E = -Ry z^2 / (n - delta)^2, where pi delta is the phase that the core adds to the Coulomb wave.  That
phase is set at small distances, where the kinetic energy is tens of eV, so it varies slowly and smoothly with
the small binding energy T:

    delta(T) = a + b T / Ry + c (T / Ry)^2 + ...        (the Ritz expansion, 1903; justified by Seaton and Ham)

The core itself (a, b for each l and j) is NOT computed here: that is a many-body calculation which reaches
about 1e-4 of the binding energy, far from the 1e-6 of the measurements.  The two measured members given in
the question fix a and b; the module solves T = Ry z^2 / (n - a - b T / Ry)^2 for the level asked for.

Stated uncertainty, fixed before the answers were compared with the data: the first term left out, with its
coefficient c taken as large as the last one kept (|c| = |b|).  With two members the parabola through them
is undetermined by  c (t - t_near)(t - t_far),  t = T / Ry,  and  dT/d(delta) = 2 T / (n - delta).
It does not cover anything else (relativistic fine structure is inside a and b, per l and j).
"""
import math

from pe_theory import Abstain, observable


def rydberg_ev(constants, atomic_mass_u):
    """Rydberg energy with the reduced mass of the electron and the ion (atom minus one electron), eV."""
    infinite = constants["m_e"] * (constants["c"] * constants["alpha"]) ** 2 / 2 / constants["e"]
    ion_mass = atomic_mass_u * constants["m_u"] - constants["m_e"]
    return infinite * ion_mass / (ion_mass + constants["m_e"])


@observable("atom.series_member_binding_energy")
def binding_energy(inputs, ctx):
    net_charge = inputs["nuclear_charge"] - inputs["core_electrons"]
    if net_charge <= 0:
        raise Abstain("no Coulomb tail outside the core: the series formula needs a positive ion")
    scale = rydberg_ev(ctx.constants, inputs["atomic_mass_u"]) * net_charge ** 2
    t_near, t_far = inputs["known_binding_ev_near"] / scale, inputs["known_binding_ev_far"] / scale
    defect_near = inputs["known_n_near"] - 1 / math.sqrt(t_near)
    defect_far = inputs["known_n_far"] - 1 / math.sqrt(t_far)
    slope = (defect_near - defect_far) / (t_near - t_far)
    constant = defect_near - slope * t_near
    n = inputs["n"]
    t = 1 / (n - constant) ** 2
    for _ in range(200):                                  # fixed point; the slope term is a small correction
        updated = 1 / (n - constant - slope * t) ** 2
        if abs(updated - t) < 1e-16:
            t = updated
            break
        t = updated
    effective_n = n - constant - slope * t
    sigma_defect = abs(slope) * abs((t - t_near) * (t - t_far))
    return ({"binding_energy_ev": scale * t},
            {"sigma": {"binding_energy_ev": scale * 2 * t / effective_n * sigma_defect}})
