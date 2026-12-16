"""The warped extra dimension at the torsion balance: nothing to see.

Randall and Sundrum, arXiv:hep-ph/9905221, PDF p.2: "There are no light Kaluza-Klein modes.  The
excitation scale is of order a TeV."  The exchange of a graviton of mass m between two bodies adds a
Yukawa term of range hbar / (m c) to the potential of the massless mode.
"""
from pe_theory import observable

TEV_IN_EV = 1.0e12


def kaluza_klein_range_m(ctx):
    energy_j = ctx.parameters["kk_scale_tev"] * TEV_IN_EV * ctx.constants["eV"]
    return ctx.constants["hbar"] * ctx.constants["c"] / energy_j


@observable("gravity.inverse_square_deviation_range")
def deviation_range(inputs, ctx):
    size = kaluza_klein_range_m(ctx)
    inside = inputs["range_scan_min_m"] <= size <= inputs["range_scan_max_m"]
    return {"range_m": size if inside else 0.0}
