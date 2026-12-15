"""Generate the oracle fixture's lookup table from the evals' targets."""
import json

from . import evalspec, paths


def write_oracle(eval_ids=None, merge=False):
    path = paths.THEORIES / "_oracle" / "answers.json"
    table = json.loads(path.read_text()) if merge and path.exists() else {}
    for eval_id in eval_ids or evalspec.discover():
        try:
            evaluation = evalspec.load(eval_id)
        except evalspec.DataMissing:
            continue
        for case in evaluation.cases:
            key = evalspec.question_key(evaluation.observable, case["inputs"], case["targets"])
            table[key] = evalspec.canonical(case["targets"])
    path.write_text(json.dumps(table, sort_keys=True, separators=(",", ":")) + "\n")
    return len(table)
