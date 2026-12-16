"""Two cases: the neutron skins of 208Pb (PREX-1 and PREX-2 combined) and 48Ca (CREX)."""
import math

import yaml

# Questions with no measured answer here (Z, N): asked, not scored.
OFF_GRID = [(8, 8), (20, 20), (28, 36), (40, 50), (50, 70), (50, 82), (79, 118), (92, 146)]


def build(ctx):
    table = yaml.safe_load(ctx.data("neutron-skins/prex_crex.yaml").read_text(encoding="utf-8"))
    lead, calcium = table["pb208"], table["ca48"]
    rows = [
        ("Pb208", lead, lead["sigma_fm"], "PREX-1 and PREX-2 combined, error as printed"),
        ("Ca48", calcium, math.hypot(calcium["sigma_exp_fm"], calcium["sigma_model_fm"]), "CREX, experimental and model errors in quadrature"),
    ]
    cases = [{
        "id": case_id,
        "inputs": {"Z": row["Z"], "N": row["N"]},
        "targets": {"neutron_skin_fm": row["neutron_skin_fm"]},
        "sigma": {"neutron_skin_fm": sigma},
        "meta": {"source": row["source"], "where": row["where"], "error": note},
    } for case_id, row, sigma, note in rows]
    probes = [{"inputs": {"Z": z, "N": n}, "n": {"neutron_skin_fm": 1}} for z, n in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
