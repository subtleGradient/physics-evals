"""Which lines of a theory's code ran for which sector of physics, and how much of the running code is borrowed.

The Python SDK can record, for one question per eval, which lines of the theory's files ran (own files and
borrowed ones; see sdk/python/pe_theory.py, _traced).  From those traces, over the counted evals on which a theory
passes or is in tension (code that ran for a failing answer is not evidence of anything):

lines shared between sectors   the share of its executed code (by size of the stripped source lines) that ran for
                               two or more SECTORS.  Packs of one sector (gravity and dynamics, say) running the
                               same lines is not unification; atoms and cosmology running the same lines would be.
imported share                 the share of its executed code that sits in files borrowed from other theories
                               (borrowed_share), plus the share that sits in its own files but ran for no answer of
                               its own: only for answers declared to be another row's physics or law, or identical to
                               another row's (retyped_share).  Typing a published result again does not lower it.

Read these as what they are: a description of the implementation, reported by the SDK running inside the theory's
own process.  They are not a measure of the idea.  A helper function that every module calls raises the shared
share; formulas kept as data and run by one interpreter would look wholly shared.  A theory that installs its own
tracer, or does not use the stock SDK loop, or is written in another language, is not traced and shows no number.
"""
from pathlib import Path

from . import metadata, paths

# Packs that are one area of physics for this purpose.
SECTORS = {
    "gravity": "gravitation", "dynamics": "gravitation", "lorentz": "gravitation", "mechanics": "gravitation",
    "cosmology": "cosmos", "galaxies": "cosmos",
    "quantum": "quantum", "atomic": "quantum",
    "electromagnetism": "electromagnetism", "devices": "electromagnetism",
    "nuclear": "nuclear and particle", "particle": "nuclear and particle",
    "matter": "matter and heat", "thermal": "matter and heat",
}
UNTRUSTED = ("settrace", "setprofile", "_traced", '"trace"', "'trace'", "sys.stdin")


def sector_of(eval_id):
    pack = eval_id.split("/")[0]
    return SECTORS.get(pack, pack)


def trusted(manifest):
    """False if any of the theory's own run-time files could produce or alter the trace it reports.

    Only a row started as 'python3 main.py' on the stock SDK loop is traced at all; the word list below is a
    first filter and can be evaded (setattr with a split name), which is why a trace is never allowed to grant
    anything: see own_code in harness/scoreboard.py and the consistency test in measure()."""
    command = manifest.get("command") or []
    command = command if isinstance(command, list) else str(command).split()
    if not command or not Path(str(command[0])).name.startswith("python"):
        return False
    try:
        for path, _ in metadata.runtime_files(manifest):
            if path.suffix == ".py":
                text = path.read_text(encoding="utf-8", errors="replace")
                if any(marker in text for marker in UNTRUSTED):
                    return False
    except OSError:
        return False
    return True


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
    return len(lines[number - 1].split("#", 1)[0].strip())


def measure(manifest, results, counted, own_cells=None):
    """{"sectors", "executed_bytes", "shared_bytes", "shared_core", "imported_share"} for one theory, or None.

    own_cells: {(theory, eval): bool}.  A line counts as shared between sectors only if it ran for answers that are
    the row's own in each of them; lines that ran for a borrowed answer, or for an answer identical to another
    row's, show that two sectors were reached, not that one idea reached them."""
    if not trusted(manifest):
        return None
    name = manifest["name"]
    by_sector, own_sector, dynamic = {}, {}, False
    declared_borrowed, borrowed_seen = 0, False
    for eval_id in counted:
        cell = results.get((name, eval_id))
        if not cell or cell["score"]["all"]["verdict"] not in ("PASS", "TENSION"):
            continue
        trace = (cell.get("probes") or {}).get("trace")
        if not isinstance(trace, dict):
            continue
        if any(label.startswith("dynamic:") and not label.startswith("dynamic:<frozen") for label in trace):
            dynamic = True                                      # code compiled from strings ran: lines say nothing
        # A cell declared borrowed whose trace shows no borrowed line: noted, and judged over the whole row below.
        # (One question per eval is traced; on an eval where one case is borrowed and another is the row's own, the
        # traced case may honestly show no borrowed line.)
        if any(flag.startswith("borrows:") for flag in cell.get("flags", [])):
            declared_borrowed += 1
            borrowed_seen = borrowed_seen or any(label.startswith("borrowed:") for label in trace)
        trace = {label: numbers for label, numbers in trace.items() if not label.startswith("dynamic:")}
        lines = by_sector.setdefault(sector_of(eval_id), set())
        own_here = own_sector.setdefault(sector_of(eval_id), set())
        for label, numbers in trace.items():
            lines.update((label, int(number)) for number in numbers)
            if own_cells is None or own_cells.get((name, eval_id)):
                own_here.update((label, int(number)) for number in numbers)
    if not by_sector:
        return None
    if declared_borrowed and not borrowed_seen:
        return None             # cells are declared borrowed and no trace of the row shows a borrowed line: not believed
    cache, served, own_served = {}, {}, {}
    for lines in by_sector.values():
        for line in lines:
            served[line] = served.get(line, 0) + 1
    for lines in own_sector.values():
        for line in lines:
            own_served[line] = own_served.get(line, 0) + 1
    total = shared = borrowed = retyped = 0
    for (label, number), sectors_served in served.items():
        weight = _weight(cache, manifest["directory"], label, number)
        total += weight
        lent = label.startswith("borrowed:")
        shared += weight if own_served.get((label, number), 0) >= 2 and not lent else 0
        borrowed += weight if lent else 0
        # A line in the row's own files that ran for no answer of the row's own: it ran only for answers the manifest
        # declares to be another row's physics or law, or that are identical to another row's.  Typing a published
        # calculation again moves it from a borrowed file to an own file and imports exactly as much.
        retyped += weight if not lent and own_cells is not None and own_served.get((label, number), 0) == 0 else 0
    if total == 0:
        return None
    return {"sectors": sorted(by_sector), "executed_bytes": total, "shared_bytes": shared,
            "shared_core": (shared / total) if len(by_sector) >= 2 and not dynamic else None, "dynamic_code": dynamic,
            "borrowed_share": borrowed / total, "retyped_share": retyped / total,
            "imported_share": (borrowed + retyped) / total}


def cell_imported_share(manifest, cell, cache=None):
    """Share of the code that ran for one cell that sits in borrowed files; None if the cell was not traced."""
    trace = (cell.get("probes") or {}).get("trace")
    if not isinstance(trace, dict) or not trace:
        return None
    cache = {} if cache is None else cache
    total = imported = 0
    for label, numbers in trace.items():
        if label.startswith("dynamic:"):
            continue
        for number in numbers:
            weight = _weight(cache, manifest["directory"], label, int(number))
            total += weight
            imported += weight if label.startswith("borrowed:") else 0
    return (imported / total) if total else None
