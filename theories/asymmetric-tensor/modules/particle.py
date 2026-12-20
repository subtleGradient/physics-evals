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

Updates from the author (2026-12-16, after this extraction was made):
  strong coupling   withdrawn.  "Neither the Preprint, the Lean formalization, nor Trefoil
                    Nucleons V3.4 ever identifies alpha_s with the measured MS-bar QCD running
                    coupling"; the Cheat Sheet's identification is a notation collision, and
                    "that observable should be treated as out of scope" (#128,
                    https://github.com/lilalittle/asymmetric-tensor/issues/128#issuecomment-7762945709).
  electron anomaly  kept as a leading-order approximation: the author splits "alpha ~ 2 pi a_e
                    (1-loop Schwinger, -0.15% vs. CODATA)" out of his identity chain as an
                    approximation (#131 item 7, https://github.com/lilalittle/asymmetric-tensor/issues/131#issuecomment-7763223490).
  Higgs mass        now printed by the author: lambda = 1/8 with v = 246.22 GeV "gives tree-level
                    m_H = v/2 = 123.11 GeV", "an un-renormalized tree-level geometric ansatz ...
                    rather than a precision pole-mass prediction" (#132 item 6,
                    https://github.com/lilalittle/asymmetric-tensor/issues/132#issuecomment-7763280464).
  The author also asks that the Cheat Sheet be read as legacy wherever it conflicts with the
  Preprint, the Lean library and Trefoil Nucleons (#133); none of the two statements kept here
  conflicts with those.

The manuscripts give no cross section for electron-positron annihilation, no
total hadronic cross section, no W mass and no decay rate; those observables are
not implemented and the theory abstains.
"""
import math

from pe_theory import Abstain, observable


@observable("qcd.alpha_s_running")
def alpha_s_running(inputs, ctx):
    """Withdrawn by the author on 2026-12-16 (#128): alpha_s is the metric's scalar admittance, not the QCD
    coupling, and the QCD running coupling is out of scope.  Printed at the pinned commit as alpha_s = m_e c^2 / E,
    https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1863-L1867
    (it missed alpha_QCD(M_Z) by a factor of about 2.1e4)."""
    raise Abstain("out of scope: the author withdrew the identification of the scalar admittance alpha_s = m_e c^2/E with the QCD "
                  "coupling and declared the perturbative running of alpha_QCD out of scope (issue #128, 2026-12-16)")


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
    sqrt(2 lambda) v, which with the printed values is v/2.  At the pinned commit that
    last step was the textbook relation, supplied here.  Since 2026-12-16 the author
    prints it himself, "tree-level m_H = v/2 = 123.11 GeV (-1.67% vs. PDG)", as an
    un-renormalized tree-level ansatz with no scheme or radiative corrections derived
    (#132 item 6).  He also calls the Cheat Sheet's derivation of v from G_F circular
    and withdraws it; v enters here as G_F = 1/(sqrt 2 v^2), the definition, not that
    derivation.
    """
    if inputs["particle"] != "H":
        raise Abstain("the manuscripts state no mass for this particle")
    vev = 1 / math.sqrt(math.sqrt(2) * ctx.constants["G_F"])
    mu_ew = vev / (2 * math.sqrt(2))
    return {"mass_gev": math.sqrt(2) * mu_ew}
