"""Optics and electricity of ordinary materials (evals/matter): what linear response and causality
give without a model of the material, and what the status quo cannot compute.

Kramers-Kronig.  The polarization of a medium at time t is a linear functional of the field at
earlier times only.  The complex refractive index N(w) = n(w) + i k(w) of a wave in such a medium
is then analytic in the upper half of the complex frequency plane and tends to 1 at high frequency,
and Cauchy's theorem ties its real part to its imaginary part (Kronig 1926, Kramers 1927):

    n(w) - 1 = (2/pi) P int_0^inf  w' k(w') / (w'^2 - w^2)  dw'.

No property of the material enters.  What does enter is k at ALL frequencies, and a measurement
covers a band.  The integral is therefore split:

    n(w) - 1 = I(w) + R(w),
    I(w) = the integral over the measured band, done exactly for k joined by straight lines in w;
    R(w) = the contribution of the absorption outside the band.

For w inside the band R is smooth: absorption at higher frequencies contributes a series in w^2,
absorption at lower frequencies a series in 1/w^2 (expand 1/(w'^2 - w^2)).  The question supplies
n at a few anchor frequencies; R is a short series of that kind passed through n - 1 - I at the
anchors (the "subtractive" form of the relation).  This is the only place where numbers are
adjusted, and they are adjusted to inputs of the question, not to the answers.

Truncation.  Causality cannot say what the unseen absorption is, so the answer has an uncertainty
that the relation itself leaves open.  It is estimated from the inputs alone: the calculation is
repeated with k continued beyond each end of the band at its end value over a further 0, 50 and
200 per cent of the band's end frequency (any continuation joined continuously removes the
logarithm that a sharp cut-off would put at the band edge; which one is right is unknown), and with
three choices of the short series.  The answer is the median of the nine results and the stated
1-sigma is their standard deviation.  Frequencies are in units of 1/wavelength throughout; the
relation has no scale.

Contact charging.  The status quo has no calculation of the charge two surfaces exchange on
contact; see triboelectric_charge below.

Metals.  The optical constants of a real metal away from the far infrared need its band structure,
which is not implemented here; see metal_index below.
"""
import math

import numpy as np

from pe_theory import Abstain, observable

CONTINUATIONS = (0.0, 0.5, 2.0)                 # k held at its end value out to (1 + c) x the top edge, and down to the bottom edge / (1 + c)
SERIES = ((0, 2, -2), (0, 2, -2, 4), (0, 2, -2, -4))   # powers of frequency in the out-of-band remainder


def band_integral(nodes, k, at):
    """(2/pi) P int w' k(w') / (w'^2 - w^2) dw' over [nodes[0], nodes[-1]] for k linear between nodes.

    On a segment [a, b] with k = c0 + s w', using w'/(w'^2 - w^2) = (1/2)[1/(w' - w) + 1/(w' + w)]:
        int = s (b - a) + (1/2) (c0 + s w) ln|(b - w)/(a - w)| + (1/2) (c0 - s w) ln((b + w)/(a + w)).
    Where w is a node, the two segments that meet there each carry a term k(w) ln|0| of opposite
    sign (k is continuous), which cancel in the principal value; they are left out.  At an end node
    of the whole range nothing cancels and the result is not defined.
    """
    nodes, k = np.asarray(nodes, dtype=float), np.asarray(k, dtype=float)
    result = np.zeros(len(at))
    for index, w in enumerate(at):
        total = 0.0
        for a, b, ka, kb in zip(nodes[:-1], nodes[1:], k[:-1], k[1:]):
            if b == a:
                continue
            slope = (kb - ka) / (b - a)
            c0 = ka - slope * a
            log_b = math.log(abs(b - w)) if b != w else 0.0
            log_a = math.log(abs(a - w)) if a != w else 0.0
            total += slope * (b - a) + 0.5 * (c0 + slope * w) * (log_b - log_a) \
                + 0.5 * (c0 - slope * w) * math.log((b + w) / (a + w))
        result[index] = 2.0 / math.pi * total
    return result


def index_from_absorption(frequency, k, anchor_frequency, anchor_n, target_frequency):
    """Median and spread of n at the targets over the continuations and series described above."""
    order = np.argsort(frequency)
    frequency, k = np.asarray(frequency, dtype=float)[order], np.asarray(k, dtype=float)[order]
    anchor_frequency, anchor_n = np.asarray(anchor_frequency, dtype=float), np.asarray(anchor_n, dtype=float)
    target_frequency = np.asarray(target_frequency, dtype=float)
    scale = math.sqrt(frequency[0] * frequency[-1])        # keeps the powers of frequency of order one
    results = []
    for continuation in CONTINUATIONS:
        nodes, values = frequency, k
        if continuation > 0.0:
            nodes = np.concatenate([[frequency[0] / (1.0 + continuation)], frequency, [frequency[-1] * (1.0 + continuation)]])
            values = np.concatenate([[k[0]], k, [k[-1]]])
        remainder = anchor_n - 1.0 - band_integral(nodes, values, anchor_frequency)
        inside = band_integral(nodes, values, target_frequency)
        for powers in SERIES:
            if len(powers) > len(anchor_frequency):
                continue
            design = np.stack([(anchor_frequency / scale) ** power for power in powers], axis=1)
            coefficients = np.linalg.lstsq(design, remainder, rcond=None)[0]
            outside = np.stack([(target_frequency / scale) ** power for power in powers], axis=1) @ coefficients
            results.append(1.0 + inside + outside)
    if not results:
        raise Abstain("fewer anchors than the three terms the out-of-band remainder needs")
    results = np.array(results)
    return np.median(results, axis=0), np.std(results, axis=0)


@observable("optics.index_from_absorption")
def refractive_index_from_absorption(inputs, ctx):
    wavelength = np.asarray(inputs["wavelength_um"], dtype=float)
    k = np.asarray(inputs["extinction_coefficient"], dtype=float)
    anchors = np.asarray(inputs["anchor_wavelength_um"], dtype=float)
    targets = np.asarray(inputs["target_wavelength_um"], dtype=float)
    if len(wavelength) < 4 or len(wavelength) != len(k):
        raise Abstain("an absorption spectrum of at least four points is needed")
    if targets.min() <= wavelength.min() or targets.max() >= wavelength.max():
        raise Abstain("a target at or beyond the edge of the measured band: the index there depends mostly on absorption that was not given")
    n, spread = index_from_absorption(1.0 / wavelength, k, 1.0 / anchors, inputs["anchor_refractive_index"], 1.0 / targets)
    return {"refractive_index": n}, {"sigma": {"refractive_index": spread}}


@observable("triboelectric.charge_density")
def triboelectric_charge(inputs, ctx):
    raise Abstain("out of scope: no calculation in the Standard Model with classical electrodynamics, as anyone has carried it out, "
                  "gives the charge two real surfaces exchange on contact; the carrier (electrons, ions, transferred material) is "
                  "itself undecided, and a work function of an ideal surface is an input the status quo would have to be given and "
                  "a rule for using it that it does not have")


@observable("optics.metal_index_extrapolation")
def metal_index(inputs, ctx):
    raise Abstain("out of scope here: the optical response of a real metal is that of its conduction electrons plus transitions "
                  "between bands, and the second needs the band structure of each metal (a density-functional calculation), which "
                  "this implementation of the status quo does not contain; the conduction electrons alone are the row "
                  "drude-free-electron")
