"""Lisi's "E8 theory" (arXiv:0711.0770) on the evals of this repository.

The proposal: every field of the Standard Model and of gravity is a part of one connection on a
principal bundle whose structure group is a non-compact real form of E8, over a four-dimensional base
manifold.  Page numbers below are of the PDF.

What the paper states that a number can be made of (summary, p. 29):

    "The theory has no free parameters.  The coupling constants are unified at high energy, and the
     cosmological constant and masses arise from the vacuum expectation values of the various Higgs
     fields,   g1 = sqrt(3/5),  g2 = 1,  g3 = 1,  Lambda = (3/4) phi^2,  M ~ phi0, phi1, Phi ..."

1.  Coupling unification.  The three gauge couplings are equal at a high scale with the hypercharge
    normalized as in SU(5) (sin^2 theta_W = 3/8 there, "typical of almost all grand unified theories",
    p. 12).  The paper does no running.  Its new particles "presumably have large masses" (p. 23), so
    between the Z mass and the unification scale the content is the Standard Model's, and the strong
    coupling that unification then requires at the Z mass is the one minimal SU(5) requires.  That
    calculation is su5-gut's, not this theory's, so the cell is declined (until turn 5 it was borrowed).

2.  The cosmological constant.  The gravitational part of the action is Einstein's with
    Lambda = (3/4) phi^2, phi the magnitude of the Higgs field that multiplies the frame and gives the
    fermions their masses (pp. 26-27); the vacuum is de Sitter space with that Lambda.  Reading phi as
    the electroweak vacuum expectation value v = (sqrt 2 G_F)^(-1/2) = 246 GeV,

        Lambda = (3/4) (v / hbar c)^2 ,
        rho_vacuum = Lambda c^2 / (8 pi G)        (mass density),
        rho_vacuum / rho_Planck = (3 / (32 pi)) (v / E_Planck)^2 ,    E_Planck = sqrt(hbar c^5 / G).

    The paper does not print this number, and on p. 30 calls it an "enticing possibility" that the
    gravitational and cosmological constants "run from large values at an ultraviolet fixed point to
    the tiny values we encounter at low energies", without a calculation.  The module answers the
    classical value; it is our inference from the printed formula (stated: false).

Everything else is declined, with the reason (see DECLINED).
"""
import math

from pe_theory import Abstain, borrow, observable



@observable("unification.alpha_s")
def alpha_s(inputs, ctx):
    raise Abstain("out of scope: the paper states that the couplings unify with SU(5) normalization (p. 29) but does no running, and the strong coupling at the Z mass would be minimal SU(5)'s answer (row su5-gut), not this theory's")


@observable("cosmo.dark_energy_density")
def dark_energy_density(inputs, ctx):
    c = ctx.constants
    vev_gev = 1.0 / math.sqrt(math.sqrt(2.0) * c["G_F"])
    planck_energy_gev = math.sqrt(c["hbar"] * c["c"] ** 5 / c["G"]) / c["eV"] / 1e9
    return {"vacuum_density_planck_units": 3.0 / (32.0 * math.pi) * (vev_gev / planck_energy_gev) ** 2}


MASSES = ("out of scope: masses 'arise from the vacuum expectation values of the various Higgs fields' (arXiv:0711.0770, p. 29), "
          "which the paper does not compute")
BY_HAND = ("out of scope: 'the symmetry breaking and action for the theory are chosen by hand to match the standard model' (arXiv:0711.0770, "
           "p. 30), so the answer would be the Standard Model's by construction; and Distler and Garibaldi (arXiv:0905.2658, Theorem 1.3, "
           "p. 2) prove that no subgroup of any real form of E8 holds gravity and a chiral gauge theory together")
GRAVITY = ("out of scope: the classical vacuum of the theory is de Sitter space with Lambda = (3/4) phi^2 (arXiv:0711.0770, p. 27), of "
           "electroweak curvature if phi is the Higgs value; general relativity's weak-field answers cannot be borrowed until the running "
           "the author hopes for (p. 30) is computed")
QUANTUM = "out of scope: 'Quantum E8 theory ... the details await future work' (arXiv:0711.0770, p. 30)"

DECLINED = {
    "particle.mass": MASSES, "constants.alpha": MASSES, "constants.proton_electron_mass_ratio": MASSES,
    "neutrino.oscillation_parameters": MASSES,
    "decay.michel_parameters": BY_HAND, "decay.leptonic_rate": BY_HAND, "decay.lepton_flavour_ratio": BY_HAND,
    "collider.z_asymmetry_parameter": BY_HAND, "collider.muon_pair_asymmetry": BY_HAND, "qcd.alpha_s_running": BY_HAND,
    "qcd.colour_factors": BY_HAND,
    "orbit.perihelion_advance": GRAVITY, "light.deflection": GRAVITY, "light.shapiro_delay": GRAVITY,
    "clock.gravitational_redshift": GRAVITY, "gyro.precession": GRAVITY, "bh.shadow_diameter": GRAVITY,
    "cosmo.distance_modulus": GRAVITY, "cosmo.hubble_rate": GRAVITY,
    "bell.correlations": QUANTUM, "bell.ch_ratio": QUANTUM, "bell.correlation_scan": QUANTUM, "ghz.fourth_correlation": QUANTUM,
    "photon.delayed_choice_interferometer": QUANTUM,
}

for name, why in DECLINED.items():
    def decline(inputs, ctx, reason=why):
        raise Abstain(reason)
    observable(name)(decline)
