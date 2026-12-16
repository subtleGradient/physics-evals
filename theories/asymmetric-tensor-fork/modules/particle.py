"""Particle sector of the fork: out of scope, with the reasons.

The original (theories/asymmetric-tensor/modules/particle.py) implements three Cheat Sheet statements
and every one fails: alpha_s = m_e c^2 / E (a 1/E law against a logarithmic running: chi^2/dof 6e4),
a_e = alpha/(2 pi) (Schwinger's first term alone, 6.5e12 sigma^2 against a measurement with ten digits),
and the Higgs mass v/2 = 123 GeV drawn from the printed mu_EW (18 sigma, implied).

No reading of the asymmetric tensor in the manuscripts repairs any of them: the running of alpha_s
needs a beta function, the anomaly needs the higher orders of a quantum field theory, and the Higgs
mass needs a quartic coupling the text sets by hand (lambda_EW = 1/8).  The fork therefore declares
the particle pack out of scope (theory.yaml: scope) and abstains here, rather than answer wrongly.
"""
from pe_theory import Abstain, observable

REASON = ("out of the fork's scope: the Cheat Sheet's particle statements (alpha_s = m_e c^2/E, a_e = alpha/2pi, "
          "mu_EW = v/(2 sqrt 2)) fail their evals and no reading of the tensor repairs them; see theories/asymmetric-tensor")


@observable("qcd.alpha_s_running")
def alpha_s_running(inputs, ctx):
    raise Abstain(REASON)


@observable("lepton.anomalous_magnetic_moment")
def anomaly(inputs, ctx):
    raise Abstain(REASON)


@observable("particle.mass")
def mass(inputs, ctx):
    raise Abstain(REASON)
