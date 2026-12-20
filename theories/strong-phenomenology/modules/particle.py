# Copied in turn 5 from theories/status-quo/modules/particle.py with only the answers this row gives (collider.total_cross_section); the docstring is the original module's.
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
  M_W            from alpha, G_F and M_Z with the two largest radiative
                 corrections: the running of alpha to M_Z and the top-quark loop
                 (PDG 2024, Eqs. 10.22-10.23).  The remaining bosonic loops are
                 left out and stated as the uncertainty.
  M_H            not predicted: a free parameter of the Standard Model.
  a_e            QED through five loops (two and three loops from their closed
                 forms, four and five from published numerical coefficients),
                 plus the muon loop.  Hadronic and weak loops are left out.
  l -> l' nu nu  Fermi theory with phase space, QED corrections to two loops
                 and the W propagator (PDG 2024, Eqs. 10.9-10.10 and 10.44).
  hadron masses  not calculated.  Within a flavour multiplet, first-order
                 breaking of SU(3) by the strange-quark mass (Gell-Mann-Okubo)
                 relates one member to the others.

Stated uncertainties are truncation estimates: the size of the last term kept or
of the first effect left out, named where they are computed.
"""
import math

import numpy as np

from pe_theory import Abstain, observable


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
