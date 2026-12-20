"""Binding scope: a theory is judged within the packs it claims, and cannot opt out of the hard evals in them.

The rules (docs/SCORING.md, 'Scope'):

claimed    the packs in the manifest's `scope:`, and every pack in which the row answers at least one counted eval.
           Answering an eval of a pack is covering that pack: a row cannot answer the easy evals of a pack and leave the
           hard ones as 'out of scope'.  This holds for every row, and is what makes `scope: []` with answers well defined.
states     every counted eval of a claimed pack is in exactly one state:
             firm    a firm pass of the strict test (PASS, not marginal)
             rest    answered, neither a firm pass nor a fail: a marginal pass, a tension, a partial answer, an error
             fail    excluded by the strict test (FAIL): the theory is wrong there
             todo    an abstention whose reason starts with 'todo:': an owned, acknowledged failure the theory plans to fix
             gap     any other abstention: an owned gap, counted like a fail on the strict side
             unrun   not answered for a reason outside the theory: the harness has no result for the pair, or an
                     engineering library is not installed on this machine
           A counted eval outside the claimed packs is 'out': neutral, it counts neither for nor against the row.
scores     pass share = firm / counted evals in scope; owned failures = fail + todo + gap; unfinished = todo + gap + unrun.
"""
from pathlib import Path

import yaml

from . import paths

TODO = "todo:"
UNRUN = ("library not installed",)
IN_SCOPE = ("firm", "rest", "fail", "todo", "gap", "unrun")


def is_todo(reason):
    return str(reason or "").strip().lower().startswith(TODO)


def is_unrun(reason):
    return str(reason or "").strip().lower().startswith(UNRUN)


def answers(verdict):
    """Does a verdict count as answering (and so as covering the eval's pack)?  An error is an attempt that broke."""
    return verdict is not None and verdict not in ("ABSTAIN",)


def cell_state(verdict, marginal, reason, in_scope):
    """The scope state of one counted eval for one row; verdict None means the harness has no result for the pair."""
    if not in_scope:
        return "out"
    if verdict is None:
        return "unrun"
    if verdict == "ABSTAIN":
        return "todo" if is_todo(reason) else "unrun" if is_unrun(reason) else "gap"
    if verdict == "PASS" and not marginal:
        return "firm"
    if verdict == "FAIL":
        return "fail"
    return "rest"


def claimed_packs(declared, verdicts, counted):
    """(claimed packs, packs claimed only by answering).  verdicts: {eval_id: verdict}; counted: the counted eval ids."""
    answered = {eval_id.split("/")[0] for eval_id in counted if answers(verdicts.get(eval_id))}
    declared = set(declared or [])
    return sorted(declared | answered), sorted(answered - declared)


def planned_by_pack(path=None):
    """{pack: number of placeholder evals} from evals/PLANNED.yaml ({id: <pack>/<name>, ...} entries, docs/TURN5-PART2.md).
    A missing or unreadable file is no placeholders; a list, or a mapping with the list under 'evals' or 'planned', is read."""
    path = Path(path) if path is not None else paths.EVALS / "PLANNED.yaml"
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return {}
    if isinstance(data, dict):
        data = data.get("evals", data.get("planned", []))
    counts = {}
    for entry in data if isinstance(data, list) else []:
        identifier = str(entry.get("id", "")) if isinstance(entry, dict) else ""
        if "/" in identifier:
            pack = identifier.split("/", 1)[0].strip()
            counts[pack] = counts.get(pack, 0) + 1
    return counts


def _empty():
    return {"evals": 0, "firm": 0, "own_firm": 0, "rest": 0, "fail": 0, "todo": 0, "gap": 0, "unrun": 0, "uncounted": 0, "planned": 0}


def row_scope(declared, cells, counted, uncounted=(), slots=(), planned=None, own=None):
    """The row's account within its own scope.

    cells      {eval_id: (verdict, marginal, reason)} of the row's results (any eval)
    counted    the counted eval ids of the board
    uncounted  the eval ids shown but not counted; slots: the eval ids waiting for their data (no result for anyone)
    planned    {pack: placeholders}; own(eval_id) -> bool: is a firm pass there the row's own (not imported, could have failed)

    Returns {declared, claimed, by_answer, packs: {pack: tally}, totals: tally, out: counted evals outside the scope,
    states: {eval_id: state} over the counted evals, pass_share, own_share, fail_share, owned_fail_share, unfinished_share}."""
    planned = planned or {}
    verdicts = {eval_id: cell[0] for eval_id, cell in cells.items()}
    claimed, by_answer = claimed_packs(declared, verdicts, counted)
    packs = {pack: _empty() for pack in claimed}
    states, out = {}, 0
    for eval_id in sorted(counted):
        pack = eval_id.split("/")[0]
        verdict, marginal, reason = cells.get(eval_id, (None, None, None))
        state = cell_state(verdict, marginal, reason, pack in packs)
        states[eval_id] = state
        if state == "out":
            out += 1
            continue
        tally = packs[pack]
        tally["evals"] += 1
        tally[state] += 1
        if state == "firm" and own is not None and own(eval_id):
            tally["own_firm"] += 1
    for eval_id in list(uncounted) + list(slots):
        pack = eval_id.split("/")[0]
        if pack in packs:
            packs[pack]["uncounted"] += 1
    for pack, count in planned.items():
        if pack in packs:
            packs[pack]["planned"] += int(count)
    totals = _empty()
    for tally in packs.values():
        for key in totals:
            totals[key] += tally[key]
    evals = totals["evals"]

    def share(count):
        return count / evals if evals else None

    return {"declared": sorted(set(declared or [])), "claimed": claimed, "by_answer": by_answer, "packs": packs, "totals": totals,
            "out": out, "states": states, "pass_share": share(totals["firm"]), "own_share": share(totals["own_firm"]),
            "fail_share": share(totals["fail"]), "owned_fail_share": share(totals["fail"] + totals["todo"] + totals["gap"]),
            "unfinished_share": share(totals["todo"] + totals["gap"] + totals["unrun"])}
