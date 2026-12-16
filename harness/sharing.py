"""How much of a theory's working code is shared between packs, and how much of it is another theory's.

The Python SDK can record, for one question per eval, which lines of the theory's files ran (own files and
borrowed ones; see sdk/python/pe_theory.py, _traced).  From those traces, over the counted evals a theory answers:

shared core     the share of its executed code (by size of the stripped source lines) that ran for two or more
                packs.  A union of sector theories shares nothing: each pack runs its own lines.  A theory in which
                one mechanism serves several areas of physics runs the same lines for all of them.
imported share  the share of its executed code that sits in files borrowed from other theories.

Both are measurements of the implementation, not of the idea, and both can be fooled: formulas stored as data and
run by one interpreter would look shared (the strings are charged as knob bits instead; see redteam/).  A theory in
another language than Python is not traced and shows no number.
"""
from pathlib import Path

from . import paths


def _weight(cache, root, label, number):
    """Size of one executed source line, comments and blank space not counted; 0 if the file is not there."""
    if label not in cache:
        kind, _, relative = label.partition(":")
        base = Path(root) if kind == "own" else paths.THEORIES
        try:
            cache[label] = (base / relative).read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            cache[label] = []
    lines = cache[label]
    if not 1 <= number <= len(lines):
        return 0
    text = lines[number - 1].split("#", 1)[0].strip()
    return len(text)


def measure(manifest, results, counted):
    """{"packs", "executed_bytes", "shared_core", "imported_share"} for one theory, or None if nothing was traced."""
    name = manifest["name"]
    by_pack = {}
    for eval_id in counted:
        cell = results.get((name, eval_id))
        if not cell or cell["score"]["all"]["verdict"] in ("ABSTAIN", "ERROR"):
            continue
        trace = (cell.get("probes") or {}).get("trace")
        if not isinstance(trace, dict):
            continue
        lines = by_pack.setdefault(eval_id.split("/")[0], set())
        for label, numbers in trace.items():
            lines.update((label, int(number)) for number in numbers)
    if not by_pack:
        return None
    cache, served = {}, {}
    for lines in by_pack.values():
        for line in lines:
            served[line] = served.get(line, 0) + 1
    total = shared = imported = 0
    for (label, number), packs_served in served.items():
        weight = _weight(cache, manifest["directory"], label, number)
        total += weight
        shared += weight if packs_served >= 2 else 0
        imported += weight if label.startswith("borrowed:") else 0
    if total == 0:
        return None
    return {"packs": len(by_pack), "executed_bytes": total,
            "shared_core": (shared / total) if len(by_pack) >= 2 else None,
            "imported_share": imported / total}


def cell_imported_share(manifest, cell, cache=None):
    """Share of the code that ran for one cell that sits in borrowed files; None if the cell was not traced."""
    trace = (cell.get("probes") or {}).get("trace")
    if not isinstance(trace, dict) or not trace:
        return None
    cache = {} if cache is None else cache
    total = imported = 0
    for label, numbers in trace.items():
        for number in numbers:
            weight = _weight(cache, manifest["directory"], label, int(number))
            total += weight
            imported += weight if label.startswith("borrowed:") else 0
    return (imported / total) if total else None

