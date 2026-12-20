"""Compton scattering cross section of a free electron (evals/radiation/compton-cross-section-xcom).
Owner: pk-radiation.  No fitted number.

Adopted, not derived here: the Klein-Nishina differential cross section, the lowest-order result of
quantum electrodynamics for a photon scattering off a free electron at rest, averaged over
polarizations (O. Klein and Y. Nishina 1929; the formula is recalled from memory).  With w = E'/E
the ratio of scattered to incident photon energy and t the scattering angle,

    d sigma / d Omega = (r_e^2 / 2) w^2 (w + 1/w - sin^2 t),     w = 1 / (1 + k (1 - cos t)),

k = E / m c^2 and r_e = alpha hbar / (m c) the classical electron radius.  The ratio w is the
Compton kinematics derived in modules/gamma_rays.py.  The total cross section is the integral
over the sphere, done here numerically (Gauss-Legendre in cos t).

Left out: the binding and motion of the atomic electrons (the incoherent scattering function),
which lowers the cross section at low energy in heavy atoms and is not estimated here; and the
radiative corrections of relative order alpha (including double Compton scattering), for which
an uncertainty is stated."""
import math

import numpy as np
from pe_theory import observable

BARN_PER_M2 = 1.0e28
EV_PER_MEV = 1.0e6
NODES, WEIGHTS = np.polynomial.legendre.leggauss(200)


def klein_nishina_total_m2(k, electron_radius_m):
    cos_t = NODES
    ratio = 1.0 / (1.0 + k * (1.0 - cos_t))
    integrand = 0.5 * ratio ** 2 * (ratio + 1.0 / ratio - (1.0 - cos_t ** 2))
    return 2.0 * math.pi * electron_radius_m ** 2 * float(np.sum(WEIGHTS * integrand))


@observable("photon.incoherent_cross_section")
def incoherent_cross_section(inputs, ctx):
    constants = ctx.constants
    rest_mev = constants["m_e"] * constants["c"] ** 2 / constants["e"] / EV_PER_MEV
    radius = constants["alpha"] * constants["hbar"] / (constants["m_e"] * constants["c"])
    energies = inputs["photon_energy_mev"]
    values = [klein_nishina_total_m2(energy / rest_mev, radius) * BARN_PER_M2 for energy in energies]
    # Radiative corrections are of relative order alpha/pi times a logarithm of the energy: uncomputed.
    radiative = [constants["alpha"] / math.pi * (1.0 + math.log(1.0 + 2.0 * energy / rest_mev)) for energy in energies]
    return ({"incoherent_barn_per_electron": values},
            {"sigma": {"incoherent_barn_per_electron": [v * r for v, r in zip(values, radiative)]}})
