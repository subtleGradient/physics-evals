#!/usr/bin/env python3
"""Print the 'Last run' table of a part's README from the cells in results/.

    python3 theories/general-relativity/derivations/last_run_table.py <row> [<row> ...]

One script for every part of the status quo and for the fixture _patchwork (it lives here because the parts
share it; it reads nothing of general relativity).  For each pack: the closeness over the pack's counted evals
(matched bits over available bits, an unanswered eval counting as zero, as the board computes it), the number
of strict PASS verdicts among the counted evals, the strict verdicts over every eval of the pack, the same
closeness for theories/status-quo, and whether every answered cell of the row has the chi-squared of the status
quo's cell (which is what 'borrowed unchanged' must give).  A pack with fewer than three counted evals is a
preview and enters no mean (docs/SESSION3_CONVENTIONS.md).  Reads results/ as the last './pe run' left it;
it runs no theory.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from harness import evalspec  # noqa: E402

REFERENCE = "status-quo"


def cell(theory, eval_id):
    path = ROOT / "results" / theory / (eval_id.replace("/", "__") + ".json")
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def main(rows):
    evals = {}
    for eval_id in evalspec.discover():
        _, spec = evalspec.load_spec(eval_id)
        evals[eval_id] = spec.get("counts", True)
    available = {}
    for path in (ROOT / "results").glob("*/*.json"):
        if path.name == "_skeleton.json":
            continue
        try:
            score = json.loads(path.read_text(encoding="utf-8"))["score"]["all"]
        except (ValueError, KeyError):
            continue
        eval_id = path.stem.replace("__", "/", 1)
        if score.get("cases") and score.get("available_bits", 0) > 0:
            available[eval_id] = max(available.get(eval_id, 0.0), score["available_bits"])
    packs = sorted({eval_id.split("/")[0] for eval_id in evals})
    for row in rows:
        print(f"\n{row}\n")
        print("| pack | closeness | strict passes / counted evals | strict verdicts, every eval of the pack | status quo, closeness | answered cells equal to the status quo's |")
        print("|---|---|---|---|---|---|")
        means, reference_means, passes_total = [], [], 0
        for pack in packs:
            ids = [eval_id for eval_id in evals if eval_id.startswith(pack + "/")]
            counted = [eval_id for eval_id in ids if evals[eval_id]]
            total = sum(available.get(eval_id, 0.0) for eval_id in counted)
            matched = {row: 0.0, REFERENCE: 0.0}
            verdicts, passes, same, answered = {}, 0, 0, 0
            for eval_id in ids:
                own, reference = cell(row, eval_id), cell(REFERENCE, eval_id)
                verdict = own["score"]["all"]["verdict"] if own else "not run"
                scored = verdict in ("PASS", "PARTIAL", "TENSION", "FAIL")
                verdicts[verdict if scored else "unanswered"] = verdicts.get(verdict if scored else "unanswered", 0) + 1
                if scored:
                    answered += 1
                    if reference and abs(own["score"]["all"]["chi2"] - reference["score"]["all"]["chi2"]) <= 1e-9 * max(1.0, abs(reference["score"]["all"]["chi2"])):
                        same += 1
                if eval_id in counted:
                    if scored:
                        matched[row] += max(0.0, own["score"]["all"]["matched_bits"])
                        passes += verdict == "PASS"
                    if reference and reference["score"]["all"]["verdict"] in ("PASS", "PARTIAL", "TENSION", "FAIL"):
                        matched[REFERENCE] += max(0.0, reference["score"]["all"]["matched_bits"])
            preview = len(counted) < 3
            share = {name: (value / total if total else 0.0) for name, value in matched.items()}
            if not preview:
                means.append(share[row])
                reference_means.append(share[REFERENCE])
                passes_total += passes
            order = ["PASS", "PARTIAL", "TENSION", "FAIL", "unanswered"]
            listed = ", ".join(f"{verdicts[name]} {name}" for name in order if name in verdicts)
            closeness = "preview" if preview else f"{100 * share[row]:.1f}%"
            reference_closeness = "preview" if preview else f"{100 * share[REFERENCE]:.1f}%"
            print(f"| {pack} | {closeness} | {passes} / {len(counted)} | {listed} | {reference_closeness} | {same} of {answered} |")
        print(f"\nMean closeness over the {len(means)} counted packs: **{100 * sum(means) / len(means):.1f}%** "
              f"(status quo: {100 * sum(reference_means) / len(reference_means):.1f}%). "
              f"Strict passes on counted evals of counted packs: {passes_total}.")


if __name__ == "__main__":
    main(sys.argv[1:] or [Path(__file__).resolve().parents[1].name])
