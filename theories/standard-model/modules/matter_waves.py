"""Matter waves of a free charged lepton behind material gratings (evals/quantum).  Turn 5, double-slit agent.

What the Standard Model says here, and nothing more:
  M1  a free positron (or electron) of kinetic energy T is a solution of the free Dirac equation with
      E^2 = (p c)^2 + (m_e c^2)^2, so its wave has the de Broglie wavelength lambda = h / p = h c / sqrt(T^2 + 2 T m_e c^2);
  M2  for transverse distances much larger than lambda the spinor components propagate as the paraxial
      (Fresnel) wave equation; the detection probability is the squared modulus of the amplitude (Born);
  M3  an opaque grating multiplies the amplitude by its transmission (1 in a slit, 0 on a bar).
The constants consumed are h, c, e (to turn keV into joules) and m_e (the positron has the electron's mass in the
model: CPT).  Nothing about the apparatus is fitted.

The interferometer (Sala et al. 2019, as the question states it): a spatially incoherent beam, i.e. every point
x0 of the first grating G1 (period d1) radiates independently; a second grating G2 (period d2) at distance L1; the
detector at distance L2 behind G2.  Derivation, done once by hand and evaluated below as a sum:

  A point source at x0 lights G2 with a spherical wave.  Writing G2's transmission as a Fourier series
  t2(x) = sum_k b_k exp(2 pi i k x / d2), Fresnel propagation over L1 then L2 gives, at the detector,
      psi(X) ~ sum_k b_k exp(2 pi i k (X L1 + x0 L2) / (d2 (L1 + L2))) exp(-i pi k^2 xi),
      xi = lambda L1 L2 / (d2^2 (L1 + L2))                       (the Talbot parameter of G2 for a point source).
  |psi|^2 = sum_{k,k'} b_k b_k'* exp(2 pi i m (X L1 + x0 L2)/(d2 L)) exp(-i pi (k^2 - k'^2) xi),  m = k - k', L = L1 + L2.
  Averaging over x0 with G1's intensity transmission |t1|^2 = sum_n a_n exp(2 pi i n x0 / d1) keeps only the terms
  with m L2 / (d2 L) = n / d1: for m = 1 this is d1 L2 = d2 (L1 + L2), the paper's resonance L1/L2 = d1/d2 - 1,
  and the fringe period in X is d2 L / L1 = d1 L2 / L1.  The amplitude of the first harmonic is a_1 B_1(xi) with
      B_1(xi) = sum_k b_k b_{k-1} exp(-2 pi i k xi)      (up to a phase),
  and the mean is a_0 B_0, B_0 = sum_k |b_k|^2 = f2.  The contrast of a sinusoidal fit is 2 |a_1 B_1| / (a_0 B_0);
  divided by its value at a reference energy only |B_1(xi)| survives: G1's open fraction and every factor that
  does not depend on the energy cancel.

For a binary G2 of open fraction f: b_0 = f, b_k = sin(pi k f) / (pi k).  A ballistic (ray) model of the same
gratings has no xi at all: its shadow contrast is the same at every energy.
"""
import math

import numpy as np
from pe_theory import Abstain, observable

LEPTONS = ("positron", "electron")
HARMONICS = 400          # terms of the Fourier sum on each side; they fall as 1/k^2


def de_broglie_wavelength_m(kinetic_kev, c):
    """M1: lambda = h c / (p c), with (p c)^2 = T^2 + 2 T m c^2, all in joules."""
    kinetic = kinetic_kev * 1e3 * c["e"]
    rest = c["m_e"] * c["c"] ** 2
    return c["h"] * c["c"] / math.sqrt(kinetic ** 2 + 2.0 * kinetic * rest)


def binary_coefficient(k, fraction):
    return fraction if k == 0 else math.sin(math.pi * k * fraction) / (math.pi * k)


def first_harmonic(xi, fraction):
    """|B_1(xi)| for a binary grating of the given open fraction (M2, M3)."""
    ks = np.arange(-HARMONICS, HARMONICS + 1)
    b = np.array([binary_coefficient(int(k), fraction) for k in ks])
    b_previous = np.array([binary_coefficient(int(k) - 1, fraction) for k in ks])
    return abs(np.sum(b * b_previous * np.exp(-2j * math.pi * ks * xi)))


@observable("interference.talbot_lau_relative_contrast")
def talbot_lau_relative_contrast(inputs, ctx):
    if str(inputs["particle"]) not in LEPTONS:
        raise Abstain("only a free electron or positron is computed here")
    d2 = float(inputs["grating_periods_um"][1]) * 1e-6
    fraction = float(inputs["open_fractions"][1])
    l1 = float(inputs["grating_separation_mm"]) * 1e-3
    l2 = float(inputs["detector_distance_mm"]) * 1e-3

    def contrast(kinetic_kev):
        xi = de_broglie_wavelength_m(float(kinetic_kev), ctx.constants) * l1 * l2 / (d2 ** 2 * (l1 + l2))
        return first_harmonic(xi, fraction)

    reference = contrast(inputs["reference_energy_kev"])
    if reference == 0.0:
        raise Abstain("the reference energy sits on a zero of the contrast")
    return {"relative_contrast": [float(contrast(energy) / reference) for energy in inputs["kinetic_energies_kev"]]}
