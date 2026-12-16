"""Thirteen cases: the fine-structure intervals of the p and d doublets of neutral sodium (NIST ASD 5.12, Na I).

A view of atomic/sodium-term-values: the same rows of the same table, taken as differences.  A case is a
term n l whose two levels j = l + 1/2 and j = l - 1/2 are both tabulated without brackets and with
different energies.  The target is E(j = l + 1/2) - E(j = l - 1/2): positive for a regular doublet (3p: 2.13
meV, the splitting of the D lines), negative for an inverted one (every d term of sodium).

Sigma: the table's uncertainties of the two levels in quadrature (they are probably correlated, and the
true error of an interval smaller; see eval.yaml).
"""
import importlib.util
import math
from pathlib import Path

L_LETTERS = "spdfgh"


def _term_values_build():
    path = Path(__file__).resolve().parent.parent / "sodium-term-values" / "build.py"
    spec = importlib.util.spec_from_file_location("pe_sodium_term_values_build", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def build(ctx):
    source = _term_values_build()
    _, _, levels = source.valence_levels(ctx)
    mass = source.nuclear_mass_u(ctx)
    resolved = {}
    for level in levels:
        if level["measured"] and len(level["j"]) == 1 and level["l"] > 0:
            resolved.setdefault((level["l"], level["n"]), {})[level["j"][0]] = level
    cases = []
    for (l, n), pair in sorted(resolved.items()):
        if len(pair) != 2:
            continue
        upper, lower = pair[l + 0.5], pair[l - 0.5]
        inputs = source.inputs_of(upper, mass)
        del inputs["j"]
        cases.append({
            "id": f"{n}{L_LETTERS[l]}",
            "inputs": inputs,
            "targets": {"interval_ev": upper["level_ev"] - lower["level_ev"]},
            "sigma": {"interval_ev": math.hypot(upper["unc_ev"], lower["unc_ev"])},
            "meta": {"levels_ev": [lower["level_ev"], upper["level_ev"]]},
        })
    probes = [{"inputs": {**cases[0]["inputs"], "n": float(n), "l": float(l)}} for n, l in ((9, 1), (12, 1), (7, 2), (4, 3))]
    return {"cases": cases, "probe_inputs": probes}
