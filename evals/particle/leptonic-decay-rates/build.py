"""Partial decay rates of the charged leptons into a lighter lepton and two neutrinos.

rate = branching fraction / mean life.  One case per decaying lepton: the muon
(one channel) and the tau (two channels sharing one lifetime, hence a 2x2
covariance).  The uncertainty of the parent mass, which is an input, is folded
into the target's covariance with the fifth-power scaling that any theory with a
dimensionful Fermi-type coupling has; it is negligible for the muon and a tenth
of the total for the tau.
"""
import numpy as np

MASS_EXPONENT = 5.0        # d ln(rate) / d ln(parent mass) assumed when folding in the mass error


def build(ctx):
    pdg = ctx.pack_module().pdg_summary(ctx)
    electron, muon, tau = pdg["electron_mass"], pdg["muon_mass"], pdg["tau_mass"]

    # Muon: the PDG lists mu -> e nu nubar as "~100%"; every other mode is below 1e-11 or is a radiative
    # version of the same decay, so the rate is the inverse mean life.
    life = pdg["muon_mean_life"]
    rate = 1.0 / life["value"]
    relative = np.hypot(life["error"] / life["value"], MASS_EXPONENT * muon["error"] / muon["value"])
    cases = [{
        "id": "muon",
        "inputs": {"parent_mass_mev": muon["value"], "daughter_mass_mev": [electron["value"]]},
        "targets": {"rate_per_s": [rate]},
        "sigma": {"rate_per_s": [rate * relative]},
        "meta": {"mean_life_s": life["value"], "role": "defines G_F in the Standard Model: a closure check for any theory that consumes G_F"},
    }]

    life = pdg["tau_mean_life"]
    fractions = [pdg["tau_to_e_nu_nu"], pdg["tau_to_mu_nu_nu"]]
    rates = np.array([fraction["value"] / life["value"] for fraction in fractions])
    own = np.array([fraction["error"] / fraction["value"] for fraction in fractions])
    common = np.hypot(life["error"] / life["value"], MASS_EXPONENT * tau["error"] / tau["value"])
    cov = np.outer(rates, rates) * common ** 2 + np.diag((rates * own) ** 2)
    cases.append({
        "id": "tau",
        "inputs": {"parent_mass_mev": tau["value"], "daughter_mass_mev": [electron["value"], muon["value"]]},
        "targets": {"rate_per_s": rates.tolist()},
        "cov": {"rate_per_s": cov.tolist()},
        "meta": {"mean_life_s": life["value"], "branching_fractions": [fraction["value"] for fraction in fractions],
                 "role": "prediction: the same coupling applied to a lepton 17 times heavier"},
    })
    # A lepton that does not exist, with the mass of the proton: any formula answers, a table cannot.
    probes = [{"inputs": {"parent_mass_mev": 938.272, "daughter_mass_mev": [electron["value"], muon["value"]]}, "n": {"rate_per_s": 2}}]
    return {"cases": cases, "probe_inputs": probes}
