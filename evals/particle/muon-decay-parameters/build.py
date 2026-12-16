"""Muon decay parameters: six numbers from the PDG 2026 muon listing, one case each.

Nothing is computed here beyond symmetrizing the one asymmetric error.
"""
import yaml

ROWS = [  # (output, key in muon_listing.yaml)
    ("rho", "michel_rho"),
    ("eta", "michel_eta"),
    ("delta", "michel_delta"),
    ("xi_times_polarization", "michel_xi_times_polarization"),
    ("xi_prime", "michel_xi_prime"),
    ("xi_double_prime", "michel_xi_double_prime"),
]


def build(ctx):
    typed = yaml.safe_load(ctx.data("pdg-2026-typed/muon_listing.yaml").read_text(encoding="utf-8"))["values"]
    cases = []
    for output, key in ROWS:
        row = typed[key]
        sigma = row["error"] if "error" in row else 0.5 * (row["error_plus"] + row["error_minus"])
        cases.append({
            "id": output,
            "inputs": {"parent": "mu", "daughter": "e"},
            "targets": {output: row["value"]},
            "sigma": {output: sigma},
            "meta": {"page": row["page"], "where": row["where"], "year": row["year"]},
        })
    # Off-grid question, asked and not scored: the same parameters for the tau decaying to a muon.
    probes = [{"inputs": {"parent": "tau", "daughter": "mu"}, "n": {output: 1}} for output, _ in ROWS]
    return {"cases": cases, "probe_inputs": probes}
