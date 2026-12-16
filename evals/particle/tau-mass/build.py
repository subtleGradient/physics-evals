"""The mass of the tau lepton, given the masses of the electron and the muon (PDG 2025 summary values)."""

MEV_PER_GEV = 1000.0


def build(ctx):
    summary = ctx.pack_module().pdg_summary(ctx)
    tau, electron, muon = summary["tau_mass"], summary["electron_mass"], summary["muon_mass"]
    for value in (tau, electron, muon):
        assert value["unit"] == "MeV"
    return {"cases": [{
        "id": "tau",
        "inputs": {"particle": "tau", "electron_mass_mev": electron["value"], "muon_mass_mev": muon["value"]},
        "targets": {"mass_gev": tau["value"] / MEV_PER_GEV},
        "sigma": {"mass_gev": tau["error"] / MEV_PER_GEV},
        "meta": {"pdg": tau["display"] + " MeV", "electron": electron["display"] + " MeV", "muon": muon["display"] + " MeV"},
    }]}
