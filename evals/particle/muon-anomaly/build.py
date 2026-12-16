"""The muon's anomalous magnetic moment: one number, the 2025 world average.

Target and error are the line the PDG 2026 listing uses (Fermilab E989, all
runs, combined with Brookhaven E821).  Nothing is added to the error: unlike
the electron's anomaly, the measurement (1.2e-7 relative) is far coarser than
the fine-structure constant it needs (1e-10), so alpha is not an issue here.
"""
import yaml


def build(ctx):
    typed = yaml.safe_load(ctx.data("pdg-2026-typed/muon_listing.yaml").read_text(encoding="utf-8"))["values"]
    row = typed["muon_anomaly"]
    return {"cases": [{
        "id": "muon",
        "inputs": {"lepton": "mu"},
        "targets": {"anomaly": row["value"] * row["scale"]},
        "sigma": {"anomaly": row["error"] * row["scale"]},
        "meta": {"printed": f"{row['value']} +- {row['error']} (units 1e-10)", "page": row["page"], "where": row["where"]},
    }]}
