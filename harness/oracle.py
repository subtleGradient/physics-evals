"""Generate the oracle fixture's lookup tables from the evals' targets.

One file per eval under theories/_oracle/answers.d/, written atomically, so that
several people can run selftests at once without losing each other's answers.
"""
import json
import os
import tempfile

from . import evalspec, paths


def directory():
    return paths.THEORIES / "_oracle" / "answers.d"


def write_oracle(eval_ids=None):
    """(Re)write the tables of the given evals (default: all).  Returns the number of answers written."""
    directory().mkdir(parents=True, exist_ok=True)
    written = 0
    for eval_id in eval_ids or evalspec.discover():
        try:
            evaluation = evalspec.load(eval_id)
        except evalspec.DataMissing:
            continue
        table = {evalspec.question_key(evaluation.observable, case["inputs"], case["targets"]): evalspec.canonical(case["targets"])
                 for case in evaluation.cases}
        handle, temporary = tempfile.mkstemp(dir=directory(), suffix=".tmp")
        with os.fdopen(handle, "w") as stream:
            stream.write(json.dumps(table, sort_keys=True, separators=(",", ":")) + "\n")
        os.replace(temporary, directory() / (eval_id.replace("/", "__") + ".json"))
        written += len(table)
    return written
