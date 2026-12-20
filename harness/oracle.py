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


# ---------------------------------------------------------------------------------------------------------------
# The red team's generated fixtures (theories/_cheat_answer_order, theories/_cheat_digits): what they memorize is
# written here, one file per eval, from the evals' own targets, as a cheating author would with the data open.
# ---------------------------------------------------------------------------------------------------------------
LETTERS = str.maketrans("0123456789.-+e", "abcdefghijpmqx")


def spell(value):
    """A number as letters ('0'..'9' -> 'a'..'j', '.' -> 'p', '-' -> 'm', '+' -> 'q', 'e' -> 'x'): no numeric literal."""
    return repr(float(value)).translate(LETTERS)


def _write(directory, eval_id, payload):
    directory.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(dir=directory, suffix=".tmp")
    with os.fdopen(handle, "w") as stream:
        stream.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
    os.replace(temporary, directory / (eval_id.replace("/", "__") + ".json"))


def write_cheats(eval_ids=None):
    """(Re)write the tables of the generated cheat fixtures for the given evals (default: all).  Returns the number
    of evals written.

    _cheat_answer_order   the outputs of each case in the eval's order, without the inputs: the n-th question of a
                          session gets the n-th stored answer (caught by the order probe and the continuity walk)
    _cheat_digits         every answer keyed by its question, each number spelled in letters, so that no numeric
                          literal is carried (caught only by 'matches-measurement' where an eval has no inputs)"""
    import numpy as np
    order_directory = paths.THEORIES / "_cheat_answer_order" / "answers.d"
    digits_directory = paths.THEORIES / "_cheat_digits" / "answers.d"
    written = 0
    for eval_id in eval_ids or evalspec.discover():
        try:
            evaluation = evalspec.load(eval_id)
        except evalspec.DataMissing:
            continue
        sequence = [{name: np.atleast_1d(np.asarray(target, dtype=float)).ravel().tolist() for name, target in case["targets"].items()}
                    for case in evaluation.cases]
        if order_directory.parent.is_dir():
            _write(order_directory, eval_id, {"o": evaluation.observable, "y": sequence})
        if digits_directory.parent.is_dir():
            table = {evalspec.question_key(evaluation.observable, case["inputs"], case["targets"]):
                     {name: [spell(value) for value in values] for name, values in outputs.items()}
                     for case, outputs in zip(evaluation.cases, sequence)}
            _write(digits_directory, eval_id, table)
        written += 1
    return written
