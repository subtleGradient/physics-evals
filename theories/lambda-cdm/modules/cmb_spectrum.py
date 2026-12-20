"""Spectrum of the cosmic microwave background.  Additive module (helper pk-decisive, session 3).

Two steps, both written out.

1. Radiation in equilibrium with matter at temperature T (as in modules/history_radiation.py): the field has
   2 nu^2 / c^2 modes per unit area, time, frequency and solid angle crossing a surface (both polarizations),
   each a quantum oscillator with mean occupation n = 1/(exp(h nu / kT) - 1).  Intensity

       B_nu(T) = (2 h nu^3 / c^2) / (exp(h nu / kT) - 1).

2. What the expansion does to it.  After the last scattering photons move freely on null geodesics of a
   Robertson-Walker metric.  Along a geodesic the momentum falls as 1/a (the redshift), and the number of
   photons per mode, n, is conserved (Liouville's theorem: phase-space density is constant along free
   trajectories, and d^3x d^3p is invariant because volumes grow as a^3 while momenta shrink as 1/a).  So
   n(p, t) = n(p a(t)/a_e, t_e): an occupation 1/(exp(pc/kT_e) - 1) becomes 1/(exp(pc/kT) - 1) with
   T = T_e a_e / a.  A Planck spectrum stays a Planck spectrum at every frequency; only T changes.  The
   temperature today is not predicted; the eval gives it.

Not computed.  The same model predicts small departures: Compton scattering by hot electrons after
reionization and in clusters (a y-type distortion) and the damping of sound waves before recombination (a
mu-type distortion).  Both are expected below the errors of this measurement; no number for them is
produced here, and none is claimed.
"""
import numpy as np
from pe_theory import observable


def hertz(frequency_per_cm, constants):
    return 100.0 * constants["c"] * np.asarray(frequency_per_cm, dtype=float)


KJY = 1e-23          # W m^-2 Hz^-1


def planck_kjy_sr(frequency_per_cm, temperature, constants):
    nu = hertz(frequency_per_cm, constants)
    occupation = 1.0 / np.expm1(constants["h"] * nu / (constants["k_B"] * temperature))
    return 2.0 * constants["h"] * nu ** 3 / constants["c"] ** 2 * occupation / KJY


@observable("cmb.monopole_spectrum")
def monopole_spectrum(inputs, ctx):
    return {"brightness_kjy_sr": planck_kjy_sr(inputs["frequency_per_cm"], inputs["temperature_K"], ctx.constants)}
