"""Particle sector of the fork: one statement kept, two dropped.

Cheat Sheet (C): https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex

Kept (F5):  a_e = alpha / (2 pi)                                      C#L727, C#L1803
            The fork reads it as the first term of a series in alpha/pi and states an uncertainty of
            (alpha/pi)^2, the natural size of the next term.  It is then an approximation that says how
            approximate it is; against a measurement of twelve digits the strict verdict still fails.
Dropped:    alpha_s = m_e c^2 / E as the strong coupling              C#L1855, C#L1863-L1867
            It falls as 1/E where the measured coupling falls as 1/ln E, and is low by three to six
            orders of magnitude over the measured range.  I found no repair inside the model: nothing in
            it carries a colour charge or a scale near 0.2 GeV.  The Preprint's own statement
            (alpha_s = 1/gamma for a moving boundary, Sec. 9.9) is not about the strong force and is
            untouched.
Dropped:    lambda_EW = 1/8, mu_EW = v/(2 sqrt 2), hence a scalar of mass v/2 = 123.1 GeV   C#L3817-L3821
            Low by 1.7 per cent, eighteen standard deviations.  The value 1/8 is asserted, not derived,
            and the fork has no mechanism that would correct it.

The fork answers nothing else in this pack: no cross sections, no W mass, no decay rates.
"""
import math

from pe_theory import Abstain, observable


@observable("lepton.anomalous_magnetic_moment")
def anomaly(inputs, ctx):
    """a_e = alpha / (2 pi) +- (alpha / pi)^2.   https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L727"""
    if inputs["lepton"] != "e":
        raise Abstain("the Cheat Sheet states the anomaly of the electron only")
    alpha = ctx.constants["alpha"]
    return {"anomaly": alpha / (2 * math.pi)}, {"sigma": {"anomaly": (alpha / math.pi) ** 2}}


@observable("qcd.alpha_s_running")
def alpha_s_running(inputs, ctx):
    raise Abstain("dropped in the fork: the manuscripts' alpha_s = m_e c^2 / E fails by orders of magnitude and the model has no strong sector to repair it with")


@observable("particle.mass")
def mass(inputs, ctx):
    if inputs.get("particle") == "H":
        raise Abstain("dropped in the fork: the scalar mass v/2 implied by the asserted lambda_EW = 1/8 is excluded by the measured mass")
    raise Abstain("out of scope: the manuscripts state no mass for this particle that the fork keeps")


@observable("proton.decay_signal_events")
def proton_decay_signal_events(inputs, ctx):
    raise Abstain("out of scope: the manuscripts draw the proton as a three-lobed closed vortex and state that charge is conserved when vortices "
                  "reconnect (Cheat Sheet L3470), but give no rule for which reconnections happen and no rates; whether the number of baryons "
                  "is conserved is not stated")
