"""Higgs and top masses of the spectral Standard Model, as computed by its authors in 2006.

Source: A. H. Chamseddine, A. Connes and M. Marcolli, "Gravity and the standard model with neutrino
mixing", arXiv:hep-th/0610241, Section 5 (pp. 52-59 of the PDF).  Equation numbers are theirs.

Postulates used (results of the spectral action on the product of a four-manifold with a finite
noncommutative space, valid at one scale Lambda, which the authors call the unification scale):

  P1  the three gauge couplings are related as in SU(5): g3^2 = g2^2 = (5/3) g1^2 at Lambda   (pp. 4, 37)
  P2  the quartic coupling of the Higgs field is fixed by the gauge coupling,
          lambda~(Lambda) = g3^2 b / a^2                                                      (5.6)
  P3  the Yukawa couplings obey  Y2 = sum over generations of (y_nu^2 + y_e^2 + 3 y_u^2 + 3 y_d^2) = 4 g^2
      at Lambda                                                                               (5.26)
  P4  between Lambda and the Z mass nothing but the Standard Model runs ("big desert")        (p. 53)

Chain, exactly as the authors do it (one loop; their equations, typed from the paper):

  gauge couplings    d g_i / dt = b_i g_i^3 / (16 pi^2),  b = (41/6, -19/6, -7),  t = log(mu / M_Z)    (5.2)
                     started from the measured g_i(M_Z) of (5.4).  They do not meet, so P1 cannot hold
                     exactly; the authors take Lambda = 1e17 GeV, g = g2(Lambda) in P3 and g3(Lambda) in P2.
  top Yukawa         d y_t / dt = [ (9/2) y_t^3 - (17/12 g1^2 + 9/4 g2^2 + 8 g3^2) y_t ] / (16 pi^2)       (5.9)
  quartic            d lambda / dt = lambda gamma + (12 lambda^2 + B) / (8 pi^2)                         (5.13)
                     gamma = (12 y_t^2 - 9 g2^2 - 3 g1^2) / (16 pi^2)
                     B = (3/16) (3 g2^4 + 2 g1^2 g2^2 + g1^4) - 3 y_t^4                                  (5.14)
  boundary values    with the top Yukawa alone in P2 and P3:   lambda = 4 lambda~ = (16 pi / 3) alpha_3(Lambda),
                                                               y_t = (2 / sqrt 3) g             (5.10, 5.28)
                     with a tau-neutrino Yukawa equal to the top's at Lambda (the authors' preferred case,
                     suggested by the see-saw mechanism):      lambda = 4 pi alpha_3(Lambda),  y_t = g
                                                                                      (Remark 5.1, 5.29)
  masses             m_H = sqrt(2 lambda(M_Z)) v,   m_top = y_t(M_Z) v / sqrt 2,   v = 2 M_W / g2(M_Z)
                                                                                      (5.15, 5.24)

The numbers the paper prints for this chain are: lambda(Lambda) = 0.356, g(Lambda) = 0.517, y_t(Lambda) = 0.597,
lambda(M_Z) = 0.241, m_H "of the order of 170 GeV", "around 168 GeV" in the preferred case, y_t(M_Z) = 1.102
and 1.04 in the preferred case.  derivations/reproduce.py runs this module and prints the same quantities.

What the reproduction found.  The top-quark numbers come out as printed (1.102; 1.05 against the printed
1.04).  The printed lambda(M_Z) = 0.241 does NOT come out when Eq. (5.13) is fed the Yukawa coupling that
the model's own boundary condition gives; those equations then give 0.30 and a Higgs mass near 190 GeV
(179 GeV in the preferred case).  It comes out to three digits when y_t(M_Z) = 1.00, that is, when the
top Yukawa coupling is the one of the measured top mass.  The paper does not say which trajectory it used;
the printed Higgs mass is therefore read here as a calculation with the measured top mass as an input,
and that is what the row answers, with the value 1.00 declared as a parameter.

Answers given: the preferred case (tau-neutrino Yukawa equal to the top's).
  top    from the boundary condition (5.29).  Stated uncertainty: the difference between the two boundary
         cases, because the theory does not fix the tau-neutrino Yukawa coupling.
  Higgs  with y_t(M_Z) = 1.00 as in the paper.  Stated uncertainty: the difference from the calculation
         that uses the model's own Yukawa trajectory, because the paper's equations allow both readings.
Not covered by either, and said so in the README: two-loop running, the conversion of y_t(M_Z) to a pole
mass, and the fact that P1 fails by several per cent.
"""
import math

from pe_theory import Abstain, observable
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

B_GAUGE = (41.0 / 6.0, -19.0 / 6.0, -7.0)            # (5.2)
LOOP = 16.0 * math.pi ** 2


def gauge_at(t, low):
    """One-loop g1, g2, g3 at t = log(mu / M_Z), from their values at M_Z: 1/g^2(t) = 1/g^2(0) - 2 b t / (16 pi^2)."""
    return tuple(1.0 / math.sqrt(1.0 / g ** 2 - 2.0 * b * t / LOOP) for g, b in zip(low, B_GAUGE))


def slopes(t, state, low):
    y, lam = state
    g1, g2, g3 = gauge_at(t, low)
    dy = (4.5 * y ** 3 - (17.0 / 12.0 * g1 ** 2 + 2.25 * g2 ** 2 + 8.0 * g3 ** 2) * y) / LOOP        # (5.9)
    gamma = (12.0 * y ** 2 - 9.0 * g2 ** 2 - 3.0 * g1 ** 2) / LOOP                                   # (5.14)
    b_term = 3.0 / 16.0 * (3.0 * g2 ** 4 + 2.0 * g1 ** 2 * g2 ** 2 + g1 ** 4) - 3.0 * y ** 4
    dlam = lam * gamma + (12.0 * lam ** 2 + b_term) / (8.0 * math.pi ** 2)                           # (5.13)
    return [dy, dlam]


def integrate(y_top, lam_top, t_top, low):
    solution = solve_ivp(slopes, (t_top, 0.0), [y_top, lam_top], args=(low,), rtol=1e-10, atol=1e-12)
    return solution.y[0][-1], solution.y[1][-1]


def run_down(ctx, with_tau_neutrino, top_yukawa_low=None):
    """Everything the chain produces, for one of the two boundary cases.

    top_yukawa_low: if given, the top Yukawa trajectory is the one that ends at this value at M_Z
    (an input from experiment) instead of the one that starts from the model's boundary condition."""
    p = ctx.parameters
    low = (p["g1_mz"], p["g2_mz"], p["g3_mz"])
    t_top = math.log(p["unification_scale_gev"] / ctx.constants["m_Z"])                              # (5.8)
    _, g2_top, g3_top = gauge_at(t_top, low)
    alpha3_top = g3_top ** 2 / (4.0 * math.pi)
    if with_tau_neutrino:
        y_top, lam_top = g2_top, 4.0 * math.pi * alpha3_top                                          # (5.29), Remark 5.1
    else:
        y_top, lam_top = 2.0 / math.sqrt(3.0) * g2_top, 16.0 * math.pi / 3.0 * alpha3_top            # (5.28), (5.10)
    if top_yukawa_low is not None:
        y_top = brentq(lambda y: integrate(y, lam_top, t_top, low)[0] - top_yukawa_low, 0.05, 1.0, xtol=1e-10)
    y_low, lam_low = integrate(y_top, lam_top, t_top, low)
    vev = 2.0 * ctx.constants["m_W"] / p["g2_mz"]                                                    # v = 2 M / g
    return {"t": t_top, "g": g2_top, "y_top": y_top, "lambda_top": lam_top, "y_low": y_low, "lambda_low": lam_low,
            "vev_gev": vev, "m_higgs_gev": math.sqrt(2.0 * lam_low) * vev, "m_top_gev": y_low * vev / math.sqrt(2.0)}


@observable("particle.mass")
def particle_mass(inputs, ctx):
    particle = inputs["particle"]
    if particle == "t":
        preferred, bare = run_down(ctx, True), run_down(ctx, False)
        return {"mass_gev": preferred["m_top_gev"]}, {"sigma": {"mass_gev": abs(preferred["m_top_gev"] - bare["m_top_gev"])}}
    if particle == "H":
        printed = run_down(ctx, True, ctx.parameters["top_yukawa_mz_in_higgs_run"])
        own = run_down(ctx, True)
        return {"mass_gev": printed["m_higgs_gev"]}, {"sigma": {"mass_gev": abs(printed["m_higgs_gev"] - own["m_higgs_gev"])}}
    raise Abstain("out of scope: the 2006 calculation gives the Higgs and top masses only; the other masses are inputs of the model")


@observable("unification.alpha_s")
def alpha_s_from_unification(inputs, ctx):
    """P1 alone, with the paper's one-loop running (5.3): the strong coupling at the Z mass that makes the three
    couplings meet, given the other two there.

        1/alpha_1(t) = 1/alpha_1(0) - 41 t / (12 pi),   1/alpha_2(t) = 1/alpha_2(0) + 19 t / (12 pi),
        1/alpha_3(t) = 1/alpha_3(0) + 42 t / (12 pi),   t = log(mu / M_Z),

    with alpha_1 = alpha / cos^2(theta_W) the hypercharge coupling in the paper's normalization and
    alpha_2 = alpha / sin^2(theta_W).  P1 at the meeting scale: alpha_3 = alpha_2 = (5/3) alpha_1.
    The paper does not print this number; it says (p. 53) that "the predicted unification of the coupling
    constants does not hold exactly" and shows the three lines missing each other (Figure 1)."""
    alpha = 1.0 / inputs["alpha_inverse_mz"]
    sine_squared = inputs["sin2_theta_w_mz"]
    inverse_1, inverse_2 = (1.0 - sine_squared) / alpha, sine_squared / alpha
    step = 1.0 / (12.0 * math.pi)
    # (3/5) (inverse_1 - 41 step t) = inverse_2 + 19 step t
    t_meet = (0.6 * inverse_1 - inverse_2) / ((19.0 + 0.6 * 41.0) * step)
    if t_meet <= 0.0:
        raise Abstain("the hypercharge and weak couplings do not meet above the Z mass")
    inverse_3 = inverse_2 + 19.0 * step * t_meet - 42.0 * step * t_meet
    if inverse_3 <= 0.0:
        raise Abstain("the strong coupling required at the Z mass is not perturbative")
    return {"alpha_s_mz": 1.0 / inverse_3}
