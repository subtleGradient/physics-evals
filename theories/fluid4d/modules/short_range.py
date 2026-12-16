"""P7 in the laboratory: the Yukawa term of the medium's breathing mode.  This row's own calculation.

P7 adds l^2 R^2 to the action density R; write it f(R) = R + R^2 / (6 M^2), M = 1/(sqrt(6) l), an inverse
length.  Chain for the static weak field (c = 1, kappa = 8 pi G, metric -(1 + 2 Phi) dt^2 + (1 - 2 Psi) dx^2):

  1. Field equations of an f(R) action:  f' R_mn - f g_mn / 2 - D_m D_n f' + g_mn box f' = kappa T_mn.
  2. Their trace, with f' = 1 + R / (3 M^2):  (box - M^2) R = kappa M^2 T.  The curvature scalar is a field of
     mass M, sourced by matter: this is the breathing mode.
  3. A point mass m at rest (T = -m delta):  R = 2 G m M^2 exp(-M r) / r.
  4. The time-time equation to first order, with R_00 = laplacian(Phi) and f' - 1 = R / (3 M^2):
     laplacian(Phi) = kappa rho - R / 2 + laplacian(R) / (3 M^2) = (2/3) kappa rho - R / 6     (step 2 used).
  5. Try Phi = -(G m / r) [A + B exp(-M r)], using laplacian(exp(-M r) / r) = M^2 exp(-M r) / r - 4 pi delta:
     the delta terms give A + B = 4/3 and the exponential terms give B = 1/3, so A = 1.

    Phi(r) = -(G m / r) [1 + (1/3) exp(-r / lambda)],    lambda = 1/M = sqrt(6) l.

The G measured at large distance is the G of the action, and the Yukawa term has strength +1/3 whatever M is.
This is the known result for an R^2 term (Stelle 1978, cited from memory; the chain above does not rest on it).

The range, from numbers the row already carries (no new parameter).  On the R^2 plateau the expansion rate
is H = (M c / 2)(1 - 1/x), x the field variable of modules/cosmology.py (Einstein frame, slow roll; the height
of the plateau, V0 = (3/4) M^2 / (8 pi G), is Starobinsky's and is taken from memory, not rederived).  The
scale k left the horizon (k c = a H) N e-folds before the end of inflation, and N is the postulated number
behind the tilt.  If the medium then reheats at once into the radiation seen today (Omega_r from T_cmb and
N_eff by the black-body law, an import with hbar and k_B that the cosmology cells already carry; diluting as a^-4), the scale factor at the end is a_end = Omega_r^(1/4) (H0 / H_end)^(1/2), with
H_end = (M c / 2) sqrt(x_end) (1 - 1/x_end) the physical (Jordan-frame) rate there, and a_end is
exp(N) / sqrt(x_end) times the Einstein-frame scale factor at the exit.  Solving k c = a H for M:

    M c = 2 (k c)^2 exp(2N) (1 - 1/x_end) / [sqrt(x_end) (1 - 1/x)^2 sqrt(Omega_r) H0].

N enters in the exponent because the scale enters N logarithmically: each e-fold is a factor e^2 in M, so
the postulated spread of N (the reheating history, which the row does not compute) is nine orders of
magnitude in lambda.  Instant reheating, the neglect of changes in the number of radiation species and the
order-one factors at the end of slow roll are inside that spread.

The eval asks for the summed strength of the Yukawa terms whose range is at least the stated one.  The
answer is 1/3 if lambda is at least that range and 0 otherwise.  The verdict does not depend on the 1/3:
any strength of order one with this range is zero at 40 micrometres.
"""
import math
import sys

from pe_cosmology import blackbody_density_parameter, neutrino_to_photon_density
from pe_theory import observable

STRENGTH = 1.0 / 3.0                 # step 5 above: the scalar of an R^2 term, in units of Newton's potential
REFERENCE_PIVOT_PER_MPC = 0.05       # the scale whose exit the e-folds are counted from (modules/cosmology.py)


def breathing_mode_range(efolds, ctx):
    """lambda = 1/M in metres, for the reference scale leaving the horizon the given number of e-folds before the end."""
    megaparsec = 1.0e6 * ctx.constants["pc"]
    hubble = ctx.parameters["H0_km_s_mpc"] * 1.0e3 / megaparsec                          # 1/s
    radiation = (blackbody_density_parameter(ctx.constants["T_cmb"], ctx.constants)
                 * (1 + neutrino_to_photon_density(ctx.parameters["N_eff"])) / (ctx.parameters["H0_km_s_mpc"] / 100) ** 2)
    wavenumber = REFERENCE_PIVOT_PER_MPC * ctx.constants["c"] / megaparsec              # k c, 1/s
    # field_at is this row's own function (slow roll on the R^2 potential); the module is loaded before this one
    x, x_end = sys.modules["theory_module_cosmology"].field_at(efolds), 1 + 2 / math.sqrt(3)
    # ln(M c), because exp(2N) times the rest need not be formed for the comparison below
    log_rate = (math.log(2 * wavenumber ** 2 * (1 - 1 / x_end) / (math.sqrt(x_end) * (1 - 1 / x) ** 2 * math.sqrt(radiation) * hubble))
                + 2 * efolds)
    return ctx.constants["c"] * math.exp(-log_rate)


@observable("gravity.yukawa_strength")
def yukawa_strength(inputs, ctx):
    efolds, spread = ctx.parameters["efolds"], ctx.parameters["efolds_spread"]
    # The longest range the postulates allow is at the smallest N.  The answer is a step in lambda, so the
    # spread of N is propagated as the two ends of the band and not as a derivative.
    central, longest = breathing_mode_range(efolds, ctx), breathing_mode_range(efolds - spread, ctx)
    answer = STRENGTH if central >= inputs["range_m"] else 0.0
    at_longest = STRENGTH if longest >= inputs["range_m"] else 0.0
    return {"yukawa_strength": answer}, {"sigma": {"yukawa_strength": abs(at_longest - answer)}}
