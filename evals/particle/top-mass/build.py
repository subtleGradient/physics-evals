"""The mass of the top quark, from the PDG 2025 mass table."""

TOP_QUARK = 6            # Monte Carlo particle number
MEV_PER_GEV = 1000.0


def build(ctx):
    mass_mev, error_mev = ctx.pack_module().pdg_mass_table(ctx.data("pdg-2025/mass_width_2025.txt"))[TOP_QUARK]
    return {"cases": [{
        "id": "t",
        "inputs": {"particle": "t"},
        "targets": {"mass_gev": mass_mev / MEV_PER_GEV},
        "sigma": {"mass_gev": error_mev / MEV_PER_GEV},
        "meta": {"pdg": f"{mass_mev / MEV_PER_GEV:.2f}+-{error_mev / MEV_PER_GEV:.2f} GeV (direct measurements)"},
    }]}
