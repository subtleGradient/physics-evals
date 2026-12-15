#!/usr/bin/env python3
"""Build the lookup theory: a table that has memorised the answers.

The lookup theory is a control.  It stands for any implementation that
reproduces results without deriving them.  This script asks the reference
theory (with its fitted parameters) every question every eval asks, and writes
the answers to theories/lookup/table.json keyed by a hash of the exact request.
The lookup theory then "predicts" by looking the request up.

It must pass on score wherever the reference passes.  It must also be caught:
by the unit-covariance and continuity probes (a rescaled or nudged request is
not in the table) and by its size (it needs about as many typed digits as the
data it reproduces).  'python3 -m pe check' verifies both.

    python3 tools/make_lookup.py [--reference standard] [--budget-kb 400]
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from pe import evals as evals_module, fit as fit_module          # noqa: E402
from pe.theory import Theory, TheoryDeclined, TheoryError         # noqa: E402


def request_key(capability, inputs):
    canonical = {k: np.asarray(v, dtype=float).tolist() for k, v in sorted(inputs.items())}
    return hashlib.sha1(json.dumps([capability, canonical], sort_keys=True).encode()).hexdigest()[:20]


class Recorder:
    """Stands in for the theory while an eval runs, and notes every top-level question."""

    def __init__(self, theory):
        self._theory, self.seen, self.per_object = theory, {}, False

    def __getattr__(self, name):
        return getattr(self._theory, name)

    def call(self, capability, inputs, extra_params=None):
        outputs = self._theory.call(capability, inputs, extra_params)
        if extra_params:
            self.per_object = True
        else:
            self.seen[request_key(capability, inputs)] = {
                "cap": capability, "out": {k: np.asarray(v, dtype=float).tolist() for k, v in outputs.items()}}
        return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--reference", default="standard")
    parser.add_argument("--budget-kb", type=float, default=400.0, help="largest table entry set kept per eval")
    args = parser.parse_args()
    evs = evals_module.load_all()
    table, kept, skipped = {}, [], []
    with Theory(ROOT / "theories" / args.reference) as theory:
        covered = [ev for ev in evs if all(theory.can(c) for c in ev.capabilities())]
        fit_module.fit(theory, covered)
        for ev in covered:
            recorder = Recorder(theory)
            try:
                ev.evaluate_theory(recorder, "all")
            except (TheoryDeclined, TheoryError):
                skipped.append((ev.id, "reference gave no answer"))
                continue
            size = len(json.dumps(recorder.seen)) / 1024.0
            if recorder.per_object:
                skipped.append((ev.id, "needs per-object parameters"))
            elif size > args.budget_kb:
                skipped.append((ev.id, f"{size:.0f} kB of answers"))
            else:
                table.update(recorder.seen)
                kept.append(ev.id)
    out = ROOT / "theories" / "lookup" / "table.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"capabilities": sorted({v["cap"] for v in table.values()}),
                               "answers": {k: v["out"] for k, v in table.items()}},
                              separators=(",", ":")) + "\n", encoding="utf-8")
    print(f"memorised {len(table)} answers for {len(kept)} evals ({out.stat().st_size / 1024:.0f} kB)")
    for eval_id, why in skipped:
        print(f"  not memorised: {eval_id} ({why})")


if __name__ == "__main__":
    main()
