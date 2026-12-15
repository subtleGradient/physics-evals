"""Asymmetric Metric-Tensor (Binyamin): particle physics, as the sources state it.

Three statements in the sources are explicit formulas for quantities the particle evals ask about.
Paths are relative to the repository at commit 1e07bee; BASE below is the permalink prefix
https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/

1. Strong coupling as a function of interaction energy:  alpha_s = m_e c^2 / E.
   Cheat Sheet, "The Cosmological Deborah Number", step 3.  "The compliance fraction
   (alpha_s = g^2/4 pi) acts as the viscous response" (identifies alpha_s with the strong coupling):
   BASE/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1853
   "Substituting the equation (De = alpha E / m_e c^2) ... alpha_s = m_e c^2 / E":
   BASE/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1860-L1863
   (restated in the summary boxes at #L324 and #L2061; beta(alpha_s) = -alpha_s at #L1885).
   E is "the applied interaction energy"; it is identified here with the capability's scale Q.

2. Charged pion mass:  m_pi c^2 = 2 E_crit = 2 m_e c^2 / alpha.
   Cheat Sheet, same section, step 5.  "E_crit >= m_e c^2 / alpha":
   BASE/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1895-L1896
   "2 E_crit >= 140.04 MeV == m_pi+-.  This identifies the rest mass of the charged pion":
   BASE/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1903-L1905
   No other particle mass is given by a closed formula of this kind, so every other particle is declined.

3. Electroweak scale and scalar mass parameter:  v = E_yield(G_F)/sqrt(2 pi) with
   E_yield(G_F) = E_p sqrt(sqrt(2) pi l_p^2 / G_F), G_F taken as an area, E_p l_p = hbar c;
   lambda_EW = (1/4) cos^4(45 deg) = 1/8;  mu_EW = v / (2 sqrt 2).
   BASE/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3818-L3821
   BASE/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1061-L1064
   The sources never write "m_H".  They state mu_EW ~ 87.05 GeV and compare it with
   "(exp 88.6 GeV)" (Cavitation Mechanics #L1064), which is the measured Higgs mass divided by
   sqrt 2; likewise lambda_EW = 0.125 against "(exp 0.129)" = m_H^2 / (2 v^2).  The comparison the
   sources themselves make is therefore m_H = sqrt(2) mu_EW = sqrt(2 lambda_EW) v = v / 2, and that
   is what is returned.
   The same lines also print v = (hbar^3 c^5 / (sqrt 2 G G_F))^(1/4).  That expression is not an
   energy in any unit system and does not follow from the chain before it (in which G cancels), so
   the chain is implemented, not the fourth root.

Not implemented because the sources state nothing usable:
  ee.hadron_ratio              quark charges are assigned (Cheat Sheet Table of curl angles) but no
                               cross-section for e+ e- -> hadrons is given.
  hadron.total_cross_section   no formula for any hadronic cross-section as a function of energy.
"""
import math

import numpy as np

from pe.sdk import Declined

CHARGED_PION = 211      # Particle Data Group Monte Carlo number (a label)


def register(T):

    @T.capability("qcd.alpha_s")
    def strong_coupling(ctx, Q):
        # alpha_s = m_e c^2 / E   (Cheat Sheet #L1863)
        return {"alpha_s": ctx.const["m_e"] * ctx.const["c"] ** 2 / np.asarray(Q, dtype=float)}

    @T.capability("particle.mass")
    def particle_mass(ctx, particle):
        if abs(int(round(particle))) != CHARGED_PION:
            raise Declined("the sources give a closed formula only for the charged pion")
        # m_pi c^2 = 2 E_crit = 2 m_e c^2 / alpha   (Cheat Sheet #L1896, #L1903)
        return {"mass": 2.0 * ctx.const["m_e"] / ctx.const["alpha"]}

    @T.capability("electroweak.higgs_mass")
    def higgs_mass(ctx, G_F):
        c, hbar, G = ctx.const["c"], ctx.const["hbar"], ctx.const["G"]
        planck_energy = math.sqrt(hbar * c ** 5 / G)
        planck_length_squared = hbar * G / c ** 3
        fermi_area = G_F / (hbar * c)                      # G_F "carrying inverse-energy-squared area units"
        e_yield = planck_energy * math.sqrt(math.sqrt(2.0) * math.pi * planck_length_squared / fermi_area)
        v = e_yield / math.sqrt(2.0 * math.pi)             # Cheat Sheet #L3820-L3821
        mu_ew = v / (2.0 * math.sqrt(2.0))                 # Cheat Sheet #L3818
        return {"m_H": math.sqrt(2.0) * mu_ew / c ** 2}    # 'exp 88.6 GeV' = m_H / sqrt 2 (Cavitation Mechanics #L1064)
