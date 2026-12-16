"""Answers to two evals built from the papers of unification and quantum-gravity programmes (context th-qg, 2026-12-15).

decay.proton_partial_rate: the Standard Model's gauge symmetries and particle content allow no renormalizable
term that changes baryon number, so baryon number is conserved to all orders of perturbation theory (an
accidental symmetry, not a postulate).  The non-perturbative electroweak violation changes baryon number by
three units at a time and cannot turn one proton into a lepton and a pion.  The rate of both modes is zero.

cosmo.dark_energy_density: in the standard cosmological model the density of dark energy is a fitted
parameter (theories/status-quo fits it to the distance data as Omega_Lambda), and quantum field theory does
not predict its value.  Nothing to answer.
"""
from pe_theory import Abstain, observable


@observable("decay.proton_partial_rate")
def proton_partial_rate(inputs, ctx):
    return {"decays_per_proton_per_1e34_yr": 0.0}


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    raise Abstain("the density of dark energy is a fitted parameter of the standard cosmological model; quantum field theory does not predict it")
