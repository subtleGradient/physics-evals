"""The mass of one particle, from the PDG 2025 summary value."""


def build(ctx):
    value = ctx.pack_module().pdg_summary(ctx)["higgs_mass"]
    return {"cases": [{
        "id": "H",
        "inputs": {"particle": "H"},
        "targets": {"mass_gev": value["value"]},
        "sigma": {"mass_gev": value["error"]},
        "meta": {"pdg": value["display"], "note": value["note"]},
    }]}
