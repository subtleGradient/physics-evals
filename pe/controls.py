"""The controls that keep the suite honest.

1. The noise theory fails every eval.  An eval that random numbers of the right
   shape can pass is not a test.
2. Every eval that names a reference theory is passed by it.  An eval nothing
   can pass is not a test either (evals with 'reference: null' are declared
   open problems and are exempt).
3. The lookup theory, which has memorised the answers, passes on score and is
   caught by the probes and by its size.  The lookup-smart theory, a careful
   table built to pass every probe, passes on score and is caught by its size
   alone: more typed digits than the reference by orders of magnitude, and
   fewer bits explained per bit.
4. No other theory trips an integrity probe.
"""
from __future__ import annotations

import json

from scipy import stats

from . import report
from .run import RESULTS


def check(results=None):
    if results is None:
        results = json.loads((RESULTS / "latest.json").read_text(encoding="utf-8"))
    problems = []
    rows = {r["label"]: r for r in report.summarise(results)}
    theories = results["theories"]
    if not results.get("evals"):
        return ["no evals were run"]
    for required in ("noise", "lookup", "lookup-smart", "standard"):
        if required not in rows:
            problems.append(f"the {required} theory is missing from the results; the controls cannot be checked")
    for eval_id, e in results["evals"].items():
        noise = theories.get("noise", {}).get("results", {}).get(eval_id)
        if noise is None or noise["status"] == "declined":
            problems.append(f"{eval_id}: the noise theory gave no answer (is its capability in the catalogue with a noise range?)")
        elif noise["status"] != "fail":
            problems.append(f"{eval_id}: the noise theory does not fail (status {noise['status']})")
        seeds = results.get("noise", {}).get(eval_id)
        if seeds and not e.get("weak"):
            # would the luckiest of the noise draws have passed?
            if stats.chi2.sf(e["n"] * seeds["min"] ** 2, max(e["n"], 1)) >= e.get("pass_p", 1.0e-3):
                problems.append(f"{eval_id}: one of {seeds['seeds']} noise draws passes (rms distance "
                                f"{seeds['min']:.2f}); the eval is too easy (or declare it 'weak: true')")
        reference = e.get("reference")
        if reference:
            got = theories.get(reference, {}).get("results", {}).get(eval_id, {"status": "missing"})
            if got["status"] != "pass":
                problems.append(f"{eval_id}: reference theory {reference} does not pass (status {got['status']}, "
                                f"p={got.get('p')})")
    reference_rows = rows.get("standard")
    for name in ("lookup", "lookup-smart"):
        table = rows.get(name)
        if not table:
            continue
        if table["counts"]["pass"] == 0:
            problems.append(f"{name}: the memorised table passes nothing (regenerate it: tools/make_lookup*.py)")
        if reference_rows and table["counts"]["pass"] < 0.5 * reference_rows["counts"]["pass"]:
            problems.append(f"{name}: the memorised table passes {table['counts']['pass']} evals against the "
                            f"reference's {reference_rows['counts']['pass']}; regenerate it (tools/make_lookup*.py)")
        if reference_rows:
            for eval_id, cell in table["cells"].items():
                reference_cell = reference_rows["cells"][eval_id]
                # a pass within the reference's own parameter uncertainty is not a pass for its
                # table, which has the central values and no parameters
                if cell["status"] in ("fail", "error") and reference_cell["status"] == "pass"                         and not reference_cell.get("via_slack"):
                    problems.append(f"{name}: fails {eval_id}, which the reference passes; the table is stale")
        tripped = [k for k, ok in table["probes"].items() if ok is False]
        if name == "lookup" and not tripped:
            problems.append("lookup: no integrity probe caught the plain memorised table")
        if name == "lookup-smart":
            for probe_name, ok in table["probes"].items():
                if ok is not True:
                    problems.append(f"lookup-smart: the careful table must pass every probe and '{probe_name}' "
                                    f"{'failed' if ok is False else 'did not run'} "
                                    f"({table['probe_detail'].get('failures', [])[:3]}); regenerate it "
                                    "(tools/make_lookup_smart.py)")
        if table["compression"] is None or table["compression"] >= 1.0:
            problems.append(f"{name}: the memorised table compresses the data; the description-length column is broken")
        if reference_rows and table["compression"] is not None and reference_rows["compression"] is not None \
                and table["compression"] >= reference_rows["compression"]:
            problems.append(f"{name}: bits explained per bit ({table['compression']:.3f}) is not below the "
                            f"reference's ({reference_rows['compression']:.3f}); the column does not separate "
                            "a table from a derivation")
        if reference_rows and table["typed_digits"] <= 10 * max(reference_rows["typed_digits"], 1):
            problems.append(f"{name}: typed digits ({table['typed_digits']}) do not stand out against the "
                            f"reference ({reference_rows['typed_digits']}); the size columns are not catching it")
    for label, row in rows.items():
        if label in ("noise", "lookup", "lookup-smart"):     # the named controls, not whatever says 'control'
            continue
        for name, ok in row["probes"].items():
            if ok is False:
                problems.append(f"{label}: integrity probe '{name}' failed "
                                f"({row['probe_detail'].get('failures', [])[:3]}); repeat with "
                                f"PE_PROBE_SEED={theories.get(label, {}).get('probe_seed')}")
        if row["sandboxed"] is False:
            problems.append(f"{label}: ran without the sandbox")
        elif row.get("sandbox") not in (None, "bubblewrap") or row.get("sandbox_leaks"):
            problems.append(f"{label}: ran under the weaker sandbox ({row.get('sandbox')}; "
                            f"canary: {row.get('sandbox_leaks')})")
    return problems
