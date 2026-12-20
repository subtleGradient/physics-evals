"""Jets in electron-positron annihilation in the status quo (quantum chromodynamics).  Additive module.

Two observables.

qcd.colour_factors
    Postulate: the strong interaction is the gauge theory of SU(3), quarks in the defining
    representation.  The three factors are then group theory, and are computed here from explicit
    generators rather than typed: with T^a = (generalised Gell-Mann matrix)/2,
        tr(T^a T^b) = T_F delta^ab,   sum_a T^a T^a = C_F 1,   sum_cd f^acd f^bcd = C_A delta^ab,
    where [T^a, T^b] = i f^abc T^c.  No uncertainty: the numbers are exact rationals (3, 4/3, 1/2).

collider.three_jet_fraction
    Lowest order only.  A three-jet event is a quark pair and one gluon; at a fixed jet resolution the
    rate is alpha_s(mu) times a function of the resolution alone, so the ratio of the fractions at two
    energies is the ratio of the couplings:
        R3(E) = R3(E_ref) alpha_s(E) / alpha_s(E_ref),
    with the running coupling of modules/particle.py (two loops, alpha_s(M_Z) fitted on
    particle/alpha-s-running).  The function of the resolution cancels and is not needed.

    What this leaves uncomputed, and what is stated as sigma (both are parts of QCD that this module
    does not calculate; neither was adjusted to the jet data):
      1. The next order.  Estimated in the standard way, by changing the scale at which the coupling
         is taken from E to E/2 and to 2E at both energies and taking the larger change of the ratio.
      2. Hadronisation.  The measured jets are jets of hadrons.  The correction is a power of
         (hadronic scale)/E; the module takes its change between the two energies to be of relative
         size LAMBDA_HADRON (1/E - 1/E_ref) with LAMBDA_HADRON = 1 GeV, an order of magnitude, not a
         calculation.  A hadronisation model (string or cluster fragmentation) is not implemented.
    Quark masses (the bottom quark radiates less) and the different flavour mix on the Z are ignored.
"""
import itertools
import sys

import numpy as np

from pe_theory import Abstain, observable

COLOURS = 3
LAMBDA_HADRON_GEV = 1.0


def generators(n):
    """The n^2 - 1 generators of SU(n) in the defining representation, normalised as Gell-Mann's lambda/2."""
    found = []
    for j, k in itertools.combinations(range(n), 2):
        symmetric = np.zeros((n, n), dtype=complex)
        symmetric[j, k] = symmetric[k, j] = 0.5
        antisymmetric = np.zeros((n, n), dtype=complex)
        antisymmetric[j, k], antisymmetric[k, j] = -0.5j, 0.5j
        found += [symmetric, antisymmetric]
    for m in range(1, n):
        diagonal = np.zeros((n, n), dtype=complex)
        diagonal[:m, :m] = np.eye(m)
        diagonal[m, m] = -m
        found.append(diagonal / np.sqrt(2.0 * m * (m + 1)))
    return found


def casimirs(n):
    """(C_A, C_F, T_F) of SU(n) from its generators."""
    t = generators(n)
    t_f = float(np.trace(t[0] @ t[0]).real)
    c_f = float(sum(g @ g for g in t)[0, 0].real)
    # f^abc = -2i tr([T^a, T^b] T^c) for tr(T^a T^b) = delta^ab / 2
    size = len(t)
    f = np.zeros((size, size, size))
    for a in range(size):
        for b in range(size):
            commutator = t[a] @ t[b] - t[b] @ t[a]
            for c in range(size):
                f[a, b, c] = (-1j * np.trace(commutator @ t[c])).real / t_f
    c_a = float(np.einsum("acd,bcd->ab", f, f)[0, 0])
    return c_a, c_f, t_f


@observable("qcd.colour_factors")
def colour_factors(inputs, ctx):
    c_a, c_f, t_f = casimirs(COLOURS)
    count = len(np.atleast_1d(inputs["sqrt_s_gev"]))
    scale = float(inputs.get("tf_normalisation", t_f)) / t_f
    available = {"ca_over_cf": c_a / c_f, "tf_over_cf": t_f / c_f, "ca": c_a * scale, "cf": c_f * scale}
    return {name: [available[name]] * count for name in ctx.outputs if name in available}


# modules/particle.py as the SDK registers it: in this theory (loaded before this module, alphabetical
# order) or in a row that borrows both modules from the status quo
PARTICLE_MODULE_NAMES = ("theory_module_particle", "borrowed_status_quo_particle")


def particle_module():
    for name in PARTICLE_MODULE_NAMES:
        if name in sys.modules:
            return sys.modules[name]
    return None


def coupling_ratio(energy, reference, factor, ctx):
    particle = particle_module()
    return particle.alpha_s(factor * energy, ctx) / particle.alpha_s(factor * reference, ctx)


@observable("collider.three_jet_fraction")
def three_jet_fraction(inputs, ctx):
    if particle_module() is None:
        raise Abstain("the running coupling of modules/particle.py is not loaded (borrow particle.py before this module)")
    energies = np.atleast_1d(np.asarray(inputs["sqrt_s_gev"], dtype=float))
    reference = float(inputs["reference_sqrt_s_gev"])
    base = float(inputs["reference_three_jet_percent"])
    central = np.array([coupling_ratio(energy, reference, 1.0, ctx) for energy in energies])
    low = np.array([coupling_ratio(energy, reference, 0.5, ctx) for energy in energies])
    high = np.array([coupling_ratio(energy, reference, 2.0, ctx) for energy in energies])
    truncation = np.maximum(np.abs(low - central), np.abs(high - central))
    hadronisation = central * LAMBDA_HADRON_GEV * np.abs(1.0 / energies - 1.0 / reference)
    sigma = base * np.sqrt(truncation ** 2 + hadronisation ** 2)
    return {"three_jet_percent": base * central}, {"sigma": {"three_jet_percent": sigma}}
