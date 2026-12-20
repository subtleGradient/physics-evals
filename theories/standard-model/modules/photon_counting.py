"""Coincidence counts of pulsed light behind beam splitters, from the quantum theory of the field.
Added by pk-hom for evals/quantum (photon.pulsed_coincidence_ratio); additive to the row.

Postulates used (the numbering continues modules/quantum_foundations.py):

  Q1  states are vectors (density matrices) on a tensor product;  Q2  Born rule.
  F1  Each pulse of the source is one mode of the field, a harmonic oscillator with lowering operator a_n;
      photons are identical bosons, so the state of several pulses lives on the Fock space of the modes.
  F2  Linear optics (beam splitters, delays, polarisation rotators) is a unitary on the modes: the mode d
      that reaches a detector in a time slot is a linear combination of the source modes and of modes that
      enter empty.
  F3  A detector absorbs one quantum from the mode that reaches it (summed over polarisations).  The
      probability that detector A fires in slot m and detector B in slot m' is therefore proportional to
      || d_B(m') d_A(m) |psi> ||^2 (Glauber's photodetection formula, adopted here as the detector model;
      it is first-order perturbation theory for a weak absorber and is not derived in this file).

What is computed.  Eight successive pulses, the whole Fock space of their modes truncated at one photon
per mode (256 dimensions; exact for one photon per pulse, because only lowering operators act).  The
operators d are built as 256 x 256 matrices from F2 and applied to the state; the empty input ports are left
out because a lowering operator of an empty mode gives zero.  The answer is the coincidence probability at
the asked delay over the mean at the reference delays.

  arrangement "beam-splitter":        d_A(m) = d_B(m) = a_m / sqrt(2)
  arrangement "delay-interferometer": short arm s_m = a_m / sqrt(2), long arm l_m = a_{m-1} / sqrt(2),
                                      d_A(m) = (s_m + e^{i theta} l_m) / sqrt(2),  d_B(m) = (s_m - e^{i theta} l_m) / sqrt(2)
  overlap "orthogonal":               the long arm arrives in the other polarisation; a detector then has two
                                      modes per slot, a_m / 2 and +- a_{m-1} / 2, and its counts are summed

Laser pulses (source "coherent-pulsed-random-phase"): a coherent state is an eigenstate of every a_n, so
each a_n is replaced by its eigenvalue alpha e^{i phi_n}, and the result is averaged over independent phases
phi_n (exactly, on a grid of four phases per pulse: the integrand has at most the second harmonic).

Nothing here knows the quality of a real source: a second excitation within one pulse, background light
and photons that are not identical are not modelled, and the answer carries no error.
"""
import functools
import itertools
import math

import numpy as np
from pe_theory import Abstain, observable

PULSES = list(range(-4, 4))            # source pulses n = -4 .. 3; the detectors are asked about slots -3 .. 3
INTERFEROMETER_PHASE = 0.7             # theta: any value; derivations/photon_counting_check.py shows the answers do not depend on it


@functools.lru_cache(maxsize=None)
def lowering_operators(count):
    """a_n for 'count' modes truncated at one quantum each: kron products of [[0, 1], [0, 0]]."""
    lower, identity = np.array([[0.0, 1.0], [0.0, 0.0]]), np.eye(2)
    operators = []
    for index in range(count):
        out = np.array([[1.0]])
        for position in range(count):
            out = np.kron(out, lower if position == index else identity)
        operators.append(out)
    return operators


def detector_modes(arrangement, overlap, slot):
    """{detector: [coefficients over PULSES, one list per polarisation]} for one time slot (F2)."""
    def unit(pulse, factor):
        vector = np.zeros(len(PULSES), dtype=complex)
        vector[PULSES.index(pulse)] = factor
        return vector
    if arrangement == "beam-splitter":
        return {"A": [unit(slot, 1.0 / math.sqrt(2.0))], "B": [unit(slot, 1.0 / math.sqrt(2.0))]}
    if arrangement == "delay-interferometer":
        short, long_arm = unit(slot, 0.5), unit(slot - 1, 0.5 * np.exp(1j * INTERFEROMETER_PHASE))
        if overlap == "identical":
            return {"A": [short + long_arm], "B": [short - long_arm]}
        if overlap == "orthogonal":
            return {"A": [short, long_arm], "B": [short, -long_arm]}
        raise Abstain(f"no calculation for the overlap {overlap!r}")
    raise Abstain(f"no calculation for the arrangement {arrangement!r}")


def coincidence_single_photons(modes_a, modes_b, operators, state):
    """sum over polarisations of || d_B d_A |psi> ||^2  (F3)."""
    total = 0.0
    for u in modes_a:
        d_a = sum(c * op for c, op in zip(u, operators) if c != 0)
        after_a = d_a @ state
        for v in modes_b:
            d_b = sum(c * op for c, op in zip(v, operators) if c != 0)
            total += float(np.vdot(d_b @ after_a, d_b @ after_a).real)
    return total


def coincidence_coherent(modes_a, modes_b):
    """The same for coherent pulses of unit mean photon number and independent random phases."""
    used = sorted({i for vector in modes_a + modes_b for i in np.flatnonzero(vector)})
    grid = [np.exp(2j * math.pi * step / 4.0) for step in range(4)]
    total = 0.0
    for phases in itertools.product(grid, repeat=len(used)):
        alpha = np.zeros(len(PULSES), dtype=complex)
        alpha[used] = phases
        intensity_a = sum(abs(np.dot(u, alpha)) ** 2 for u in modes_a)
        intensity_b = sum(abs(np.dot(v, alpha)) ** 2 for v in modes_b)
        total += intensity_a * intensity_b
    return total / 4 ** len(used)


def coincidences(source, arrangement, overlap, delay):
    """Probability (arbitrary common unit) that A fires in slot 0 and B in slot 'delay', averaged with -delay."""
    if source == "single-emitter-pulsed":
        operators = lowering_operators(len(PULSES))
        state = np.zeros(2 ** len(PULSES))
        state[-1] = 1.0                                     # |1,1,...,1>: one photon in every pulse
    values = []
    for signed in {delay, -delay}:
        modes_a = detector_modes(arrangement, overlap, 0)["A"]
        modes_b = detector_modes(arrangement, overlap, signed)["B"]
        if source == "single-emitter-pulsed":
            values.append(coincidence_single_photons(modes_a, modes_b, operators, state))
        elif source == "coherent-pulsed-random-phase":
            values.append(coincidence_coherent(modes_a, modes_b))
        else:
            raise Abstain(f"no calculation for the source {source!r}")
    return sum(values) / len(values)


@observable("photon.pulsed_coincidence_ratio")
def pulsed_coincidence_ratio(inputs, ctx):
    peak, first = int(inputs["peak"]), int(inputs["first_reference_peak"])
    if not (0 <= peak <= 3 and 1 <= first <= 2):
        raise Abstain("the eight pulses kept here reach delays of three periods; asked for more")
    source, arrangement, overlap = inputs.get("source"), inputs.get("arrangement"), inputs.get("overlap")
    # Beyond the interferometer's delay the detected light comes from pulses that never met: every further
    # peak equals these two (checked for delays up to 3 in derivations/photon_counting_check.py).
    reference = [coincidences(source, arrangement, overlap, delay) for delay in (first, first + 1)]
    return {"ratio": coincidences(source, arrangement, overlap, peak) / (sum(reference) / len(reference))}
