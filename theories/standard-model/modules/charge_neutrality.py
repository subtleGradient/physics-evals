"""Why matter is neutral in the Standard Model: the anomaly conditions fix the charges.  Owner: pk-limits (session 3).  Additive file.

The chain, computed below with exact fractions:

  1. One generation of left-handed fields under SU(3) x SU(2) x U(1): the quark doublet q (colour triplet),
     the antiquarks u^c and d^c (colour antitriplets, weak singlets), the lepton doublet l, the antilepton
     e^c.  Their hypercharges Yq, Yu, Yd, Yl, Ye are five unknowns.
  2. The gauge symmetry survives quantization only if the anomalies cancel (Bouchiat, Iliopoulos and Meyer
     1972; Gross and Jackiw 1972; the gravitational one: Alvarez-Gaume and Witten 1984; all from memory):

         SU(3)^2 U(1):   2 Yq + Yu + Yd = 0
         SU(2)^2 U(1):   3 Yq + Yl = 0
         gravity^2 U(1): 6 Yq + 3 Yu + 3 Yd + 2 Yl + Ye = 0
         U(1)^3:         6 Yq^3 + 3 Yu^3 + 3 Yd^3 + 2 Yl^3 + Ye^3 = 0

     Four equations, five unknowns: the solution is fixed up to one overall normalization (and the
     exchange of the names u^c and d^c), provided Yq is not zero.  (The branch Yq = 0 has Yl = Ye = 0 and
     Yu = -Yd: leptons without hypercharge, which cannot give the electron a charge; not nature's.)
  3. The electric charge is Q = T3 + k Y.  The electron's mass term joins the lower member of l to e^c, so
     their charges are opposite: that fixes k.  The quark mass terms then name u^c and d^c.
  4. Result: Q(e) = -1, Q(neutrino) = 0, Q(u) = 2/3, Q(d) = -1/3 exactly, so the proton (uud) has +1 and
     the neutron (udd) has 0.  A body's charge is protons minus electrons.

What the chain does not cover.  With a right-handed neutrino the gravitational condition gains a term and
one more family of solutions appears: hypercharge plus a multiple of (baryon number minus lepton number).
Atoms stay neutral in it (the proton's and the electron's charges still cancel), but the neutron and the
neutrino get equal and opposite small charges, so matter with neutrons would be charged.  A Majorana mass
for that neutrino forbids the admixture; a Dirac mass alone does not.  The status quo on this board takes
the neutrino masses as inputs and does not say which kind they are.  The answer below is the one for the
field content of step 1, and for Majorana neutrinos.
"""
from fractions import Fraction
from math import isqrt

from pe_theory import observable

ZEPTO = 1e-21


def exact_root(value):
    """Square root of a fraction that is a perfect square."""
    numerator, denominator = isqrt(value.numerator), isqrt(value.denominator)
    if Fraction(numerator, denominator) ** 2 != value:
        raise ArithmeticError("the anomaly conditions have no rational solution")
    return Fraction(numerator, denominator)


def charges():
    """Electric charges of proton, electron and neutron from the four anomaly conditions (steps 2-4)."""
    yq = Fraction(1)                                   # the free normalization
    yl = -3 * yq                                       # SU(2)^2 U(1)
    quark_sum = -2 * yq                                # SU(3)^2 U(1): Yu + Yd
    ye = -(6 * yq + 3 * quark_sum + 2 * yl)            # gravity^2 U(1)
    cube_sum = -(6 * yq ** 3 + 2 * yl ** 3 + ye ** 3) / 3          # U(1)^3: Yu^3 + Yd^3
    product = (quark_sum ** 3 - cube_sum) / (3 * quark_sum)        # from a^3 + b^3 = (a+b)^3 - 3ab(a+b)
    spread = exact_root(quark_sum ** 2 - 4 * product)
    pair = ((quark_sum - spread) / 2, (quark_sum + spread) / 2)    # Yu and Yd in some order
    k = Fraction(1, 2) / (ye + yl)                     # step 3: Q(e^c) = -Q(lower member of l)
    electron = -Fraction(1, 2) + k * yl
    up, down = Fraction(1, 2) + k * yq, -Fraction(1, 2) + k * yq
    if sorted(k * y for y in pair) != sorted((-up, -down)):
        raise ArithmeticError("the antiquark charges do not pair with the quark doublet")
    return {"proton": 2 * up + down, "electron": electron, "neutron": up + 2 * down}


@observable("matter.net_charge")
def net_charge(inputs, ctx):
    q = charges()
    total = inputs["protons"] * q["proton"] + inputs["electrons"] * q["electron"] + inputs["neutrons"] * q["neutron"]
    return {"net_charge_zepto_e": float(total) / ZEPTO}
