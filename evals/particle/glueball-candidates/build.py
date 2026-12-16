"""Glueball candidates: one case per J^PC, target = midpoint of the named candidates, sigma = their spread.

Not a measurement of a glueball mass (eval.yaml: counts: false).  The error of
the midpoint is the two mass errors (each the mean of its two sides) in
quadrature, divided by two; it is combined with half the separation.
"""
import math

import yaml


def build(ctx):
    typed = yaml.safe_load(ctx.data("pdg-2026-typed/glueball_candidates.yaml").read_text(encoding="utf-8"))["candidates"]
    cases = []
    for name, block in typed.items():
        states = sorted(block["states"], key=lambda state: state["mass_mev"])
        low, high = states[0], states[-1]
        midpoint = 0.5 * (low["mass_mev"] + high["mass_mev"])
        half_separation = 0.5 * (high["mass_mev"] - low["mass_mev"])
        errors = [0.5 * (state["error_plus"] + state["error_minus"]) for state in (low, high)]
        cases.append({
            "id": name,
            "inputs": {"spin": block["spin"], "parity": block["parity"], "charge_parity": block["charge_parity"], "isospin": 0},
            "targets": {"mass_mev": midpoint},
            "sigma": {"mass_mev": math.hypot(half_separation, 0.5 * math.hypot(*errors))},
            "meta": {"candidates": {state["name"]: state["mass_mev"] for state in states}, "half_separation_mev": half_separation},
        })
    probes = [{"inputs": {"spin": 1, "parity": 1, "charge_parity": -1, "isospin": 0}, "n": {"mass_mev": 1}},
              {"inputs": {"spin": 2, "parity": -1, "charge_parity": 1, "isospin": 0}, "n": {"mass_mev": 1}}]
    return {"cases": cases, "probe_inputs": probes}
