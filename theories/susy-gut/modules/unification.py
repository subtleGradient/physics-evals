"""Gauge-coupling unification with the particle content of the MSSM.

Postulate: the three gauge groups are subgroups of one simple group, so that at the scale where
it breaks the three couplings are equal, with the hypercharge coupling normalized as in SU(5):

    alpha_1 = (5/3) alpha / cos^2(theta_W),     alpha_2 = alpha / sin^2(theta_W),     alpha_3 = alpha_s.

Between the Z mass and that scale each coupling runs with the renormalization-group equations of the
particle content (Georgi, Quinn and Weinberg 1974), here at two loops in the gauge couplings:

    d(1/alpha_i)/d ln(mu) = -b_i / (2 pi) - sum_j b_ij alpha_j / (8 pi^2).

Content: the Standard Model below the declared superpartner scale M_S (one common mass for all
superpartners and the second Higgs doublet: a step threshold), the MSSM above it.  Given alpha_1 and
alpha_2 at the Z mass, the module finds the value of alpha_3 there for which all three meet.

Left out, and counted in the stated uncertainty: the Yukawa terms of the two-loop equations, the
three-loop terms, and the matching corrections at the thresholds.  The stated sigma is half the
difference between the two-loop and the one-loop answers.  Not counted, because no postulate here
fixes them: the masses of the heavy particles at the unification scale, and any splitting of the
superpartner masses around M_S.

The coefficients are group theory for the stated content (Machacek and Vaughn 1983; for the MSSM,
Martin and Vaughn 1994); they were typed from memory and not re-derived here.
(The integration routine is the same as in theories/su5-gut/modules/unification.py; each theory carries
its own copy with its own coefficients.)
"""
import math

from pe_theory import Abstain, observable
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

# One- and two-loop coefficients, SU(5) normalization of the hypercharge, order (U(1), SU(2), SU(3)).
STANDARD_MODEL = ([41 / 10, -19 / 6, -7],
                  [[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]])
MSSM = ([33 / 5, 1, -3],
        [[199 / 25, 27 / 5, 88 / 5], [9 / 5, 25, 24], [11 / 5, 9, 14]])
HIGHEST_SCALE_GEV = 1e19          # the search for the meeting point stops at the Planck scale


def slopes(content, two_loop):
    one, two = content

    def derivative(t, inverse):
        alphas = [1 / value for value in inverse]
        return [-one[i] / (2 * math.pi) - (sum(two[i][j] * alphas[j] for j in range(3)) / (8 * math.pi ** 2) if two_loop else 0.0)
                for i in range(3)]
    return derivative


def mismatch(alpha_3, inverse_1, inverse_2, segments, two_loop):
    """1/alpha_3 - 1/alpha_1 at the scale where alpha_1 = alpha_2, and that scale in GeV."""
    state = [inverse_1, inverse_2, 1 / alpha_3]
    for index, (low, high, content) in enumerate(segments):
        last = index == len(segments) - 1

        def meet(t, inverse):
            return inverse[0] - inverse[1]
        meet.terminal = True
        solution = solve_ivp(slopes(content, two_loop), [math.log(low), math.log(high)], state, rtol=1e-10, atol=1e-12,
                             events=meet if last else None)
        state = list(solution.y[:, -1])
        if last:
            if not solution.t_events[0].size:
                raise Abstain("the hypercharge and weak couplings do not meet below the Planck scale")
            return state[2] - state[0], math.exp(solution.t[-1])


def unified_alpha_s(inputs, ctx, two_loop=True):
    """(alpha_s at the Z mass, unification scale in GeV)."""
    alpha = 1 / inputs["alpha_inverse_mz"]
    sine_squared = inputs["sin2_theta_w_mz"]
    inverse_1 = 3 / 5 * (1 - sine_squared) / alpha
    inverse_2 = sine_squared / alpha
    z_mass = inputs["z_mass_gev"]
    threshold = ctx.parameters["superpartner_mass_scale_gev"]
    segments = [(z_mass, threshold, STANDARD_MODEL), (threshold, HIGHEST_SCALE_GEV, MSSM)]
    weakest, strongest = 0.03, 0.5
    answer = brentq(lambda value: mismatch(value, inverse_1, inverse_2, segments, two_loop)[0], weakest, strongest, xtol=1e-10)
    return answer, mismatch(answer, inverse_1, inverse_2, segments, two_loop)[1]


@observable("unification.alpha_s")
def alpha_s_from_unification(inputs, ctx):
    two_loop, _ = unified_alpha_s(inputs, ctx, two_loop=True)
    one_loop, _ = unified_alpha_s(inputs, ctx, two_loop=False)
    return {"alpha_s_mz": two_loop}, {"sigma": {"alpha_s_mz": abs(two_loop - one_loop) / 2}}
