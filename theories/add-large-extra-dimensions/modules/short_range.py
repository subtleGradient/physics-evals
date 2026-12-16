"""Large extra dimensions at the torsion balance: the size of the dimensions is the range of the departure.

Arkani-Hamed, Dimopoulos and Dvali, arXiv:hep-ph/9803315, Eq. (4):

    R ~ 10^(30/n - 17) cm  x  (1 TeV / m_EW)^(1 + 2/n)

from M_Pl^2 ~ M^(2+n) R^n with the fundamental scale M put at m_EW.  Below R the force between two masses
goes as 1/r^(2+n).  Just above R the first correction is the exchange of the lightest Kaluza-Klein
gravitons: on a torus there are 2n of them with mass 1/R, each coupled with gravitational strength, which
is a Yukawa term of range R.  With the factor 4/3 of a massive spin-2 exchange its strength is 8n/3 (the
8/3 that the experimenters use for one dimension).
"""
from pe_theory import observable

CENTIMETRE = 1.0e-2


def radius_m(ctx):
    n = ctx.parameters["n_extra_dimensions"]
    exponent = ctx.parameters["log10_radius_cm_per_inverse_n"] / n - ctx.parameters["log10_radius_cm_offset"]
    return 10.0 ** exponent * CENTIMETRE * (1.0 / ctx.parameters["fundamental_scale_tev"]) ** (1.0 + 2.0 / n)


def strength(ctx):
    return 8.0 * ctx.parameters["n_extra_dimensions"] / 3.0


@observable("gravity.inverse_square_deviation_range")
def deviation_range(inputs, ctx):
    size = radius_m(ctx)
    inside = inputs["range_scan_min_m"] <= size <= inputs["range_scan_max_m"]
    strong_enough = strength(ctx) >= inputs["strength_alpha"]
    return {"range_m": size if inside and strong_enough else 0.0}
