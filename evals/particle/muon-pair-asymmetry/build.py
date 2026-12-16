"""Forward-backward asymmetry of muon pairs at 189-207 GeV: OPAL 2004, the non-radiative sample (s'/s > 0.7225).

Read from the HEPData tables by column; nothing is typed.  One case: the seven
energies share the systematic error, taken as fully correlated.
"""
CUT = "> 0.7225"


def build(ctx):
    hepdata = ctx.pack_module("_hepdata_json")
    energies = hepdata.load(ctx.data("hepdata-lep2-muon-pairs/opal_2004_ins628491_table1_energies.json"))
    mean_energy = {row["x"][0]["value"]: float(row["y"][0]["value"]) for row in energies["values"]}
    table = hepdata.load(ctx.data("hepdata-lep2-muon-pairs/opal_2004_ins628491_table8_afb_mumu.json"))
    cuts = [entry["value"].replace("&gt;", ">") for entry in table["qualifiers"]["SPRIME/S"]]
    column = cuts.index(CUT)
    rows = hepdata.rows(table)
    cells = [cells[column] for _, cells in rows]
    return {"cases": [{
        "id": "opal-189-207",
        "inputs": {"sqrt_s_gev": [mean_energy[nominal] for nominal, _ in rows], "min_s_prime_over_s": float(CUT.split()[-1])},
        "targets": {"afb": [float(cell["value"]) for cell in cells]},
        "cov": {"afb": hepdata.covariance(cells, correlated=("sys",)).tolist()},
        "meta": {"nominal_energy_gev": [float(nominal) for nominal, _ in rows],
                 "errors": [hepdata.errors_of(cell) for cell in cells]},
    }]}
