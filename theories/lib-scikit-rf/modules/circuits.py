"""Adapter: the resonance of a condenser and a coil put to scikit-rf (RF and microwave network analysis).

The circuit is built from the library's lumped elements (an inductor in series with a capacitor, closed on a
short) and the library returns its impedance at any frequency.  The circuit rings where the reactance of the
closed loop is zero; the adapter finds that frequency by bracketing and root-finding on the library's output.
No circuit formula is written here.
"""
import numpy as np
import skrf
from pe_theory import Abstain, observable
from scipy.optimize import brentq
from skrf.media import DefinedGammaZ0

LOW_HZ, HIGH_HZ = 1.0, 1.0e12          # the search range: one hertz to a terahertz


def _reactance(inductance, capacitance, frequency_hz):
    frequency = skrf.Frequency.from_f(np.array([frequency_hz]), unit="hz")
    media = DefinedGammaZ0(frequency=frequency, z0=50.0)
    loop = media.inductor(inductance) ** media.capacitor(capacitance) ** media.short()
    return float(loop.z[0, 0, 0].imag)


def _resonance(inductance, capacitance):
    def reactance_at(log_frequency):
        return _reactance(inductance, capacitance, 10.0 ** log_frequency)
    low, high = np.log10(LOW_HZ), np.log10(HIGH_HZ)
    if reactance_at(low) * reactance_at(high) > 0.0:
        raise Abstain("no resonance between one hertz and a terahertz")
    return 10.0 ** brentq(reactance_at, low, high, xtol=1e-14, rtol=1e-14)


@observable("circuit.natural_frequency")
def natural_frequency(inputs, ctx):
    return {"frequency_hz": _resonance(float(inputs["inductance_h"]), float(inputs["capacitance_f"]))}


@observable("circuit.discharge_wavelength")
def discharge_wavelength(inputs, ctx):
    # The capacity is not given and a common factor of the answer is free: any one capacitance serves, and the
    # wave length is returned as the period of the oscillation (wave length over the speed of the waves).
    capacitance = 1.0e-9
    coils = np.atleast_1d(np.asarray(inputs["inductance_h"], dtype=float))
    return {"wavelength_m": [1.0 / _resonance(float(inductance), capacitance) for inductance in coils]}


@observable("circuit.coupled_wavelengths")
def coupled_wavelengths(inputs, ctx):
    raise Abstain("scikit-rf's lumped elements have no mutual inductance; two coils sharing flux cannot be set up without "
                  "writing their equivalent circuit by hand")
