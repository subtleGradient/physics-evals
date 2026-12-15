"""Classical continuum mechanics (before 1900) in the laboratory.

continuum.viscoelastic.shear_modulus
    Maxwell's viscoelastic element (J. C. Maxwell, Phil. Trans. R. Soc. 157, 49 (1867)): stress
    relaxes at the single rate mu/eta, so under sinusoidal strain
        G' = mu De^2/(1+De^2),  G'' = mu De/(1+De^2),  De = omega eta/mu.
    The loss is largest at De = 1, which fixes the instantaneous modulus from the two inputs:
    mu = eta * omega_peak.  No free parameter.  This is the classical answer; real supercooled
    liquids relax with a broad spectrum of rates, so it is expected to fail.

continuum.aging.jump_crossing_times
    Boltzmann's superposition principle (L. Boltzmann, 1874): the response is linear in the
    perturbation, so a jump of any size or sign has the same normalised relaxation function and
    crosses each level when the reference did.  Expected to fail: aging is nonlinear.

Not answered: continuum.relaxation.dielectric_peak_shift (needs Brownian rotation, Einstein 1905
and Debye 1913-1929).
"""
import numpy as np


def register(T):

    @T.capability("continuum.viscoelastic.shear_modulus")
    def shear_modulus(ctx, omega, eta, omega_peak):
        mu_s = eta * omega_peak                 # G'' = mu De/(1+De^2) is largest at De = 1, i.e. omega_peak = mu_s/eta
        de = np.asarray(omega, dtype=float) * eta / mu_s      # De = t_r omega with t_r = eta/mu_s
        return {"G_storage": mu_s * de * de / (1.0 + de * de), "G_loss": mu_s * de / (1.0 + de * de)}

    @T.capability("continuum.aging.jump_crossing_times")
    def jump_crossing_times(ctx, R_ref, t_ref, dX_ref, dX, dT_ref, dT, R):
        ln_t = np.interp(-np.asarray(R, dtype=float), -np.asarray(R_ref, dtype=float), np.log(np.asarray(t_ref, dtype=float)))
        return {"t": np.exp(ln_t)}
