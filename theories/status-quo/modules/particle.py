"""The Standard Model for the particle-physics evals, at the leading practical order.

What is computed, and what is not:

  alpha_s(Q)     two-loop running from one fitted number, alpha_s(M_Z), with the
                 charm and bottom thresholds; five flavours above the bottom mass
                 at every scale, because that is how the extractions are quoted.
  R(s)           quark-parton model with three colours, photon and Z exchange at
                 tree level in the G_F scheme, massless QCD correction through
                 order alpha_s^2.  Quark masses enter only as thresholds.
  alpha(s)       one-loop leptonic running plus the hadronic shift at the Z, which
                 is an input obtained by others from low-energy hadron data.

  sigma_tot      not calculable from QCD: the PDG/COMPETE parametrization, six
                 fitted numbers for pp and pbar-p, declared as a fit.

Stated uncertainties are truncation estimates: the size of the last term kept or
of the first effect left out, named where they are computed.
"""
import math

import numpy as np
from scipy.special import zeta

from pe_theory import Abstain, observable

COLOURS = 3
C_A, C_F, T_F = 3, 4 / 3, 1 / 2                      # SU(3) invariants
# (electric charge, third component of weak isospin) in order of mass: d u s c b
QUARKS = [(-1 / 3, -1 / 2), (2 / 3, 1 / 2), (-1 / 3, -1 / 2), (2 / 3, 1 / 2), (-1 / 3, -1 / 2)]
ELECTRON = (-1, -1 / 2)


# ---------------------------------------------------------------- couplings

def lepton_masses_gev(ctx):
    to_gev = ctx.constants["c"] ** 2 / ctx.constants["eV"] / 1e9
    return [ctx.constants["m_e"] * to_gev, ctx.constants["m_mu"] * to_gev, ctx.parameters["m_tau_gev"]]


def alpha_running(s, ctx):
    """QED coupling at timelike s (GeV^2), valid well above the light hadrons.

    Leptons at one loop.  Quarks: the measured five-flavour shift at the Z mass,
    moved to s with the perturbative slope of five massless flavours.
    """
    alpha, m_z = ctx.constants["alpha"], ctx.constants["m_Z"]
    leptons = sum(alpha / (3 * math.pi) * (np.log(s / mass ** 2) - 5 / 3) for mass in lepton_masses_gev(ctx))
    charges_squared = COLOURS * sum(charge ** 2 for charge, _ in QUARKS)
    hadrons = ctx.parameters["delta_alpha_had5_mz"] + alpha / (3 * math.pi) * charges_squared * np.log(s / m_z ** 2)
    return alpha / (1 - leptons - hadrons)


def beta(a, flavours):
    """d alpha_s / d ln(mu^2) at two loops."""
    b0 = (11 * C_A - 4 * T_F * flavours) / (12 * math.pi)
    b1 = (17 * C_A ** 2 - (10 * C_A + 6 * C_F) * T_F * flavours) / (24 * math.pi ** 2)
    return -b0 * a ** 2 - b1 * a ** 3


def evolve(a, mu_from, mu_to, flavours, steps=200):
    """Runge-Kutta integration of the two-loop equation in ln(mu^2)."""
    h = (math.log(mu_to ** 2) - math.log(mu_from ** 2)) / steps
    for _ in range(steps):
        k1 = beta(a, flavours)
        k2 = beta(a + h * k1 / 2, flavours)
        k3 = beta(a + h * k2 / 2, flavours)
        k4 = beta(a + h * k3, flavours)
        a = a + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return a


def alpha_s(mu, ctx):
    """Strong coupling at scale mu (GeV): 5 flavours above m_b, 4 above m_c, 3 below."""
    m_b, m_c = ctx.parameters["m_b_msbar_gev"], ctx.parameters["m_c_msbar_gev"]
    a, at = ctx.parameters["alpha_s_mz"], ctx.constants["m_Z"]
    for threshold, flavours in ((m_b, 5), (m_c, 4), (0.0, 3)):
        if mu >= threshold:
            return evolve(a, at, mu, flavours)
        a, at = evolve(a, at, threshold, flavours), threshold


@observable("qcd.alpha_s_running")
def alpha_s_running(inputs, ctx):
    scales = np.atleast_1d(np.asarray(inputs["scale_gev"], dtype=float))
    values = np.array([alpha_s(mu, ctx) for mu in scales])
    # Truncation: the three-loop term of the beta function is of relative size alpha_s/pi
    # compared with the two-loop term, accumulated over the distance run from the Z.
    sigma = values * (values / math.pi) ** 2 * np.abs(np.log(scales / ctx.constants["m_Z"]))
    return {"alpha_s": values}, {"sigma": {"alpha_s": sigma}}


# ---------------------------------------------------------------- e+ e- -> hadrons

def weak_mixing(ctx):
    """sin^2(theta_W) from alpha(M_Z), G_F and M_Z at tree level."""
    m_z = ctx.constants["m_Z"]
    product = math.pi * float(alpha_running(m_z ** 2, ctx)) / (math.sqrt(2) * ctx.constants["G_F"] * m_z ** 2)
    return (1 - math.sqrt(1 - 4 * product)) / 2


def r_parton(sqrt_s, ctx):
    """R at one energy: (value, active flavours, QCD factor pieces)."""
    s = sqrt_s ** 2
    flavours = 3 + (sqrt_s > ctx.parameters["open_charm_threshold_gev"]) + (sqrt_s > ctx.parameters["open_bottom_threshold_gev"])
    m_z, width = ctx.constants["m_Z"], ctx.constants["Gamma_Z"]
    sin2 = weak_mixing(ctx)
    # Z propagator relative to the photon's, G_F scheme; R is normalized to alpha(s).
    chi = ctx.constants["G_F"] * m_z ** 2 / (2 * math.sqrt(2) * math.pi * float(alpha_running(s, ctx))) * s / complex(s - m_z ** 2, m_z * width)
    charge_e, isospin_e = ELECTRON
    vector_e, axial_e = isospin_e - 2 * charge_e * sin2, isospin_e
    total = 0.0
    for charge, isospin in QUARKS[:flavours]:
        vector, axial = isospin - 2 * charge * sin2, isospin
        total += (charge_e * charge) ** 2 + 2 * charge_e * charge * vector_e * vector * chi.real \
            + (vector_e ** 2 + axial_e ** 2) * (vector ** 2 + axial ** 2) * abs(chi) ** 2
    a = alpha_s(sqrt_s, ctx) / math.pi
    second = 365 / 24 - 11 * zeta(3) + flavours * (-11 / 12 + 2 / 3 * zeta(3))
    return COLOURS * total, flavours, a, second * a ** 2


@observable("collider.r_ratio")
def r_ratio(inputs, ctx):
    energies = np.atleast_1d(np.asarray(inputs["sqrt_s_gev"], dtype=float))
    values, sigmas = [], []
    for sqrt_s in energies:
        born, flavours, first, second = r_parton(sqrt_s, ctx)
        values.append(born * (1 + first + second))
        # Left out: higher orders in alpha_s (taken as the size of the last term kept) and the
        # masses of the heaviest open quarks, whose leading tree-level effect on a vector
        # current is (3/8)(threshold^2/s)^2 of that quark's share.
        mass_effect = 0.0
        for key, (charge, _) in (("open_charm_threshold_gev", QUARKS[3]), ("open_bottom_threshold_gev", QUARKS[4])):
            threshold = ctx.parameters[key]
            if sqrt_s > threshold:
                mass_effect += COLOURS * charge ** 2 * 3 / 8 * (threshold / sqrt_s) ** 4
        sigmas.append(math.hypot(born * abs(second), mass_effect))
    return {"r_hadrons": values}, {"sigma": {"r_hadrons": sigmas}}


# ---------------------------------------------------------------- total hadronic cross sections

def total_cross_section_mb(sqrt_s, antiproton, ctx):
    """sigma = H ln^2(s/s_M) + P + R1 (s/s_M)^-eta1 -+ R2 (s/s_M)^-eta2   (- for pp, + for pbar p)

    with H = pi (hbar c)^2 / M^2 and s_M = (2 m_p + M)^2: the form of the PDG
    fits to total cross sections (COMPETE).  M, P, R1, eta1, R2, eta2 are fitted.
    """
    p = ctx.parameters
    gev = ctx.constants["eV"] * 1e9
    proton = ctx.constants["m_p"] * ctx.constants["c"] ** 2 / gev
    hbar_c_squared_mb = (ctx.constants["hbar"] * ctx.constants["c"] / gev) ** 2 * 1e31      # GeV^2 mb
    scale = p["sigma_tot_m_gev"]
    x = np.asarray(sqrt_s, dtype=float) ** 2 / (2 * proton + scale) ** 2
    sign = 1 if antiproton else -1
    return math.pi * hbar_c_squared_mb / scale ** 2 * np.log(x) ** 2 + p["sigma_tot_p_mb"] \
        + p["sigma_tot_r1_mb"] * x ** -p["sigma_tot_eta1"] + sign * p["sigma_tot_r2_mb"] * x ** -p["sigma_tot_eta2"]


@observable("collider.total_cross_section")
def total_cross_section(inputs, ctx):
    if inputs["target"] != "p" or inputs["projectile"] not in ("p", "pbar"):
        raise Abstain("the parametrization is fitted for pp and pbar-p only")
    return {"sigma_tot_mb": total_cross_section_mb(inputs["sqrt_s_gev"], inputs["projectile"] == "pbar", ctx)}
