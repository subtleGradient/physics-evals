"""Two large extra dimensions at the electroweak scale (Arkani-Hamed, Dimopoulos and Dvali 1998).

The paper's statement (arXiv:hep-ph/9803315, p.3).  With n compact dimensions of radius R in which only
gravity propagates, and one fundamental scale m_EW, the observed Planck mass is reproduced when

    R ~ 10^(30/n - 17) cm x (1 TeV / m_EW)^(1 + 2/n)                                  (their Eq. 4)

"For n = 1, R ~ 1e13 cm ... empirically excluded.  ... The case n = 2 (R ~ 100 um - 1 mm) is particularly
exciting"; p.5: "the gravitational force law should change from 1/r^2 to 1/r^4 on distances ~ 100 um - 1 mm".

What is computed here.  The row takes n = 2 and m_EW = 1 TeV ("the maximally dangerous case", their p.7)
and Eq. (4) as printed: R = 1e-2 cm = 100 um, the lower end of the range the paper names.  The graviton
in the compact dimensions is seen from our three as a tower of massive gravitons; on a square torus of
circumference 2 pi R they have masses |k| hbar / (R c) for every pair of integers k = (k1, k2) other than
(0, 0), and each adds a term of range R/|k| to the static potential:

    V(r) = V_Newton(r) [1 + (4/3) sum over k of exp(-|k| r / R)].

The strength 4/3 per mode is not in the 1998 paper.  It is half of the "alpha = 8/3 and lambda = R" that
Kapner et al. (arXiv:hep-ph/0611184, p.4) print for one extra dimension, whose lowest level has two modes
(k = +1, -1); that a massive graviton couples 4/3 as strongly as the massless one to static matter is
recalled from memory (Kehagias and Sfetsos 2000) and agrees with the printed 8/3.  The square torus with
equal radii is our choice (the paper names the two-sphere and the two-torus, p.8).

The eval asks for the summed strength of the terms of range at least lambda: (4/3) times the number of
lattice points with 0 < |k| <= R/lambda.  For separations below R the full sum turns 1/r into 1/r^3
(the paper's 1/r^4 force); the partial sum asked for understates that.
"""
import math

from pe_theory import observable


def radius_m(parameters):
    """Eq. (4) of hep-ph/9803315 as printed, in metres."""
    n = parameters["extra_dimensions"]
    centimetres = 10.0 ** (30.0 / n - 17.0) * (1.0 / parameters["fundamental_scale_tev"]) ** (1.0 + 2.0 / n)
    return centimetres / 100.0


def modes_within(reach, n):
    """Number of integer vectors k in n dimensions with 0 < |k| <= reach."""
    if n != 2:
        raise ValueError("only the two-dimensional torus is implemented")
    limit = int(math.floor(reach))
    count = 0
    for k1 in range(-limit, limit + 1):
        for k2 in range(-limit, limit + 1):
            if (k1 or k2) and k1 * k1 + k2 * k2 <= reach * reach:
                count += 1
    return count


@observable("gravity.yukawa_strength")
def yukawa_strength(inputs, ctx):
    n = int(ctx.parameters["extra_dimensions"])
    reach = radius_m(ctx.parameters) / inputs["range_m"]
    return {"yukawa_strength": 4.0 / 3.0 * modes_within(reach, n)}
