"""Heights of the acoustic peaks of the CMB temperature spectrum in Lambda-CDM.  Turn 5 (invalidation evals).

The physics: before recombination photons and baryons oscillate as one fluid in potential wells; the baryons'
inertia makes compressions (odd peaks) hotter and rarefactions (even peaks) cooler, and the cold dark matter,
which does not oscillate, sets the depth of the wells and, by its share of the density at recombination, how much
the decay of the potentials drives the first peaks (radiation driving).  The full calculation is a Boltzmann code
(CMBFAST, CAMB, CLASS), not installed here.  The answer uses the published fits to CMBFAST spectra:

  H2 = 0.0264 omega_b^-0.762 2.42^(n_s - 1) exp(-0.476 [ln(25.5 omega_b + 1.84 omega_m)]^2)
       (Page et al. 2003, Eq. 7, 2 % accurate for 50 % variations of the parameters)
  H3 = 2.17 omega_m^0.59 3.6^(n_s - 1) / {[1 + (omega_b/0.044)^2] [1 + 1.63 (1 - omega_b/0.071) omega_m]}
       (Hu et al. 2001, as printed in Page et al. 2003, Eq. 9, 1 % accurate near the WMAP parameters)

with this row's own omega_m = Omega_m h^2 and n_s, and the baryon density of the question.  The stated
uncertainty is the fits' accuracy.  Read from arXiv:astro-ph/0302220v2 (fetched 2026-12-20), pp.10.
"""
import math

from pe_theory import Abstain, observable


def h2(omega_b, omega_m, n_s):
    return 0.0264 * omega_b ** -0.762 * 2.42 ** (n_s - 1) * math.exp(-0.476 * math.log(25.5 * omega_b + 1.84 * omega_m) ** 2)


def h3(omega_b, omega_m, n_s):
    return 2.17 * omega_m ** 0.59 * 3.6 ** (n_s - 1) / ((1 + (omega_b / 0.044) ** 2) * (1 + 1.63 * (1 - omega_b / 0.071) * omega_m))


@observable("cmb.acoustic_peak_height_ratios")
def peak_height_ratios(inputs, ctx):
    if list(inputs["peaks"]) != [2, 3]:
        raise Abstain("the fits give the second and third peaks only")
    p = ctx.parameters
    h = p["H0_km_s_mpc"] / 100.0
    omega_m, omega_b, n_s = p["Omega_m"] * h * h, inputs["omega_b_h2"], p["n_s"]
    ratios = [h2(omega_b, omega_m, n_s), h3(omega_b, omega_m, n_s)]
    return {"peak_height_ratios": ratios}, {"sigma": {"peak_height_ratios": [0.02 * ratios[0], 0.01 * ratios[1]]}}
