"""Particle-physics statements of the Cheat Sheet, implemented as written.

Source (pinned): Continuum Mechanics/Cheat Sheet - Condensed.tex
  https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex

None of the three statements below is made in the main Preprint or proved in the
Lean library; the Preprint's Section 16 calls the related material a roadmap.
They are the Cheat Sheet's, and are marked 'postulated' in the manifest.

  strong coupling   alpha_s = m_e c^2 / E                            [L1863-L1867]
                    "the ratio of the baseline rest mass to the applied
                    interaction energy", identified with g^2/4pi      [L1855]
  electron anomaly  a_e = alpha / (2 pi)                             [L727, L1803]
  electroweak scale G_F = 1/(sqrt(2) v^2), lambda_EW = 1/8,
                    mu_EW = v/(2 sqrt(2))                            [L3817-L3821]

The manuscripts give no cross section for electron-positron annihilation, no
total hadronic cross section, no W mass and no decay rate; those observables are
not implemented and the theory abstains.
"""
import math

import numpy as np
from pe_theory import Abstain, observable


@observable("qcd.alpha_s_running")
def alpha_s_running(inputs, ctx):
    """alpha_s(E) = m_e c^2 / E.   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1863-L1867"""
    electron_rest_energy_gev = ctx.constants["m_e"] * ctx.constants["c"] ** 2 / ctx.constants["eV"] / 1e9
    return {"alpha_s": electron_rest_energy_gev / np.asarray(inputs["scale_gev"], dtype=float)}


@observable("lepton.anomalous_magnetic_moment")
def anomaly(inputs, ctx):
    """a_e = alpha / (2 pi).   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L727"""
    if inputs["lepton"] != "e":
        raise Abstain("the Cheat Sheet states the anomaly of the electron only")
    return {"anomaly": ctx.constants["alpha"] / (2 * math.pi)}


@observable("particle.mass")
def mass(inputs, ctx):
    """The scalar of the quartic potential with lambda_EW = 1/8 and mu_EW = v/(2 sqrt 2).

    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3817-L3821
    The Cheat Sheet prints lambda_EW and mu_EW and stops there.  The mass of the
    scalar excitation of a potential -mu^2 phi^2 + lambda phi^4 is sqrt(2) mu =
    sqrt(2 lambda) v, which with the printed values is v/2.  That last step is the
    textbook relation, supplied here; the manuscript does not print m_H.
    """
    if inputs["particle"] != "H":
        raise Abstain("the manuscripts state no mass for this particle")
    vev = 1 / math.sqrt(math.sqrt(2) * ctx.constants["G_F"])
    mu_ew = vev / (2 * math.sqrt(2))
    return {"mass_gev": math.sqrt(2) * mu_ew}
