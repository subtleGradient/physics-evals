"""Tri-bimaximal mixing (Harrison, Perkins, Scott 2002).

Postulate: the matrix of squared moduli |U_{flavour, mass state}|^2 is

               nu1    nu2    nu3
        e      2/3    1/3     0
        mu     1/6    1/3    1/2
        tau    1/6    1/3    1/2

("tri": nu2 is shared equally by three flavours; "bi": nu3 equally by two.)  In the standard
parametrization

    sin^2 theta13 = |U_e3|^2,
    sin^2 theta12 = |U_e2|^2 / (1 - |U_e3|^2),
    sin^2 theta23 = |U_mu3|^2 / (1 - |U_e3|^2).

The angles are computed from the matrix, not typed.  The pattern says nothing about the masses.
"""
from fractions import Fraction

from pe_theory import Abstain, observable

THIRD, HALF, ZERO = Fraction(1, 3), Fraction(1, 2), Fraction(0)
# rows e, mu, tau; columns nu1, nu2, nu3.  The first column follows from the other two (rows sum to one).
SQUARED_MODULI = {flavour: (1 - THIRD - third_state, THIRD, third_state)
                  for flavour, third_state in (("e", ZERO), ("mu", HALF), ("tau", HALF))}


def angles():
    u_e = SQUARED_MODULI["e"]
    u_mu = SQUARED_MODULI["mu"]
    return {
        "sin2_theta13": u_e[2],
        "sin2_theta12": u_e[1] / (1 - u_e[2]),
        "sin2_theta23": u_mu[2] / (1 - u_e[2]),
    }


@observable("neutrino.oscillation_parameters")
def oscillation_parameters(inputs, ctx):
    if inputs.get("flavours") != len(SQUARED_MODULI):
        raise Abstain("the pattern is a statement about three flavours")
    values = angles()
    if any(name not in values for name in ctx.outputs):
        raise Abstain("the mixing pattern does not involve the masses: the splittings are not predicted")
    return {name: float(values[name]) for name in ctx.outputs}
