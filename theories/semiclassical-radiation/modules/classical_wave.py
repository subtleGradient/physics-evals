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


# Turn 5 (invalidation evals): multi-path interference.  The field behind the interferometer is the sum of the
# classical fields of the open paths, and the detector fires with a probability proportional to the intensity,
# |sum E_j|^2: single paths and pairs only, so every alternating sum over k >= 3 paths cancels.  Computed for
# fields of equal amplitude and spread phases; the answer is the rounding error of the sum.
def _higher_order_term(order, paths):
    from itertools import combinations
    phases = 2 * math.pi * np.arange(paths) / (paths + 0.37)
    fields = np.exp(1j * phases) / math.sqrt(paths)
    chosen = list(range(order))
    epsilon = 0.0
    for size in range(order + 1):
        for subset in combinations(chosen, size):
            intensity = abs(np.sum(fields[list(subset)])) ** 2 if subset else 0.0
            epsilon += (-1) ** (order - size) * intensity
    delta = sum(abs(2 * np.real(fields[j] * np.conj(fields[l]))) for j, l in combinations(chosen, 2))
    return epsilon / delta


@observable("interference.higher_order_term")
def higher_order_term(inputs, ctx):
    paths = int(inputs["number_of_paths"])
    orders = [int(k) for k in inputs["orders"]]
    if any(k < 3 or k > paths for k in orders):
        raise Abstain("the k-path term is defined for 3 <= k <= number of paths")
    return {"kappa": [_higher_order_term(k, paths) for k in orders]}
