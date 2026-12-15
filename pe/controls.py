"""The controls that keep the suite honest.

1. The noise theory fails every eval.  An eval that random numbers of the right
   shape can pass is not a test.
2. Every eval that names a reference theory is passed by it.  An eval nothing
   can pass is not a test either (evals with 'reference: null' are declared
   open problems and are exempt).
3. The lookup theory, which has memorised the answers, passes on score and is
   caught by the integrity columns.  If it were not caught, neither would a
   subtler table be.
4. No other theory trips an integrity probe.
"""
from __future__ import annotations

import json

from . import report
from .run import RESULTS


def check(results=None):
    if results is None:
        results = json.loads((RESULTS / "latest.json").read_text(encoding="utf-8"))
    problems = []
    rows = {r["label"]: r for r in report.summarise(results)}
    theories = results["theories"]
    for eval_id, e in results["evals"].items():
        noise = theories.get("noise", {}).get("results", {}).get(eval_id)
        if noise is None or noise["status"] == "declined":
            problems.append(f"{eval_id}: the noise theory gave no answer (is its capability in the catalogue with a noise range?)")
        elif noise["status"] != "fail":
            problems.append(f"{eval_id}: the noise theory does not fail (status {noise['status']})")
        seeds = results.get("noise", {}).get(eval_id)
        if seeds and seeds["min"] <= 1.5:
            problems.append(f"{eval_id}: a noise draw came within 1.5 sigma rms of the data; the eval is too easy")
        reference = e.get("reference")
        if reference:
            got = theories.get(reference, {}).get("results", {}).get(eval_id, {"status": "missing"})
            if got["status"] != "pass":
                problems.append(f"{eval_id}: reference theory {reference} does not pass (status {got['status']}, "
                                f"p={got.get('p')})")
    lookup = rows.get("lookup")
    if lookup:
        if lookup["counts"]["fail"] or lookup["counts"]["error"]:
            problems.append("lookup: the memorised table should reproduce every eval it covers")
        tripped = [k for k, ok in lookup["probes"].items() if ok is False]
        if not tripped:
            problems.append("lookup: no integrity probe caught the memorised table")
        if lookup["compression"] is not None and lookup["compression"] >= 1.0:
            problems.append("lookup: the memorised table compresses the data; description-length metric is broken")
    for label, row in rows.items():
        if row["kind"] == "control":
            continue
        for name, ok in row["probes"].items():
            if ok is False:
                problems.append(f"{label}: integrity probe '{name}' failed "
                                f"({row['probe_detail'].get('failures', [])[:3]})")
        if row["sandboxed"] is False:
            problems.append(f"{label}: ran without the sandbox")
    return problems
