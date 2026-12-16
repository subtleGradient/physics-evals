"""Light as a classical electromagnetic wave; matter (the detector) quantized.

  S1  Light is a classical wave; at a beam splitter its amplitude divides.
  S2  A detector fires in a short interval with a probability proportional to the intensity that falls on
      it (the semiclassical theory of photodetection), independently of any other detector.

From S1 and S2, for a pulse of intensity I divided between two detectors: the probability that both fire is
proportional to <I^2>/4 and each singles probability to <I>/2, so
    alpha = <I^2> / <I>^2 >= 1          (Cauchy-Schwarz; equality for pulses of equal intensity).
This is Eq. (1) of Jacques et al. 2007 (p.2) and goes back to Grangier, Roger and Aspect (1986, from memory).
The row answers with equality, the most a classical wave can do.
"""
import math

import numpy as np
from pe_theory import Abstain, borrow, observable

# A classical field with detectors that respond to the local field is a local realistic model (the field is
# the hidden variable).  Its best possible answers to the Bell evals are those of local-hidden-variables,
# borrowed and declared.  (Classical waves with a common random polarization in fact give less: a contrast
# of 1/2 in the correlation; a textbook result, recalled from memory, not derived here.)
borrow("local-hidden-variables", "modules/local_realism.py", exclude=["photon.delayed_choice_interferometer"])


@observable("photon.delayed_choice_interferometer")
def delayed_choice_interferometer(inputs, ctx):
    pulses = np.ones(1000)                                   # equal pulses: the most favourable case
    alpha = float(np.mean(pulses ** 2) / np.mean(pulses) ** 2)
    phases = np.linspace(0.0, 2.0 * math.pi, 361)
    closed = np.abs(0.5 * (1.0 + np.exp(1j * phases))) ** 2  # two half-amplitudes recombined (S1)
    apart = np.full_like(phases, 0.5)                        # each detector sees one path's intensity
    visibility = lambda curve: float((curve.max() - curve.min()) / (curve.max() + curve.min()))  # noqa: E731
    return {"anticorrelation_alpha": alpha, "visibility_closed": visibility(closed), "visibility_open": visibility(apart)}
