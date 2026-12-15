"""Simple-pole Regge exchange for total cross sections (Donnachie-Landshoff form)."""
import numpy as np
from pe_theory import Abstain, observable


def total_cross_section_mb(sqrt_s, antiproton, ctx):
    """sigma = X s^epsilon + Y s^-eta, s in GeV^2; Y depends on the reaction."""
    p = ctx.parameters
    s = np.asarray(sqrt_s, dtype=float) ** 2
    coupling = p["reggeon_y_pbarp_mb"] if antiproton else p["reggeon_y_pp_mb"]
    return p["pomeron_x_mb"] * s ** p["pomeron_epsilon"] + coupling * s ** -p["reggeon_eta"]


@observable("collider.total_cross_section")
def total_cross_section(inputs, ctx):
    if inputs["target"] != "p" or inputs["projectile"] not in ("p", "pbar"):
        raise Abstain("fitted for pp and pbar-p only")
    return {"sigma_tot_mb": total_cross_section_mb(inputs["sqrt_s_gev"], inputs["projectile"] == "pbar", ctx)}
