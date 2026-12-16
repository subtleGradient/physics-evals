"""Coincidences of pulsed light behind beam splitters for a classical wave and detectors that fire in
proportion to the intensity.  Added by pk-hom for evals/quantum (photon.pulsed_coincidence_ratio); additive
to the row.  The postulates are those of modules/classical_wave.py:

  S1  Light is a classical wave; at a beam splitter its amplitude divides.
  S2  A detector fires with a probability proportional to the intensity that falls on it, independently of
      any other detector.

One further statement is needed and is not in S1 or S2: what the wave of a single emitter is.

  S3  (our reading of the semiclassical theory of emission) Each excitation of the emitter radiates one
      classical pulse of the same energy; the phase of a pulse is set by the excitation and is unrelated to
      the phase of the pulse before.

Then, with E_n the amplitude of pulse n, the probability that detector A fires in slot m and detector B in
slot m' is proportional to the average of I_A(m) I_B(m').

  Behind one beam splitter:  I_A(m) = I_B(m) = |E_m|^2 / 2, and for any train whose pulses are statistically
  alike  <I_m^2> >= <I_m I_m'>  (Cauchy-Schwarz).  The ratio of the zero-delay peak to the others is at
  least 1 whatever the fluctuations; it is 1 for equal pulses.  This is a theorem of S1 and S2 and does not
  need S3.  The row answers 1, the least it can.

  In an interferometer with one period of delay:  the fields at the second splitter in slot m are E_m / 2
  and E_(m-1) / 2, and  I_A,B(m) = |E_m +- E_(m-1)|^2 / 8.  With S3 the average over the phases gives, for
  equal pulses, 1/2 at zero delay and 1 at one period, relative to the far peaks.  Without S3 the number
  1/2 is NOT a bound: pulses whose phases differ by 0 or pi at random give 0 at zero delay (and still 1 at
  one period).  The row answers by S3.

The averages are done here numerically, on a grid of four phases per pulse (exact: the integrand has at most
the second harmonic of each phase).  Laser pulses of unrelated phases are the same classical train, so the
answers for "coherent-pulsed-random-phase" are the same.
"""
import itertools
import math

import numpy as np
from pe_theory import Abstain, observable


def detector_fields(arrangement, overlap, slot, amplitude):
    """Field amplitudes at detectors A and B in one slot, one entry per polarisation (S1).  'amplitude' maps
    a pulse number to its complex amplitude."""
    if arrangement == "beam-splitter":
        return [amplitude(slot) / math.sqrt(2.0)], [amplitude(slot) / math.sqrt(2.0)]
    if arrangement == "delay-interferometer":
        short, long_arm = amplitude(slot) / 2.0, amplitude(slot - 1) / 2.0
        if overlap == "identical":
            return [short + long_arm], [short - long_arm]
        if overlap == "orthogonal":
            return [short, long_arm], [short, -long_arm]
        raise Abstain(f"no calculation for the overlap {overlap!r}")
    raise Abstain(f"no calculation for the arrangement {arrangement!r}")


def mean_product(arrangement, overlap, delay):
    """<I_A(0) I_B(delay)> for equal pulses with independent, uniformly distributed phases (S2, S3)."""
    pulses = sorted({0, -1, delay, delay - 1})
    grid = [np.exp(2j * math.pi * step / 4.0) for step in range(4)]
    total = 0.0
    for phases in itertools.product(grid, repeat=len(pulses)):
        amplitude = dict(zip(pulses, phases)).__getitem__
        at_a, _ = detector_fields(arrangement, overlap, 0, amplitude)
        _, at_b = detector_fields(arrangement, overlap, delay, amplitude)
        total += sum(abs(e) ** 2 for e in at_a) * sum(abs(e) ** 2 for e in at_b)
    return total / 4 ** len(pulses)


@observable("photon.pulsed_coincidence_ratio")
def pulsed_coincidence_ratio(inputs, ctx):
    if inputs.get("source") not in ("single-emitter-pulsed", "coherent-pulsed-random-phase"):
        raise Abstain(f"no calculation for the source {inputs.get('source')!r}")
    arrangement, overlap = inputs.get("arrangement"), inputs.get("overlap")
    peak, first = int(inputs["peak"]), int(inputs["first_reference_peak"])
    symmetric = lambda delay: 0.5 * (mean_product(arrangement, overlap, delay) + mean_product(arrangement, overlap, -delay))  # noqa: E731
    reference = [symmetric(delay) for delay in (first, first + 1)]
    return {"ratio": symmetric(peak) / (sum(reference) / len(reference))}
