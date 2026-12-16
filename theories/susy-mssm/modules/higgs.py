"""The mass of the light Higgs boson in the minimal supersymmetric standard model (MSSM).

Supersymmetry fixes the quartic coupling of the Higgs potential in terms of the gauge couplings, so
the mass of the lightest scalar is not a free parameter as in the Standard Model.  At tree level

    m_h <= m_Z |cos 2 beta|,

and the loop of top quarks and their scalar partners (stops) raises it.  In the decoupling limit
(heavy second Higgs doublet) the leading one-loop result is (Okada, Yamaguchi and Yanagida 1991;
Ellis, Ridolfi and Zwirner 1991; Haber and Hempfling 1991)

    m_h^2 = m_Z^2 cos^2(2 beta) + [3 G_F m_t^4 / (sqrt(2) pi^2)] [ln(M_S^2/m_t^2) + (X_t^2/M_S^2)(1 - X_t^2/(12 M_S^2))],

with M_S the stop mass scale and X_t the stop mixing.  The bracket's second part runs from 0 (no
mixing) to 3 (X_t^2 = 6 M_S^2, "maximal mixing").

The MSSM therefore predicts an upper bound and a range, not a number: tan beta, M_S and X_t are free.
What this module answers is the range at a declared benchmark:

    central value   the midpoint between no mixing and maximal mixing, at the declared tan beta and M_S,
                    with the running top mass m_t(m_t) (one-loop QCD), which absorbs the largest
                    two-loop correction;
    sigma           half the spread between the two mixings, in quadrature with the change when the
                    pole mass is used instead of the running mass (the size of the two-loop terms
                    left out).

The formula is typed from memory and checked only for its prefactor (3 g^2 m_t^4 / (8 pi^2 m_W^2)
in the other common notation).
"""
import math

from pe_theory import Abstain, observable

MAXIMAL_MIXING_TERM = 3.0          # (X^2/M^2)(1 - X^2/(12 M^2)) at X^2 = 6 M^2


def alpha_s_one_loop(mu, alpha_mz, m_z):
    flavours = 5
    b0 = 11 - 2 * flavours / 3
    return alpha_mz / (1 + alpha_mz * b0 / (2 * math.pi) * math.log(mu / m_z))


def light_higgs_mass(top, mixing_term, ctx):
    p, c = ctx.parameters, ctx.constants
    tan_beta = p["tan_beta"]
    cos_2beta = (1 - tan_beta ** 2) / (1 + tan_beta ** 2)
    tree = (c["m_Z"] * cos_2beta) ** 2
    loop = 3 * c["G_F"] * top ** 4 / (math.sqrt(2) * math.pi ** 2) * (math.log(p["stop_mass_scale_gev"] ** 2 / top ** 2) + mixing_term)
    return math.sqrt(tree + loop)


def prediction(ctx):
    """(central, sigma, details) in GeV."""
    c, p = ctx.constants, ctx.parameters
    pole = c["m_t"]
    running = pole / (1 + 4 * alpha_s_one_loop(pole, p["alpha_s_mz"], c["m_Z"]) / (3 * math.pi))
    low, high = light_higgs_mass(running, 0.0, ctx), light_higgs_mass(running, MAXIMAL_MIXING_TERM, ctx)
    low_pole, high_pole = light_higgs_mass(pole, 0.0, ctx), light_higgs_mass(pole, MAXIMAL_MIXING_TERM, ctx)
    central = (low + high) / 2
    truncation = (low_pole + high_pole) / 2 - central
    sigma = math.hypot((high - low) / 2, truncation)
    return central, sigma, {"no mixing": low, "maximal mixing": high, "no mixing, pole mass": low_pole,
                            "maximal mixing, pole mass": high_pole, "running top mass": running,
                            "tree-level bound": c["m_Z"] * abs((1 - p["tan_beta"] ** 2) / (1 + p["tan_beta"] ** 2))}


@observable("particle.mass")
def particle_mass(inputs, ctx):
    if inputs["particle"] != "H":
        raise Abstain("only the light Higgs mass is constrained by supersymmetry here; the W mass is the Standard Model's plus superpartner loops that are not computed")
    mass, sigma, _ = prediction(ctx)
    return {"mass_gev": mass}, {"sigma": {"mass_gev": sigma}}
