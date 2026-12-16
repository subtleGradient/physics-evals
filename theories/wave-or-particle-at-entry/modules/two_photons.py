"""The wave-or-particle picture asked about two photons at one beam splitter.

The row's postulate is about one photon: it is a wave on both paths when the paths are set to be recombined.
Here they are, so every photon is a wave.  The picture has no rule for two photons; the one added here, and
ours, is the plainest: the waves of two photons that reach a beam splitter together add as waves do, with
whatever relative phase they happen to have, and each photon then gives one click, at either detector with
probability proportional to the intensity there.
"""
from pe_theory import Abstain, observable


@observable("photon.pulse_train_interference")
def pulse_train_interference(inputs, ctx):
    """Two photons, relative phase p, equal amplitudes: the intensities at the two outputs are in the ratio
    (1 + cos p) : (1 - cos p).  Each photon clicks once; the chance that the two click at different detectors
    is 2 [(1 + cos p)/2] [(1 - cos p)/2] = (1 - cos^2 p)/2, and averaged over p it is 1/4.  Independent
    particles would give 1/2: the waves halve the coincidences of neighbouring pulses and no more.

    Counting as for particles otherwise (one click per photon; G(m) are the pair rates given; u is the balance
    of the arms, fixed by the reference one-period fraction):

        zero delay / far  = (1 - 2u) G(0) + 2u G(1) / 2
        one period / far  = (1 - 2u) G(1) + u [G(0) + G(2)]

    The reference zero-delay fraction is not used: the picture has nothing to set with it."""
    g0, g1, g2 = inputs["hbt_zero_delay_fraction"], inputs["hbt_one_period_fraction"], inputs["hbt_two_period_fraction"]
    r0, r1, r2 = (inputs["reference_hbt_zero_delay_fraction"], inputs["reference_hbt_one_period_fraction"],
                  inputs["reference_hbt_two_period_fraction"])
    denominator = 2.0 * r1 - r0 - r2
    if denominator <= 0.0:
        raise Abstain("the reference does not fix the balance of the arms")
    u = min(0.25, max(0.0, (r1 - inputs["reference_one_period_fraction"]) / denominator))
    return {"zero_delay_fraction": (1.0 - 2.0 * u) * g0 + u * g1,
            "one_period_fraction": (1.0 - 2.0 * u) * g1 + u * (g0 + g2)}
