"""The muon's anomalous magnetic moment: the experimental world average of 2025.

One case.  The target and its error are typed from the abstract of the Fermilab letter (data/muon-g2/typed.yaml,
with the string as printed).  The muon mass, an input, is read from the PDG database extract; its error (22 ppb)
moves no theory's answer by a thousandth of the experimental error and is not folded in.
"""
import yaml


def build(ctx):
    typed = yaml.safe_load(ctx.data("muon-g2/typed.yaml").read_text())["values"]
    measured = typed["world_average"]
    mass = ctx.pack_module().pdg_summary(ctx)["muon_mass"]
    return {"cases": [{
        "id": "muon",
        "inputs": {"lepton": "mu", "lepton_mass_mev": mass["value"]},
        "targets": {"anomaly": float(measured["value"])},
        "sigma": {"anomaly": float(measured["sigma"])},
        "meta": {"printed": measured["printed"][0], "source": typed and measured["where"],
                 "white_paper_2025_total": float(typed["sm_total_wp25"]["value"]),
                 "white_paper_2020_total": float(typed["sm_total_wp20"]["value"])},
    }]}
