"""The muon's anomalous magnetic moment in the Standard Model.  Additive module; owner: pk-hadrons.

Called from modules/particle.py for lepton == "mu" (it registers no observable
of its own, because lepton.anomalous_magnetic_moment is registered there).

What is computed here, and what is quoted:

  QED      a/2 (Schwinger) is computed; the coefficients of (alpha/pi)^2 .. ^5 for the
           muon, which contain the electron and tau loops, are QUOTED from the PDG
           2026 review, Eq. (56.9) (declared parameters, status postulated).
  weak     one loop is computed from G_F, m_mu and the weak mixing angle (PDG 2026
           review, Eq. 56.13; the angle at tree level from alpha, G_F, M_Z, which
           moves the result by 0.4e-11); the two-loop term is QUOTED.
  hadrons  vacuum polarization and light-by-light scattering are QUOTED from the
           2025 White Paper as printed in the review, Table 56.3: the vacuum
           polarization there is a lattice-QCD average.  Nothing in this
           repository calculates them.  The stated uncertainty is theirs.
"""
import math


def weak_one_loop(ctx):
    """G_F m^2 / (8 sqrt(2) pi^2) [5/3 + (1 - 4 sin^2)^2 / 3]."""
    c = ctx.constants
    muon_gev = c["m_mu"] * c["c"] ** 2 / (c["eV"] * 1e9)
    born = math.pi * c["alpha"] / (math.sqrt(2) * c["G_F"] * c["m_Z"] ** 2)      # sin^2 cos^2 at tree level
    sin2 = (1 - math.sqrt(1 - 4 * born)) / 2
    return c["G_F"] * muon_gev ** 2 / (8 * math.sqrt(2) * math.pi ** 2) * (5 / 3 + (1 - 4 * sin2) ** 2 / 3)


def muon_anomaly(inputs, ctx):
    p, unit = ctx.parameters, 1e-11
    a = ctx.constants["alpha"] / math.pi
    qed = a / 2 + sum(p[f"muon_qed_c{order}"] * a ** order for order in (2, 3, 4, 5))
    weak = weak_one_loop(ctx) + p["muon_weak_two_loop_e11"] * unit
    hadronic = (p["muon_hvp_e11"] + p["muon_hlbl_e11"]) * unit
    sigma = math.hypot(p["muon_hvp_error_e11"], p["muon_hlbl_error_e11"]) * unit
    return {"anomaly": qed + weak + hadronic}, {"sigma": {"anomaly": sigma}}
