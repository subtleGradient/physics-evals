"""Quantum optics of photon counting behind beam splitters (evals built on upload folder 17, the Zenodo records).

Postulates used: the electromagnetic field is quantised; a detector's click rate is the normally ordered
average of the intensity operator at the detector, and a coincidence rate the normally ordered average of the
product of two intensities (Glauber); a lossless beam splitter mixes its two input modes unitarily.
No constants and no parameters: the light and the apparatus are inputs of each question.
"""
from pe_theory import Abstain, observable


def arm_balance(one_period, g0, g1, g2):
    """u = x / (1 + x)^2 for arm transmissions in the ratio x (1/4 for equal arms), from the measured
    one-period fraction (1 - 2u) G(1) + u [G(0) + G(2)] of the same interferometer."""
    denominator = 2.0 * g1 - g0 - g2
    if denominator <= 0.0:
        raise Abstain("the reference describes light for which the one-period peak does not depend on the arms' balance")
    u = (g1 - one_period) / denominator
    if u <= 0.0:
        raise Abstain("the reference one-period fraction is not below the single-beam-splitter one: no interferometer with a one-period delay gives that")
    return min(u, 0.25)


@observable("photon.pulse_train_interference")
def pulse_train_interference(inputs, ctx):
    """Pulses j = ..., k-1, k, k+1, ... with intensity operators I_j; G(m) = <: I_j I_{j+m} :> / <I>^2 is what
    the coincidence peaks behind a single beam splitter measure (the three 'hbt' fractions).

    Interferometer with a delay of one period: at time slot k the second beam splitter receives pulse k by the
    short arm (mode a, intensity a I_k) and pulse k-1 by the long arm (mode b, intensity b I_{k-1}).  A balanced
    beam splitter gives the output modes (a +- b)/sqrt 2, so the two output intensities are

        D+- = (I_a + I_b)/2 +- Re(a^dagger b),

    and, normally ordered, <: D+ D- :> = <: (I_a + I_b)^2 :>/4 - <: Re(a^dagger b)^2 :>.  Successive pulses have
    no fixed phase, so a^dagger b averages to zero and its square to M <I_a I_b>/2, where M is the overlap of
    the two wave packets (1 for photons alike in every respect, 0 for distinguishable ones).  Hence

        zero delay:      [ (a^2 + b^2) G(0) + 2ab G(1) (1 - M) ] <I>^2 / 4
        one period:      [ (a^2 + b^2) G(1) + ab (G(0) + G(2)) ] <I>^2 / 4      (the interference term averages out)
        far (m periods): (a + b)^2 G(m) <I>^2 / 4, to first order in the slow variation of G.

    With u = ab/(a + b)^2 the two fractions asked for are (1 - 2u) G(0) + 2u G(1)(1 - M) and
    (1 - 2u) G(1) + u [G(0) + G(2)].  For one photon per pulse G(0) = 0: the fractions are (1 - M)/2 and 3/4
    for equal arms.  The balance u and the overlap M are properties of the apparatus and the source; they are
    taken from the reference measurement of the same apparatus, which is what the question gives them for.
    """
    g0, g1, g2 = inputs["hbt_zero_delay_fraction"], inputs["hbt_one_period_fraction"], inputs["hbt_two_period_fraction"]
    r0, r1, r2 = (inputs["reference_hbt_zero_delay_fraction"], inputs["reference_hbt_one_period_fraction"],
                  inputs["reference_hbt_two_period_fraction"])
    u = arm_balance(inputs["reference_one_period_fraction"], r0, r1, r2)
    distinguishable = (inputs["reference_zero_delay_fraction"] - (1.0 - 2.0 * u) * r0) / (2.0 * u * r1)     # 1 - M
    distinguishable = min(1.0, max(0.0, distinguishable))
    return {"zero_delay_fraction": (1.0 - 2.0 * u) * g0 + 2.0 * u * g1 * distinguishable,
            "one_period_fraction": (1.0 - 2.0 * u) * g1 + u * (g0 + g2)}


@observable("photon.zero_delay_coincidences")
def zero_delay_coincidences(inputs, ctx):
    """G(0) = <: I^2 :> / <I>^2 for the light of one pulse.  Normal ordering removes the term that forces a
    classical intensity to have G(0) >= 1: for a field state with at most one photon per pulse G(0) = 0, and
    any value from 0 up is possible.  An ideal two-level emitter excited by a pulse much shorter than its
    lifetime gives 0.  What a real emitter shows above 0 depends on the pulse length, the lifetime, scattered
    excitation light and the detectors, none of which the question gives: it is measured, and then it is an
    input (photon.pulse_train_interference takes it as one).  The theory declines to name a number."""
    raise Abstain("quantum optics allows any zero-delay fraction from 0 up (0 for an ideal emitter); the residual of a real "
                  "source is a measured property of the source and an input of the other questions, not a prediction")
