"""One-photon exchange: parity is conserved and the angular distribution is symmetric."""
import math

from pe_theory import Abstain, observable

M2_TO_PB = 1e40          # 1 m^2 = 1e28 barn = 1e40 pb


@observable("collider.tau_polarisation")
def tau_polarisation(inputs, ctx):
    # e+ e- -> gamma* -> tau+ tau-: the vector coupling treats the two helicities alike,
    # so sigma(h = +1) = sigma(h = -1) in every angular bin.
    return {"polarisation": [0.0 for _ in inputs["cos_theta_lo"]]}


@observable("collider.lepton_pair_production")
def lepton_pair_production(inputs, ctx):
    """sigma = 4 pi alpha^2 / (3 s), d sigma / d cos(theta) ~ 1 + cos^2(theta): lowest order, no radiation,
    so the cut on the radiated energy does not enter."""
    if inputs["final_lepton"] not in ("mu", "tau"):
        raise Abstain("electron pairs also scatter by photon exchange in the t channel, which is not computed here")
    c = ctx.constants
    hbarc_gev_m = c["hbar"] * c["c"] / c["eV"] / 1e9
    sigma = [4 * math.pi * c["alpha"] ** 2 / (3 * float(e) ** 2) * hbarc_gev_m ** 2 * M2_TO_PB for e in inputs["sqrt_s_gev"]]
    return {"sigma_pb": sigma, "afb": [0.0 for _ in sigma]}
