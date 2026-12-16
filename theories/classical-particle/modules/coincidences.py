"""Light as a stream of independent particles: coincidences between two detectors behind beam splitters.

Postulate P1 (README) applied to light: a particle has a definite path; at a beam splitter it goes one way or
the other, each with probability one half, whatever any other particle does.
"""
from pe_theory import Abstain, observable


@observable("photon.pulse_train_interference")
def pulse_train_interference(inputs, ctx):
    """P1.  Number the pulses; let G(m) be the rate of pairs of particles m pulses apart, relative to chance
    (the fractions counted behind a single beam splitter).  A particle of pulse j reaches the second beam
    splitter in slot j by the short arm (with relative weight a) or in slot j+1 by the long arm (weight b), and
    then either detector.  Pairs counted at the two detectors:

        same slot:        both from one pulse by the same arm (a^2 + b^2) G(0), or from neighbouring pulses 2ab G(1)
        slots one apart:  (a^2 + b^2) G(1) + ab [G(0) + G(2)]
        far apart:        (a + b)^2, times G there

    With u = ab/(a + b)^2: zero-delay fraction (1 - 2u) G(0) + 2u G(1), one-period fraction
    (1 - 2u) G(1) + u [G(0) + G(2)].  The second is pure counting and fixes u from the reference measurement;
    the first then has nothing free.  Particles do not interfere, so the reference zero-delay fraction is not
    used (and is not what this picture gives)."""
    g0, g1, g2 = inputs["hbt_zero_delay_fraction"], inputs["hbt_one_period_fraction"], inputs["hbt_two_period_fraction"]
    r0, r1, r2 = (inputs["reference_hbt_zero_delay_fraction"], inputs["reference_hbt_one_period_fraction"],
                  inputs["reference_hbt_two_period_fraction"])
    denominator = 2.0 * r1 - r0 - r2
    if denominator <= 0.0:
        raise Abstain("the reference does not fix the balance of the arms")
    u = min(0.25, max(0.0, (r1 - inputs["reference_one_period_fraction"]) / denominator))
    return {"zero_delay_fraction": (1.0 - 2.0 * u) * g0 + 2.0 * u * g1,
            "one_period_fraction": (1.0 - 2.0 * u) * g1 + u * (g0 + g2)}


@observable("photon.zero_delay_coincidences")
def zero_delay_coincidences(inputs, ctx):
    """P1 applied to light, and one particle per excitation of a single emitter: a particle goes to one detector
    or the other and cannot make both click.  Zero, whatever the neighbouring pulses do.  (Two particles from
    one excitation, stray light and detector noise would raise it; the picture has no number for them.)"""
    return {"zero_delay_fraction": 0.0}
