"""Light as Maxwell's wave: coincidences between two detectors behind beam splitters.

Postulate W1 (README): light is a continuous wave; a detector responds to the intensity that falls on it, and
two detectors click together at a rate proportional to the average of the product of the two intensities.
A beam splitter divides every wave that reaches it.
"""
from pe_theory import observable


@observable("photon.pulse_train_interference")
def pulse_train_interference(inputs, ctx):
    """W1.  Pulses of intensity I_j, with G(m) = <I_j I_{j+m}> / <I>^2.  For numbers, <I^2> >= <I>^2 and
    <I_j I_{j+m}> <= <I^2>: G(0) is at least 1 and at least every other G(m).  The light described in the
    question (G(0) far below 1) is not a wave at all; the row takes the G(1) and G(2) given and the smallest
    G(0) a wave can have with them.

    At the second beam splitter the fields of pulse k (short arm) and pulse k-1 (long arm) add with a relative
    phase p that differs from pair to pair: the output intensities are (I_a + I_b)/2 +- sqrt(I_a I_b) cos p.
    Their product, averaged over p, is (I_a + I_b)^2/4 - I_a I_b/2 for pulses of the same shape (the most
    interference a wave can show).  With equal arms:

        zero delay / far  = [2 G(0) + 2 G(1)]/4 - G(1)/2 = G(0)/2          (at least one half)
        one period / far  = [2 G(1) + G(0) + G(2)]/4                       (at least about one)

    Unequal arms or pulses of different shape only raise the first.  The reference measurement cannot be used:
    no arm balance gives a wave the one-period fraction it reports."""
    g1, g2 = inputs["hbt_one_period_fraction"], inputs["hbt_two_period_fraction"]
    g0 = max(1.0, inputs["hbt_zero_delay_fraction"], g1, g2)
    return {"zero_delay_fraction": 0.5 * g0, "one_period_fraction": 0.25 * (2.0 * g1 + g0 + g2)}


@observable("photon.zero_delay_coincidences")
def zero_delay_coincidences(inputs, ctx):
    """W1.  Behind a balanced beam splitter each detector receives half the intensity I of a pulse, and the two
    click together at a rate proportional to <I^2>; clicks on two different pulses j and j+m go as <I_j I_{j+m}>.
    For any real numbers <I^2> >= <I>^2, and <I_j I_{j+m}> <= <I^2> (Cauchy-Schwarz, for a source that is the
    same from pulse to pulse on average).  So the zero-delay fraction is at least 1 and at least the fractions
    at one and two periods.  The row answers with that least value: pulses of steady intensity."""
    return {"zero_delay_fraction": max(1.0, inputs["one_period_fraction"], inputs["two_period_fraction"])}
