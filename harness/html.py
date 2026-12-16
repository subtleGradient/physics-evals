"""The double-clickable board:  ./pe report  ->  index.html in the repository root.

One self-contained file (inline CSS, inline SVG, a little optional script; nothing is fetched), built from the
same dictionary as scoreboard/scoreboard.json.  It is readable with scripting off: the tables and the pictures
are static, the switches ('headline theories only', 'counted evals only', 'group by era') are CSS checkboxes,
and script only adds sorting and a column highlight.  A cell a theory does not answer is drawn dark and hatched
and says OUT OF SCOPE, so that a blank can never be read as 'nothing wrong here'.

What the page must never do (journal/0007, the two cold reads): let a borrowed score be the legible point of a
chart, order rows so that position flatters the rows built here, or use a word it has not defined.
"""
import glob
import html as html_module
import json
import math
import os
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone

from . import paths

INDEX = paths.ROOT / "index.html"
KIND_ORDER = ["status-quo", "status-quo-part", "continuum", "alternative", "historical", "engineering", "fixture"]
KIND_COLOUR = {"status-quo": "#111111", "status-quo-part": "#5d6f94", "continuum": "#d9661f", "alternative": "#1f77b4", "historical": "#8a5fb5",
               "engineering": "#0f8b8d", "fixture": "#8c8c8c"}
# The short list behind the 'headline theories only' switch (names that do not exist are skipped).
HEADLINE = ["status-quo", "general-relativity", "lambda-cdm", "standard-model", "string-theory", "loop-quantum-gravity", "asymptotic-safety",
            "w0wa-cdm", "mond", "fluid4d", "asymmetric-tensor", "asymmetric-tensor-fork", "newton", "_patchwork", "_noise", "_oracle"]
# The rows this repository was built around: never folded away in a table, named on the chart wherever they fall, and on the
# full board their columns stand right after the parts of the status quo.
FEATURED = ["fluid4d", "asymmetric-tensor-fork", "asymmetric-tensor"]
NOTHING = "_nothing_happens"                                        # the fixture that answers zero to every question
HEAT = ["#b2182b", "#f4a582", "#fddbc7", "#d9f0d3", "#5aae61", "#1b7837"]
# class, word on the legend, explanation
VERDICTS = [("p", "PASS", "firm pass of the strict test"),
            ("m", "pass?", "marginal pass: the held-out cases or the bootstrap disagree; not counted as a pass"),
            ("t", "tension", "between the pass and the fail band (3 to 5 sigma by default)"),
            ("f", "FAIL", "excluded by the strict test"),
            ("r", "partial", "answered only part of the cases"),
            ("e", "error", "malformed, late or circular answer"),
            ("o", "out of scope", "the theory gives no answer here; scored as zero")]
# The sign printed large in a cell of the full board: the verdict, as the colour shows it.
SIGN = {"p": "✓", "m": "✓?", "t": "~", "f": "✗", "r": "…", "e": "err", "u": "?", "o": "–"}
CLASS_WORD = {"p": "PASS", "m": "PASS (marginal, not counted as a pass)", "t": "TENSION", "f": "FAIL", "r": "PARTIAL", "e": "ERROR",
              "o": "OUT OF SCOPE", "u": "UNSCORED"}
# The ages of discovery (docs/SESSION3_CONVENTIONS.md): key, short tag, years, what was decided then.
ERAS = [("newton", "NEW", "to 1800", "mechanics and gravitation"),
        ("electric", "ELE", "1800–1895", "electricity, magnetism, light and heat"),
        ("einstein", "EIN", "1895–1930", "relativity and the quantum"),
        ("nuclear", "NUC", "1930–1975", "nuclei, particles and the first devices"),
        ("modern", "MOD", "1975 on", "precision tests, colliders and cosmology")]
ERA_COLOUR = {"newton": ("#e3e8f1", "#222"), "electric": ("#bccae2", "#111"), "einstein": ("#8fa6cf", "#111"), "nuclear": ("#5f7db3", "#fff"),
              "modern": ("#33415c", "#fff"), "untagged": ("#ddd", "#555")}
# Areas of physics (harness/sharing.py is the authority; this copy is used for a board that does not say) and their order on the page.
SECTOR_ORDER = ["gravitation", "cosmos", "quantum", "electromagnetism", "nuclear and particle", "matter and heat"]
try:
    from .sharing import SECTORS
except Exception:                                                   # the page must still be drawn
    SECTORS = {"gravity": "gravitation", "dynamics": "gravitation", "lorentz": "gravitation", "mechanics": "gravitation",
               "cosmology": "cosmos", "galaxies": "cosmos", "quantum": "quantum", "atomic": "quantum",
               "electromagnetism": "electromagnetism", "devices": "electromagnetism", "nuclear": "nuclear and particle",
               "particle": "nuclear and particle", "matter": "matter and heat", "thermal": "matter and heat"}
# What a theory says where no eval here decides (theory.yaml, 'stances'): key, column heading.
STANCES = [("faster_than_light_signals", "faster-than-light signals"), ("spacetime_dimensions", "spacetime dimensions"),
           ("entanglement", "entanglement"), ("determinism", "determinism"), ("dark_matter", "dark matter"),
           ("singularities", "singularities"), ("quantum_gravity", "quantum gravity")]
# Flags that put a firm pass in the '+S' part: the author of the eval knew this answer when adding it.
KNOWN_ANSWER = ("selected",)
# The glossary line for that part, and the two sentences the page repeats where the thing they explain is first seen.
KNOWN_WORDS = ("known beforehand: a pass on a question that was added by someone who already knew this theory&#39;s answer to it; "
               "shown, never counted")
CLOSENESS_WORDS = ("Closeness: how much of the measured precision an answer reproduces, from 0 to 100%. Below zero: the answer is further off than a "
                   "random draw. It is not the verdict: an answer can be 98% close and still fail, when the measurement is more precise than the answer.")
PARTS_WORDS = ("A part is the status quo restricted to one of the theories it is made of; its answers are the status quo&#39;s by "
               "construction, so they are drawn hollow and counted in full.")
# What a firm pass can count as (cell['counts_as']); the first two are the row's own.
PASS_KINDS = ("own", "known", "constant", "lookup", "identical", "borrowed")
CONSTANT_WORDS = ("A firm pass by a constant answer (no effect, zero) is counted apart: many questions are null tests, and a row that says "
                  "“nothing happens” to everything passes them.")
# Flags of an answer that does not respond to any change of the question: a constant that nothing probes.
UNPROBED = ("insensitive", "asserted-null")
UNPROBED_WORDS = ("A pass whose answer is a constant that does not respond to any change of the question is counted apart, for every row alike, "
                  "because the harness cannot tell a derived constant from a typed one.")
# Shown on a cell with the same mark: the answer was changed after its score had been seen.
MARKED = ("selected", "changed-after-data")
BORING_MINIMUM = 5                                                  # counted answers needed to be a candidate for 'most boring'
STANCE_LENGTH = 60                                                  # a stance longer than this is cut in its cell; the whole is under the table


def _num(value):
    """A finite float, or None."""
    if value is None or isinstance(value, bool):
        return None
    try:
        value = float(value)
    except (TypeError, ValueError):
        return None
    return value if math.isfinite(value) else None


def _int(value):
    value = _num(value)
    return 0 if value is None else int(round(value))


def _esc(text):
    return html_module.escape(str(text), quote=True)


def _kind(row):
    return row.get("kind") if row.get("kind") in KIND_ORDER else "alternative"


def _told(row):
    return (_num(row.get("knob_bits")) or 0.0) + (_num(row.get("runtime_fit_bits")) or 0.0)


def _length(row):
    """Description length in bits: compressed executable code, own and borrowed in full, plus parameters and numbers fitted at run
    time.  A board written before the field existed falls back on the bits told."""
    value = _num(row.get("description_bits"))
    return value if value is not None and value > 0 else _told(row)


def _breadth(row):
    """The headline closeness: the mean over sectors (each area of physics one vote), or over packs on a board that has no sectors."""
    for key in ("sector_mean", "sector_breadth", "breadth"):
        value = _num(row.get(key))
        if value is not None:
            return max(0.0, value)
    return 0.0


def _firm(cell):
    return bool(cell) and cell.get("verdict") == "PASS" and not cell.get("marginal")


def _answered(cell):
    return bool(cell) and cell.get("verdict") in ("PASS", "PARTIAL", "TENSION", "FAIL")


def _known(cell):
    return any(flag in KNOWN_ANSWER for flag in (cell.get("flags") or []))


def _unprobed(cell):
    """Is the answer a constant that no probe moved (flags 'insensitive', 'asserted-null')?  Such a pass is counted apart, for
    every row alike: a number assembled in the code passes such a question as well as a derivation does."""
    return any(flag in UNPROBED for flag in (cell.get("flags") or []))


def _own(cell):
    """Is the answer the work of the row's own code?  The board says ('own_code'); an older board is read from the flags."""
    if cell.get("own_code") is not None:
        return bool(cell.get("own_code"))
    return not any(str(flag).startswith("borrows:") for flag in (cell.get("flags") or [])) and not cell.get("not_its_own")


# What the harness writes when a theory simply has nothing registered for an observable: not a reason of the theory's own.
STOCK_REASONS = ("observable not implemented by this theory", "nothing memorized for this observable")


def _own_words(cell):
    """The reason a theory gives for declining, in its own words; '' if it gives none (or only the harness's stock phrase)."""
    reason = " ".join(str((cell or {}).get("reason") or "").split())
    return "" if reason in STOCK_REASONS else reason


def _is_theory(row):
    """A row that is a theory: not a fixture (a calibration) and not an engineering code (what one can already compute)."""
    return _kind(row) not in ("fixture", "engineering")


def sector_of(pack):
    return SECTORS.get(pack, pack)


def sectors_with_packs(board, packs):
    """[(sector, [packs])] in the page's order, for the packs given."""
    order = {sector: index for index, sector in enumerate(SECTOR_ORDER)}
    grouped = {}
    for pack in packs:
        grouped.setdefault(sector_of(pack), []).append(pack)
    return sorted(grouped.items(), key=lambda item: (order.get(item[0], len(order)), item[0]))


def counted_packs(board):
    """The packs that have at least one counted eval, in the board's order.  A pack of previews (every eval 'counts: false') is
    shown on the full board and nowhere in the totals."""
    packs = list(board.get("packs", []))
    evals = board.get("evals") or []
    if not evals:
        return packs
    with_counted = {entry["id"].split("/")[0] for entry in evals if entry.get("counts", True)}
    return [pack for pack in packs if pack in with_counted]


def all_packs(board):
    """Every pack that has an eval on the board, counted or not."""
    packs = list(board.get("packs", []))
    for entry in board.get("evals") or []:
        pack = entry["id"].split("/")[0]
        if pack not in packs:
            packs.append(pack)
    return packs


def tallies(board):
    """{theory: what the page prints about it that the board holds only cell by cell}, over the counted evals.

    N, S                    the two pass numbers of a row: passes of its own, and passes of its own that were known beforehand
                            (the board's row['N'] and row['S'] where it has them, the cells otherwise); 'own_new' is N
    constant                firm passes of its own by one constant that no change of the question moved: not in N, for any row
    identical, borrowed, lookup
                            firm passes that are not the row's own, by kind (pass_kind); 'same' is their sum
    any                     firm passes of any kind: N + S + constant + same
    unprobed                how many of the N are on answers that are constants no probe moved (for the tooltip)
    eras                    {era: {evals, answered, own, known, constant, same}}
    packs                   {pack: {evals, answered, own, known, constant, same, shown: {evals, answered, firm}}}; 'shown' are the evals of
                            the pack that are on the board but not counted
    counted                 the number of counted evals
    declined                evals, counted or not, that the row declines with a reason in its own words"""
    cells = board.get("cells") or {}
    reference = board.get("reference")
    evals = board.get("evals") or []
    out = {}
    for row in board.get("theories", []):
        name = row["theory"]
        entry = {"eras": {}, "packs": {}, "declined": 0, "unprobed": 0, "counted": 0}
        entry.update({kind: 0 for kind in PASS_KINDS})
        whole = name == reference or _kind(row) == "status-quo-part"      # its answers are the status quo's by construction
        for item in evals:
            eval_id = item["id"]
            pack, era = eval_id.split("/")[0], str(item.get("era") or "untagged")
            cell = cells.get(f"{name}::{eval_id}")
            in_pack = entry["packs"].setdefault(pack, {"evals": 0, "answered": 0, "own": 0, "known": 0, "constant": 0, "same": 0, "shown": {"evals": 0, "answered": 0, "firm": 0}})
            if cell and cell.get("verdict") == "ABSTAIN" and _own_words(cell):
                entry["declined"] += 1
            if not item.get("counts", True):
                in_pack["shown"]["evals"] += 1
                in_pack["shown"]["answered"] += _answered(cell)
                in_pack["shown"]["firm"] += _firm(cell)
                continue
            in_era = entry["eras"].setdefault(era, {"evals": 0, "answered": 0, "own": 0, "known": 0, "constant": 0, "same": 0})
            entry["counted"] += 1
            for part in (in_era, in_pack):
                part["evals"] += 1
                part["answered"] += _answered(cell)
            kind = pass_kind(cell, whole) if _answered(cell) else None
            if kind is not None:
                entry[kind] += 1
                entry["unprobed"] += kind == "own" and _unprobed(cell)
                for part in (in_era, in_pack):
                    part[kind if kind in ("own", "known", "constant") else "same"] += 1
        if not evals:                                               # a board without its list of evals: the row's own totals
            entry["counted"] = _counted(row)
            entry["own"] = _int(row.get("counted_PASS"))
        entry["N"] = entry["own_new"] = _int(row["N"]) if row.get("N") is not None else entry["own"]
        entry["S"] = _int(row["S"]) if row.get("S") is not None else entry["known"]
        entry["same"] = entry["identical"] + entry["borrowed"] + entry["lookup"]
        entry["any"] = entry["N"] + entry["S"] + entry["constant"] + entry["same"]
        entry["unprobed"] = min(entry["unprobed"], entry["N"])
        out[name] = entry
    return out


def _counted(row):
    return sum(int(pack.get("evals", 0)) for pack in (row.get("packs") or {}).values())


def adds(row, reference):
    """Firm passes of the row's own that the status quo lacks (not borrowed, not flagged, on evals where the status quo is silent or
    does worse).  The status quo is the baseline and its parts say nothing it does not: zero.  None where the board does not say."""
    if row["theory"] == reference or _kind(row) == "status-quo-part":
        return 0.0
    return _num((row.get("versus_reference") or {}).get("distinct_firm_pass"))


def elegance(row, tally, reference):
    """N, the one pass number of a row, and its height on the Elegance chart: firm passes that were not known beforehand; for
    every row other than the status quo and its parts, of those only the ones by its own code on answers that differ from the
    status quo's (typing general relativity's formula again is the row's own code and is not the row's own result; the answers
    of the status quo and of its parts are theirs)."""
    return float(tally.get(row["theory"], {}).get("own_new", 0))


def _breadth_own(row, reference=None):
    """The part of the headline closeness that is the row's own (own code, not identical to the status quo's answer, not another
    row's physics by its own manifest).  None on a board that does not say; the status quo's answers are all its own."""
    value = _num(row.get("sector_mean_own"))
    if value is None:
        return _breadth(row) if row["theory"] == reference else None
    return max(0.0, min(value, _breadth(row)))


def ordered_theories(board, tally=None):
    """The status quo; its parts; the rows with a firm pass of their own that the status quo lacks; every other theory from
    the literature by the firm passes of its own code on answers that are not identical to the status quo's (ties by name);
    the rows built in this repository; the fixtures, the patchwork first.  Never by a total that borrowed or identical
    answers can lift: typing general relativity's null tests in few bytes is not a rank.  Rows built here come last among the theories, next to the fixture they are to be read against, so
    that position never flatters them.  The red team's cheats are not on this page."""
    reference = board.get("reference")
    tally = tallies(board) if tally is None else tally
    rows = [row for row in board.get("theories", []) if not row["theory"].startswith("_cheat_")]

    def key(row):
        name = row["theory"]
        own = -elegance(row, tally, reference)
        block = block_of(row, reference)
        if block == 0:
            return (0, 0.0, 0.0, "")
        if block == 6:
            return (6, 0.0 if name == "_patchwork" else 1.0, -_breadth(row), name)
        return (block, -(adds(row, reference) or 0.0) if block == 2 else 0.0, own, name)

    return sorted(rows, key=key)


# The blocks of the tables, in order, with the line printed above each.
BLOCKS = {1: "The status quo and its parts. " + PARTS_WORDS.replace("drawn hollow and counted in full", "counted in full (and drawn hollow on the charts)"),
          2: "Theories from the literature with a firm pass of their own that the status quo lacks",
          3: "The other theories from the literature (and one collaborator&#39;s manuscripts, asymmetric-tensor), by firm passes of their own code on answers not identical to the status quo&#39;s",
          4: "Built in this repository. Read these against the fixtures below, _patchwork first.",
          5: "Off-the-shelf codes run as they ship: what you can already compute, not a theory",
          6: "Fixtures: calibrations, not theories"}


def block_of(row, reference):
    """Which block of the tables a row stands in: 0 the status quo, 1 its parts, 2 theories from the literature with a firm pass of
    their own that the status quo lacks, 3 the other theories from the literature, 4 rows built here, 5 engineering codes, 6 fixtures."""
    if row["theory"] == reference:
        return 0
    kind = _kind(row)
    if kind == "status-quo-part":
        return 1
    if kind == "fixture":
        return 6
    if kind == "engineering":
        return 5
    if row.get("built_here"):
        return 4
    return 2 if (adds(row, reference) or 0.0) > 0 else 3


def _block_row(row, previous, reference, columns):
    """The line above the first row of a block of the tables, or ''."""
    block = max(1, block_of(row, reference))
    if previous is not None and max(1, block_of(previous, reference)) == block:
        return ""
    return f'<tr class="blk"><th class="name" colspan="{columns}">{BLOCKS[block]}</th></tr>\n'


MIN_FOLD = 3                                                        # fewer rows than this are not worth a fold
FOLD_NOUN = {1: "parts of the status quo", 4: "rows built here", 5: "off-the-shelf codes"}


def arranged(rows, tally, reference):
    """[(row, block or None)] for the two tables that have one row per theory: the rows in their order, but inside each block the
    rows with no pass of their own (N = 0) moved to the end of the block.  Those carry the number of their block: they are
    folded away behind one line that counts them (nothing is deleted; the line opens them without script).  Fixtures are never
    folded, neither are the rows this repository was built around, and neither is a handful of rows."""
    blocks = {}
    for row in rows:
        blocks.setdefault(max(1, block_of(row, reference)), []).append(row)
    out = []
    for block in sorted(blocks):
        members = blocks[block]
        none = [row["theory"] for row in members if block != 6 and row["theory"] != reference and row["theory"] not in FEATURED
                and tally.get(row["theory"], {}).get("own_new", 0) == 0]
        none = set(none) if len(none) >= MIN_FOLD else set()
        out += [(row, None) for row in members if row["theory"] not in none] + [(row, block) for row in members if row["theory"] in none]
    return out


def _fold_row(table, block, members, tally, columns):
    """The line that stands for the folded rows of a block: how many, and how many of them show firm passes that are not their own."""
    noun = FOLD_NOUN.get(block, "theories")
    lent = sorted(((tally.get(row["theory"], {}).get("any", 0), row["theory"]) for row in members if tally.get(row["theory"], {}).get("any", 0) > 0),
                  key=lambda item: (-item[0], item[1]))
    extra = ""
    if lent:
        extra = (f' <span class="more">{len(lent)} of them show{"s" if len(lent) == 1 else ""} firm passes that are not {"its" if len(lent) == 1 else "their"} own: '
                 'known beforehand, a constant, identical to the status quo&#39;s, borrowed or looked up (the most: '
                 + ", ".join(f"{_esc(name)} {number}" for number, name in lent[:3]) + ").</span>")
    return (f'<tr class="blk fold"><th class="name" colspan="{columns}"><label for="open-{table}-{block}">{len(members)} {noun} with no pass of their own '
            f'<span class="shut">(open)</span><span class="open">(close)</span></label>{extra}</th></tr>')


def _fold_boxes(table, plan):
    """The checkboxes the fold lines are labels of.  They stand before the table, so that CSS alone can open the rows."""
    return "".join(f'<input type="checkbox" class="fold" id="open-{table}-{block}" data-table="{table}" aria-label="show the rows of block {block} with no pass of their own">'
                   for block in sorted({block for _, block in plan if block is not None}))


def mostly_imported(row, reference=None, own_new=0):
    """Is more than half of the code the row runs another row's?  The imported share of the column (imported_share: borrowed
    files, plus the row's own lines that ran only for another row's answers) above one half, for a row that borrows at least
    some code from another row (by the trace of the lines that ran where the board has one, else by its description length).  A
    row none of whose borrowed lines ran is not tagged, whatever its share: its code is its own, and the
    share says how much of it ran only for answers that are the status quo's.  Not asked of the status quo or of its parts,
    whose code is the status quo's by construction."""
    if row["theory"] == reference or _kind(row) == "status-quo-part":
        return False
    share, _ = imported_share(row, own_new)
    if share is None or round(100 * share) <= 50:                   # by the percentage as it is printed: '50%' is not more than half
        return False
    traced = _num(row["sharing"].get("borrowed_share")) if isinstance(row.get("sharing"), dict) else None
    if traced is not None:                                          # the trace says which lines ran: a borrowed file that never ran is not counted
        return traced > 0
    return (_num((row.get("metadata") or {}).get("borrowed_code_bits")) or 0.0) > 0


def classify(cell):
    """The strict verdict of a cell as a one-letter CSS class.  No cell at all is out of scope, like an abstention."""
    if cell is None or cell.get("verdict") == "ABSTAIN":
        return "o"
    verdict = cell.get("verdict")
    if verdict == "PASS":
        return "m" if cell.get("marginal") else "p"
    return {"TENSION": "t", "FAIL": "f", "PARTIAL": "r", "ERROR": "e"}.get(verdict, "u")


def _heat(fraction):
    """Background and text colour for a share between 0 and 1."""
    fraction = min(1.0, max(0.0, fraction))
    position = fraction * (len(HEAT) - 1)
    index = min(int(position), len(HEAT) - 2)
    weight = position - index
    low, high = (tuple(int(HEAT[i][j:j + 2], 16) for j in (1, 3, 5)) for i in (index, index + 1))
    red, green, blue = (round(low[k] + weight * (high[k] - low[k])) for k in range(3))
    luminance = 0.299 * red + 0.587 * green + 0.114 * blue
    return f"#{red:02x}{green:02x}{blue:02x}", ("#111" if luminance > 140 else "#fff")


def _percent(fraction, digits=0):
    fraction = _num(fraction)
    if fraction is None:
        return "–"
    if fraction < 0:
        return "<0"
    return f"{100 * fraction:.{digits}f}"


def _kbit(bits):
    """A description length in kilobits, three significant figures at most."""
    kilobits = bits / 1000.0
    if kilobits >= 100:
        return f"{kilobits:,.0f}"
    return f"{kilobits:.1f}" if kilobits >= 1 else f"{kilobits:.2f}"


def _passes(firm, selected):
    """'N (+S known beforehand)' as the page prints firm passes everywhere."""
    return f"{firm}" + (f" (+{selected} known beforehand)" if selected else "")


# ---------------------------------------------------------------------------------------------------------------
# the two charts

def frontier(rows, value, reference=None, with_reference=True):
    """The theories that no other theory beats on both axes: a description no longer, and more passes.  The parts of the
    status quo are candidates like any row; fixtures and engineering codes are not; a row that passes nothing is not on it."""
    best, chosen = 0.0, []
    candidates = [row for row in rows if _is_theory(row) and (with_reference or row["theory"] != reference)]
    for row in sorted(candidates, key=lambda row: (_length(row), -(value(row) or 0.0), row["theory"])):
        if (value(row) or 0.0) > best:
            best = value(row) or 0.0
            chosen.append(row)
    return chosen


def _overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def _marker(x, y, colour, filled, edge=False, radius=4.5):
    if filled:
        return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6 if edge else radius}" fill="{colour}" stroke="{"#2b6a3a" if edge else "#fff"}" '
                f'stroke-width="{2.5 if edge else 1}"/>')
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{radius}" fill="#fff" fill-opacity="0.7" stroke="{colour}" stroke-width="1.6"/>'


def _describe(row, tally, reference):
    """The tooltip of a point or of a name on the chart: what is plotted, in words."""
    name = row["theory"]
    mine = tally.get(name, {})
    meta = row.get("metadata") or {}
    text = f"{name} ({row.get('kind')}{', built here' if row.get('built_here') else ''}): description length {_kbit(_length(row))} kbit"
    own_bits, lent_bits = _num(meta.get("own_code_bits")), _num(meta.get("borrowed_code_bits"))
    if own_bits is not None and lent_bits is not None:
        text += f" (own code {_kbit(own_bits)}, borrowed code {_kbit(lent_bits)}, charged in full)"
    text += f"; N, its passes of its own: {mine.get('N', 0)} of {mine.get('counted', 0)} counted evals"
    if mine.get("unprobed"):
        text += f" ({mine['unprobed']} of them on constants that nothing probes)"
    text += (f"; known beforehand: {mine.get('S', 0)}; constant answers on questions where a constant passes: {mine.get('constant', 0)}; "
             f"firm passes that are not its own: {mine.get('identical', 0)} identical to the status quo's, "
             f"{mine.get('borrowed', 0)} borrowed, {mine.get('lookup', 0)} looked up")
    added = adds(row, reference)
    if name != reference and _kind(row) not in ("fixture", "status-quo-part") and added is not None:
        text += f"; own firm passes the status quo lacks {added:.0f}"
    return text


def _crosses(box, x1, y1, x2, y2):
    """Does the straight line from (x1, y1) to (x2, y2) run through the box?  Sampled every 2 px, which is enough for a label."""
    steps = max(2, int(math.hypot(x2 - x1, y2 - y1) / 2))
    return any(box[0] <= x1 + (x2 - x1) * k / steps <= box[2] and box[1] <= y1 + (y2 - y1) * k / steps <= box[3] for k in range(steps + 1))


def chart_top(rows, value, least=1.0):
    """(top of the y axis, step of its ticks) for a chart: set by the theories, never by a fixture or an engineering code (a lookup
    table of the answers would push every theory into the bottom third).  The axis ends one step above the highest theory."""
    highest = max([value(row) or 0.0 for row in rows if _is_theory(row)] + [least])
    step = 1 if highest <= 9 else 2 if highest <= 18 else 5 if highest <= 45 else 10 if highest <= 90 else 20
    return float(math.floor(highest / step + 1e-9) * step + step), step


def chart(board, rows, tally, panel, top_value, step, axis, width=770, height=610):
    """One panel: firm passes against description length (log scale, kilobits).

    panel 'own':  y = elegance(): firm passes by the row's own code, without those on answers identical to the status quo's
                  (drawn as a faint whisker above the point, not counted) and without those known beforehand.  The status quo
                  and its parts are counted in full and drawn hollow.  A row that borrows is charged for the borrowed code
                  (it moves right) and gets nothing for the borrowed answers (it stays low).
    panel 'adds': y = own firm passes the status quo lacks; the status quo is the baseline, at zero.
    The frontier runs through every theory, the parts of the status quo included.  A fixture or an engineering code is a reference
    mark: one that stands above the axis (the lookup table _oracle) or that would sit on the frontier line is not drawn as a
    point but named in a note at the top edge, with its number.
    Names: a name is written only where it collides with nothing (a point, a line, another name); a name that finds no room is
    left out, and its point keeps the name in its tooltip.
    Returns the SVG, the names on the frontier, and the names written on the chart."""
    reference = board.get("reference")
    own = panel == "own"

    def value(row):
        if own:
            return elegance(row, tally, reference)
        return adds(row, reference) or 0.0

    left, right, top, bottom = 58, 34, 22, 66
    # The scale is set by the theories and the fixtures.  An engineering code can be a thousand times longer than any theory;
    # it is drawn at the right edge of the scale, with its true length in the tooltip, so that it does not squeeze the rest.
    longest = max([_length(row) / 1000.0 for row in rows if _kind(row) != "engineering"] + [100.0])
    decades = max(2, math.ceil(math.log10(longest) + 0.08))
    plot_w, plot_h = width - left - right, height - top - bottom
    pad = 22                                                        # room left of 1 kbit so that the shortest rows are not on the axis

    def sx(bits):
        return left + pad + (plot_w - pad - 10) * min(math.log10(max(bits / 1000.0, 1.0)), decades + 0.02) / decades

    def sy(score):
        return top + 30 + (plot_h - 42) * (1.0 - min(score, top_value) / top_value)

    out = [f'<svg class="pareto" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" '
           f'aria-label="{_esc(axis)} against description length" xmlns="http://www.w3.org/2000/svg" font-family="Helvetica,Arial,sans-serif">',
           f'<rect x="{left}" y="{top}" width="{plot_w}" height="{plot_h}" fill="#fcfcfb" stroke="#999"/>']
    for tick in range(0, int(top_value / step + 1e-9) + 1):
        y = sy(tick * step)
        out.append(f'<line x1="{left}" x2="{left + plot_w}" y1="{y:.1f}" y2="{y:.1f}" stroke="#e4e4e0"/>'
                   f'<text x="{left - 7}" y="{y + 4:.1f}" font-size="12" text-anchor="end" fill="#333">{tick * step:g}</text>')
    for decade in range(decades + 1):
        x = sx(1000.0 * 10 ** decade)
        out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{top}" y2="{top + plot_h}" stroke="#e4e4e0"/>'
                   f'<text x="{x:.1f}" y="{top + plot_h + 17}" font-size="12" text-anchor="middle" fill="#333">{10 ** decade:,}</text>')
    out.append(f'<text x="{left + plot_w / 2}" y="{top + plot_h + 36}" font-size="13" text-anchor="middle" fill="#111">description length in kilobits: '
               'own code + borrowed code in full + parameters (log scale)</text>')
    out.append(f'<text transform="translate(16 {top + plot_h / 2}) rotate(-90)" font-size="13" text-anchor="middle" fill="#111">{_esc(axis)}</text>')
    out.append(f'<text x="{left + 10}" y="{top + 16}" font-size="12" fill="#2b6a3a" font-style="italic">↖ passes much, described briefly</text>')

    edge = frontier(rows, value, reference, with_reference=own)
    on_edge = {row["theory"] for row in edge}
    corners = [(sx(_length(row)), sy(value(row))) for row in edge]
    # The frontier as straight pieces (x1, y1, x2, y2): a step up at each corner, and level from the last corner to the right edge.
    pieces = []
    for index, (x, y) in enumerate(corners):
        if index:
            pieces.append((x, corners[index - 1][1], x, y))
        pieces.append((x, y, corners[index + 1][0] if index + 1 < len(corners) else left + plot_w, y))

    def on_frontier_line(x, y):
        return any(min(x1, x2) - 8 <= x <= max(x1, x2) + 8 and min(y1, y2) - 8 <= y <= max(y1, y2) + 8 for x1, y1, x2, y2 in pieces)

    # Reference marks that are not drawn as points: above the axis, or on the frontier line; and on the chart of what the status
    # quo lacks, every one that is above zero (a table of constants 'passes' where the status quo takes the constant as an input).
    # They are named at the top edge.
    aside = [row for row in rows if not _is_theory(row) and value(row) > 0
             and (not own or value(row) > top_value or on_frontier_line(sx(_length(row)), sy(value(row))))]
    aside.sort(key=lambda row: (-value(row), row["theory"]))
    away = {row["theory"] for row in aside}
    # The fixture that answers zero to everything is a note at the top edge, with the number of questions a constant passes.
    nothing = next((row for row in rows if row["theory"] == NOTHING), None) if own else None
    if nothing is not None:
        away.add(NOTHING)
    # The rows at zero are one mark that counts them, not a smear of dots; the few a reader looks for keep their dot and name.
    kept = {reference, "_patchwork", "_noise"} | set(FEATURED)
    floor = [row for row in rows if row["theory"] not in away and row["theory"] not in kept and value(row) <= 0]
    floor = floor if len(floor) >= 8 else []
    away |= {row["theory"] for row in floor}
    points = [(row, sx(_length(row)), sy(value(row))) for row in rows if row["theory"] not in away]
    # Points that coincide are set side by side, a few pixels apart, so that neither hides the other (the rows of the frontier keep
    # their place; a point at the right edge moves to the left).
    apart = []
    for row, x, y in sorted(points, key=lambda item: (item[0]["theory"] not in on_edge, item[2], item[1], item[0]["theory"])):
        step = -10 if x > left + plot_w - 40 else 10
        while any(abs(x - other_x) < 9 and abs(y - other_y) < 6 for _, other_x, other_y in apart):
            x += step
        apart.append((row, x, y))
    points = apart
    # The note of the bottom right corner stands where it covers no point.
    note_y = next((y for y in range(int(top + plot_h - 62), int(top + plot_h / 2), -14)
                   if not any(left + plot_w - 232 <= px and y - 20 <= py <= y + 12 for _, px, py in points)), int(top + plot_h - 62))
    out.append(f'<text x="{left + plot_w - 10}" y="{note_y}" font-size="12" fill="#8a4a00" font-style="italic" text-anchor="end">'
               'long to describe, passes little ↘</text>')

    def without_loans(row):
        """The x a row would have if borrowed code were free, or None when it borrows little or the board does not say.  The line
        from there to the point is the charge for borrowing, drawn for the rows above the floor."""
        lent = _num((row.get("metadata") or {}).get("borrowed_code_bits"))
        if lent is None or value(row) <= 0 or lent < 0.1 * _length(row):
            return None
        return sx(max(_length(row) - lent, 1.0))

    tails = [(row, without_loans(row), x, y) for row, x, y in points if without_loans(row) is not None] if own else []
    if edge:
        path = []
        for index, (x, y) in enumerate(corners):
            if index:
                path.append(f"L{x:.1f} {corners[index - 1][1]:.1f}")
            path.append(f"{'L' if index else 'M'}{x:.1f} {y:.1f}")
        path.append(f"L{left + plot_w:.1f} {corners[-1][1]:.1f}")
        area = f"M{corners[0][0]:.1f} {top + plot_h} L" + " ".join(path)[1:] + f" L{left + plot_w:.1f} {top + plot_h} Z"
        out.append(f'<path d="{area}" fill="#2b6a3a" fill-opacity="0.05"/>')
        out.append(f'<path d="{" ".join(path)}" fill="none" stroke="#2b6a3a" stroke-width="2" stroke-dasharray="7 4"><title>frontier: '
                   'no theory has both a description no longer and more passes than a theory on this line</title></path>')

    # What a name may not be written over: every point, the two corner notes, the lines of the chart, the notes at the top edge.
    taken = [(x - 9, y - 9, x + 9, y + 9) if row["theory"] in FEATURED or row["theory"] == "_patchwork" else (x - 7, y - 7, x + 7, y + 7) for row, x, y in points]
    dots = list(taken)                                              # the points alone: what a name must never be written over
    writing = [(left, top, left + 215, top + 22), (left + plot_w - 225, note_y - 14, left + plot_w, note_y + 6)]   # no leader line through these
    taken += writing
    taken += [(x0, y - 3, x, y + 3) for _, x0, x, y in tails]
    taken += [(min(x1, x2) - 3, min(y1, y2) - 3, max(x1, x2) + 3, max(y1, y2) + 3) for x1, y1, x2, y2 in pieces]
    for row, x0, x, y in tails:
        out.append(f'<path d="M{x0:.1f} {y - 4:.1f} V{y + 4:.1f} M{x0:.1f} {y:.1f} H{x - 5:.1f}" stroke="{KIND_COLOUR[_kind(row)]}" stroke-width="1.3" opacity="0.4" fill="none">'
                   f'<title>{_esc(row["theory"])}: the charge for borrowed code. Without it the description would be {_kbit(_length(row) - (_num((row.get("metadata") or {}).get("borrowed_code_bits")) or 0.0))} kbit; '
                   f'with it, {_kbit(_length(row))} kbit</title></path>')
    if floor:
        xs, y0 = [sx(_length(row)) for row in floor], sy(0.0)
        # Counted as the tables count their folded rows: by block, with the same words.
        blocks = {}
        for row in floor:
            blocks[max(1, block_of(row, reference))] = blocks.get(max(1, block_of(row, reference)), 0) + 1
        theories = blocks.pop(2, 0) + blocks.pop(3, 0)
        text = "the grey bar on the zero line: rows with N = 0, not drawn one by one: " + ", ".join(
            ([f"{theories} theories"] if theories else [])
            + [f"{number} {FOLD_NOUN.get(block, 'fixture' if number == 1 else 'fixtures')}" for block, number in sorted(blocks.items())])
        out.append(f'<g><rect x="{min(xs) - 5:.1f}" y="{y0 - 4:.1f}" width="{max(xs) - min(xs) + 10:.1f}" height="8" rx="4" fill="#8f8f8f" fill-opacity="0.5"/>'
                   f'<rect x="{left}" y="{height - 15}" width="22" height="8" rx="4" fill="#8f8f8f" fill-opacity="0.5"/>'
                   f'<text x="{left + 28}" y="{height - 7}" font-size="12" fill="#444">{_esc(text)}</text>'
                   f'<title>{_esc(text)}. {_esc(", ".join(sorted(row["theory"] for row in floor)))}</title></g>')
        taken.append((min(xs) - 5, y0 - 5, max(xs) + 5, y0 + 5))
        dots.append(taken[-1])                                      # no name is written over the bar either
    # The notes at the top edge, right-aligned under one another.
    notes = []
    for index, row in enumerate(aside):
        what = ", a lookup table of the answers" if row["theory"] == "_oracle" else ", a fixture" if _kind(row) == "fixture" else ", an off-the-shelf code"
        text = f'{row["theory"]}{what}: {value(row):.0f}' + (" ↑" if value(row) > top_value else "")
        y = top + 15 + 14 * index
        notes.append(f'<text x="{left + plot_w - 8}" y="{y}" font-size="11.5" fill="#666" font-style="italic" text-anchor="end">{_esc(text)}'
                     f'<title>{_esc(_describe(row, tally, reference))} — a reference mark, not a theory: not drawn as a point</title></text>')
        writing.append((left + plot_w - 12 - 6.6 * len(text), y - 12, left + plot_w, y + 4))
        taken.append(writing[-1])

    if nothing is not None:
        text = (f'{NOTHING}, a fixture that answers zero to every question: {tally.get(NOTHING, {}).get("any", 0)} firm passes on the counted evals '
                '(null tests, where zero is the right answer)')
        y = top + 15 + 14 * len(aside)
        notes.append(f'<text x="{left + plot_w - 8}" y="{y}" font-size="11.5" fill="#666" font-style="italic" text-anchor="end">{_esc(text)}'
                     f'<title>{_esc(_describe(nothing, tally, reference))} — a reference mark, not a theory: not drawn as a point</title></text>')
        writing.append((left + plot_w - 12 - 6.6 * len(text), y - 12, left + plot_w, y + 4))
        taken.append(writing[-1])
    # The whiskers: firm passes by own code that the height leaves out.  For the status quo and its parts, those known beforehand;
    # for every other row, those on answers identical to the status quo's.  One that would leave the chart ends at its top, marked.
    whiskers = {}
    for row, x, y in points:
        name, kind = row["theory"], _kind(row)
        counted_in_full = name == reference or kind == "status-quo-part"
        more = (tally.get(name, {}).get("S", 0) if counted_in_full else tally.get(name, {}).get("identical", 0)) if own else 0
        if more and kind != "fixture":
            cut = value(row) + more > top_value
            y_more = sy(top_value) - 6 if cut else sy(value(row) + more)
            whiskers[name] = (more, y_more, cut, counted_in_full)
            taken.append((x - 4, y_more - 2, x + 4, y))
            if name == reference:
                taken.append((x + 5, y_more - 8, x + 12 + 6.0 * len(f"+{more} known beforehand"), y_more + 8))

    # Names.  Only what carries meaning is written out: the reference, the frontier, _patchwork and _noise first, then the rows
    # that score above the floor (the highest first), then, in grey, the continuum rows this repository was built around.
    # Everything else is a point with its name in the tooltip.
    first = {reference, "_patchwork", "_noise"} | on_edge | set(FEATURED)
    named = set(first) | {row["theory"] for row in rows if value(row) > 0 and (own or _kind(row) != "status-quo-part")}
    ghosts = {row["theory"] for row in rows if _kind(row) == "continuum" and row["theory"] in HEADLINE and value(row) <= 0}
    named |= ghosts
    # The rows that are always named come first, the lowest first (the bottom of the chart is where room is scarce).
    order = sorted(points, key=lambda item: (item[0]["theory"] not in FEATURED, value(item[0]) if item[0]["theory"] in FEATURED else 0.0,
                                             item[0]["theory"] not in on_edge, item[0]["theory"] != reference, item[0]["theory"] != "_patchwork",
                                             item[0]["theory"] not in first, item[0]["theory"] in ghosts, -value(item[0]),
                                             _kind(item[0]) != "status-quo-part", item[0]["theory"]))
    labels, leaders = [], []
    angles = [20, -20, 0, 50, -50, 160, -160, 180, 130, -130, 90, -90, 70, -70, 110, -110]
    written = 0
    for row, x, y in order:
        name = row["theory"]
        if name not in named:
            continue
        must = name in first
        leader = name == "_patchwork" or name in FEATURED           # these four are always named, with a short straight line to their own dot
        if not must and written >= 30:
            continue
        text = name + (" (the baseline)" if not own and name == reference else "")
        bold = name in on_edge or name == "_patchwork"
        text_w, text_h = (7.3 if bold else 6.6) * len(text) + 6, 14
        for radius, angle in ((radius, angle) for radius in ((13,) if leader else (10, 14)) for angle in ((0, 180, 35, -35, 145, -145, 90, -90) if leader else angles)):
            cosine, sine = math.cos(math.radians(angle)), math.sin(math.radians(angle))
            ax, ay = x + radius * cosine, y - radius * sine
            x0 = ax if cosine > 0.3 else ax - text_w if cosine < -0.3 else ax - text_w / 2
            y0 = ay - text_h if sine > 0.5 else ay if sine < -0.5 else ay - text_h / 2
            box = (x0, y0, x0 + text_w, y0 + text_h)
            if box[0] < left + 2 or box[2] > left + plot_w - 2 or box[1] < top + 2 or box[3] > top + plot_h - 2:
                continue
            if any(_overlap(box, other) for other in (writing + dots if leader else taken)) or any(_crosses(box, *line) for line in leaders):
                continue
            # A name sits next to its own point: no other point may be as near to it.
            if radius <= 14 and any(other is not row and max(box[0] - px, px - box[2], 0) < 12 and max(box[1] - py, py - box[3], 0) < 9 for other, px, py in points):
                continue
            line = None
            if radius > 12:                                         # a leader line from the point to the name: it may cross no name
                line = (x, y, min(max(x, box[0]), box[2]), min(max(y, box[1]), box[3]))
                if any(_crosses(other, *line) for other in writing):
                    continue
                leaders.append(line)
            taken.append(box)
            writing.append(box)
            labels.append((row, x, y, box, radius, text))
            written += not must
            break
        else:
            if leader:                                              # always named: over a faint line if need be, never over a point or a name
                for radius, angle in ((radius, angle) for radius in (22, 36, 52, 70, 92, 120, 150, 190) for angle in (50, 130, 70, 110, 20, 160, 90, -20, -160)):
                    cosine, sine = math.cos(math.radians(angle)), math.sin(math.radians(angle))
                    ax, ay = x + radius * cosine, y - radius * sine
                    x0 = ax if cosine > 0.3 else ax - text_w if cosine < -0.3 else ax - text_w / 2
                    box = (x0, ay - text_h, x0 + text_w, ay)
                    line = (x, y, min(max(x, box[0]), box[2]), box[3])
                    if (box[0] < left + 2 or box[2] > left + plot_w - 2 or box[1] < top + 2 or box[3] > top + plot_h - 2
                            or any(_overlap(box, other) for other in writing + dots)
                            or any(_crosses(other, *line) for other in writing) or any(_crosses(box, *other) for other in leaders)):
                        continue
                    leaders.append(line)
                    taken.append(box)
                    writing.append(box)
                    labels.append((row, x, y, box, radius, text))
                    break
    for x1, y1, x2, y2 in leaders:
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#888" stroke-width="0.7"/>')
    for row, x, y in sorted(points, key=lambda item: (item[0]["theory"] in FEATURED or item[0]["theory"] == "_patchwork", item[0]["theory"] in on_edge, value(item[0]))):
        kind, name = _kind(row), row["theory"]
        colour = KIND_COLOUR[kind]
        title = _describe(row, tally, reference) + (" — on the frontier" if name in on_edge else "")
        shapes = []
        if name in whiskers:
            more, y_more, cut, counted_in_full = whiskers[name]
            shapes.append(f'<path d="M{x:.1f} {y:.1f} V{y_more:.1f} ' + (f'M{x - 4:.1f} {y_more + 5:.1f} L{x:.1f} {y_more:.1f} L{x + 4:.1f} {y_more + 5:.1f}' if cut else f'M{x - 4:.1f} {y_more:.1f} H{x + 4:.1f}')
                          + f'" stroke="#777" stroke-width="1.1" stroke-dasharray="2 2" fill="none" opacity="{1 if counted_in_full else 0.55}"/>')
            if name == reference:
                shapes.append(f'<text x="{x + 7:.1f}" y="{y_more + 4:.1f}" font-size="10.5" fill="#666">+{more} known beforehand</text>')
        if name == "_patchwork":                                    # a union of other rows' answers: its own marker
            shapes.append(f'<rect x="{x - 9:.1f}" y="{y - 9:.1f}" width="18" height="18" fill="none" stroke="#111" stroke-width="1.2"/>'
                          f'<rect x="{x - 6:.1f}" y="{y - 6:.1f}" width="12" height="12" fill="#ffd21f" stroke="#111" stroke-width="1.8"/>'
                          f'<path d="M{x - 6:.1f} {y:.1f} H{x + 6:.1f} M{x:.1f} {y - 6:.1f} V{y + 6:.1f}" stroke="#111" stroke-width="1.2"/>')
        elif kind == "fixture":
            shapes.append(f'<path d="M{x:.1f} {y - 6:.1f} L{x + 6:.1f} {y:.1f} L{x:.1f} {y + 6:.1f} L{x - 6:.1f} {y:.1f} Z" fill="#fff" stroke="{colour}" stroke-width="1.6"/>')
        elif kind == "engineering":                                 # an off-the-shelf code: a reference mark, not a theory
            shapes.append(f'<rect x="{x - 4.5:.1f}" y="{y - 4.5:.1f}" width="9" height="9" fill="#fff" stroke="{colour}" stroke-width="1.6"/>')
            if _length(row) / 1000.0 > 10 ** decades:               # longer than the scale: at its right edge, marked
                shapes.append(f'<text x="{x - 1:.1f}" y="{y + 3.5:.1f}" font-size="9" text-anchor="middle" fill="{colour}">»</text>')
        elif kind == "status-quo-part" or name == reference:
            # Hollow: the status quo and its parts are counted in full on the left, and are the baseline on the right.
            if name in on_edge:
                shapes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8" fill="none" stroke="#2b6a3a" stroke-width="2"/>')
            shapes.append(_marker(x, y, colour, False, radius=5.5 if name == reference else 4.5))
        elif name in FEATURED:                                      # the rows the page is about: a ring around the mark, on top of everything
            shapes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="8.5" fill="#fff" stroke="{colour}" stroke-width="2.2"/>' + _marker(x, y, colour, True, False, 4.5))
        elif value(row) <= 0:
            shapes.append(f'<g opacity="0.6">{_marker(x, y, colour, True, False, 3.5)}</g>')
        else:
            shapes.append(_marker(x, y, colour, True, name in on_edge))
        out.append(f'<g>{"".join(shapes)}<title>{_esc(title)}</title></g>')
    out += notes
    for row, x, y, box, radius, text in labels:
        name = row["theory"]
        weight = ' font-weight="bold"' if name in on_edge or name == "_patchwork" else ""
        style = ' font-style="italic"' if _kind(row) == "fixture" else ""
        colour = "#111" if name == "_patchwork" else "#777" if name in ghosts and name not in FEATURED else KIND_COLOUR[_kind(row)]
        out.append(f'<text x="{box[0] + 3:.1f}" y="{box[3] - 3.5:.1f}" font-size="11.5" fill="{colour}"{weight}{style}>{_esc(text)}'
                   f'<title>{_esc(_describe(row, tally, reference))}</title></text>')
    out.append("</svg>")
    return "\n".join(out), [row["theory"] for row in edge], [row["theory"] for row, _, _, _, _, _ in labels]


# ---------------------------------------------------------------------------------------------------------------
# one row per theory: two tables

def _name_cell(row, on_frontier=False, imported=False, same=False):
    name, kind = row["theory"], _kind(row)
    marks = "<small>built here</small>" if row.get("built_here") else ""
    if same:
        marks += ('<small class="same" title="every counted answer of this row is identical to the status quo&#39;s or borrowed from it: '
                  'nothing on this board tells the row apart from the status quo">all answers = status quo</small>')
    if imported:
        marks += ('<small class="imp" title="more than half of the code this row runs is another row&#39;s: borrowed files, plus its own lines that ran only for another row&#39;s answers '
                  '(where the board has no trace of the executed lines: more than half of its description length is borrowed code)">mostly imported</small>')
    if on_frontier:
        marks += ('<small class="fr" title="on the frontier of the Elegance chart: no real theory has both a description no longer and '
                  'more firm passes by its own code">◆ frontier</small>')
    changed = (row.get("skeleton_check") or {}).get("different") or []
    if changed:                                                     # shown only when the check found answers that changed (a flag from a scan alone is no finding)
        found = (f" Asked again with its comments and docstrings removed, {len(changed)} answer{'s' if len(changed) != 1 else ''} changed: the prose is part of the calculation, "
                 "and the row is charged for its files whole.")
        status = (row.get("skeleton_check") or {}).get("status")
        status = f" Run-time check: {_esc(' '.join(str(status).split()))}." if status else " No run-time check was possible; the flag comes from a scan of its source."
        marks += ('<small class="rot" title="one of this row&#39;s run-time files reads its own source text, so the count of numbers '
                  f'it carries and the trace of its lines cannot be trusted.{found}{status}">reads own text</small>')
    return (f'<th class="name" title="{_esc(row.get("summary", ""))}"><span class="dot" style="background:{KIND_COLOUR[kind]}"></span>'
            f'{_esc(name)}{marks}</th>')


def _era_cell(era, entry):
    """One cell for the counted evals of one age: the firm passes of any kind out of the evals of that age, and under the number a
    stacked bar that says what kind they are, left to right: green, passes of the row's own; blue-grey, its own and known
    beforehand; pale, identical to the status quo's, borrowed or looked up; red, answered and not a firm pass; dark hatch, out of
    scope.  A row that does not answer is dark, not red, and a pass known beforehand is neither green nor red."""
    label = next((f"{key}, {years}" for key, _, years, _ in ERAS if key == era), era)
    if not entry or not entry.get("evals"):
        return f'<td class="er none" data-v="-2" title="no counted eval of the age {_esc(label)}">·</td>'
    evals, answered, own, known, constant, same = (entry.get(key, 0) for key in ("evals", "answered", "own", "known", "constant", "same"))
    failed, out = max(0, answered - own - known - constant - same), evals - answered
    title = (f"counted evals first decided in the age '{label}': {evals}. Firm passes of any kind: {own + known + constant + same}. Of its own: {own}; of its own, known beforehand: {known}; "
             f"a constant answer where a constant passes: {constant}; identical to the status quo's, borrowed or looked up: {same}; answered and not a firm pass: {failed}; out of scope: {out}")
    bar = _stack(own, same, known, failed, out, evals, constant)
    if answered == 0:
        return f'<td class="er none" data-v="-1" title="{_esc(title)}">–<span class="of">/{evals}</span>{bar}</td>'
    return (f'<td class="er" data-v="{(own + 0.9 * known + 0.7 * constant + 0.5 * same) / evals:.5f}" title="{_esc(title)}"><b>{own + known + constant + same}</b><span class="of">/{evals}</span>{bar}</td>')


STACK_LEGEND = ('<span><span class="stk lg"><i class="sg" style="width:100%"></i></span>passes of its own</span>'
                '<span><span class="stk lg"><i class="sk" style="width:100%"></i></span>its own, known beforehand</span>'
                '<span><span class="stk lg"><i class="sc" style="width:100%"></i></span>a constant answer on a question where a constant passes</span>'
                '<span><span class="stk lg"><i class="ss" style="width:100%"></i></span>identical to the status quo&#39;s, borrowed or looked up</span>'
                '<span><span class="stk lg"><i class="sr" style="width:100%"></i></span>answered, no pass</span>'
                '<span><span class="stk lg"><i class="so" style="width:100%"></i></span>out of scope: no answer</span>')


def _unseen_cell(row):
    """The share of the cosmic energy budget the theory's manifest says it needs and nobody has seen directly, as a bar."""
    invokes = [item for item in (row.get("invokes") or []) if isinstance(item, dict)]
    share = _num(row.get("unseen_share"))
    # A row that shows a lender's cosmology or galaxy answers needs the lender's dark sector: the board gives the larger of what
    # the row declares and what it inherits, and says through whom.
    inherited = [item for item in (row.get("invokes_inherited") or []) if isinstance(item, dict) and _num(item.get("share_of_cosmic_energy")) is not None]
    declared = _num(row.get("unseen_share_declared")) if "unseen_share_declared" in row else share
    lender = max(inherited, key=lambda item: _num(item.get("share_of_cosmic_energy")), default=None)
    if share is None:
        return '<td class="ref" data-v="-1" title="the manifest of this row does not say what it invokes: not filled in is not the same as needing nothing">–</td>'
    share = min(1.0, max(0.0, share))
    listed = []
    for item in invokes:
        part = _num(item.get("share_of_cosmic_energy"))
        listed.append(f"{item.get('what', '?')}" + (f" ({100 * min(1.0, max(0.0, part)):.3g}% of the cosmic energy)" if part is not None else " (no share of the energy budget)")
                      + (f": {' '.join(str(item.get('note')).split())}" if item.get("note") else ""))
    others = sum(1 for item in invokes if _num(item.get("share_of_cosmic_energy")) is None)
    if not invokes:
        title = "the manifest states that the theory invokes nothing that has not been observed directly"
    else:
        title = "invokes, by its own manifest: " + "&#10;".join(_esc(line) for line in listed)
    title = title if invokes else _esc(title)
    through = ""
    if lender is not None and (declared is None or _num(lender.get("share_of_cosmic_energy")) > declared + 1e-9):
        through = f'<small>(through {_esc(lender.get("through", "?"))})</small>'
        title = ("inherited: the row shows answers of " + ", ".join(f"{_esc(item.get('through', '?'))} ({100 * _num(item.get('share_of_cosmic_energy')):.3g}% of the cosmic energy unseen)" for item in inherited)
                 + ", which need that theory&#39;s dark sector; the row itself declares "
                 + ("nothing about what it invokes" if declared is None and not invokes else f"{100 * (declared or 0.0):.3g}%") + (".&#10;" + title if invokes else ""))
    if others:
        title += f"&#10;{others} of these carr{'ies' if others == 1 else 'y'} no share of the energy"
    return (f'<td class="uni un" data-v="{share + 0.001 * len(invokes):.5f}" title="{title}"><span class="bar" style="width:{100 * share:.1f}%"></span>'
            f'<b>{100 * share:.0f}%</b>{through}</td>')


def imported_share(row, own_new=0):
    """(share, source): the part of a row that is someone else's.  From the trace of executed lines (the imported or retyped
    share; source 'trace') when the trace saw the row's own answers; otherwise the borrowed share of its description length
    (source 'length').  (None, None) where the board has neither.

    A trace that saw only imported lines although the row has passes of its own (own_new) has missed the row's own lines: the
    description length is read instead."""
    trace = _num(row["sharing"].get("imported_share")) if isinstance(row.get("sharing"), dict) else None
    if trace is not None and not (trace > 0.999 and own_new > 0):
        return min(1.0, max(0.0, trace)), "trace"
    lent, length = _num((row.get("metadata") or {}).get("borrowed_code_bits")), _length(row)
    if lent is not None and length > 0:
        return min(1.0, max(0.0, lent / length)), "length"
    return None, None


def _n_cell(row, mine, counted, reference):
    """The two pass numbers of a row as one sum in two colours, 'N + S': green, the passes of its own; blue-grey, those of its own
    that were known beforehand.  Under it one small grey line with the firm passes that are not its own.  The rest is in the
    tooltip.  The cell sorts by N."""
    name = row["theory"]
    whole = name == reference or _kind(row) == "status-quo-part"
    new, known, unprobed = mine.get("N", 0), mine.get("S", 0), mine.get("unprobed", 0)
    twins, lent, table, constant = mine.get("identical", 0), mine.get("borrowed", 0), mine.get("lookup", 0), mine.get("constant", 0)
    added = None if whole or _kind(row) == "fixture" else adds(row, reference)
    also = ([f"{added:.0f} the status quo lacks"] if added else []) + ([f"+{constant} constant"] if constant else []) + ([f"+{twins} = status quo"] if twins else []) \
        + ([f"+{lent} borrowed"] if lent else []) + ([f"+{table} looked up"] if table else [])
    words = [f"N = {new}: firm pass{'' if new == 1 else 'es'} of its own on the {counted} counted evals"
             + ("" if whole else " (by its own code, on answers that differ from the status quo's)") + ", not known beforehand"]
    words.append(f"S = {known}: passes of its own that were known beforehand ({KNOWN_WORDS[len('known beforehand: '):].replace('&#39;', chr(39))})")
    if added:
        words.append(f"{added:.0f} of the N on evals where the status quo is silent or gets a worse verdict")
    if unprobed:
        words.append(f"{unprobed} of the N on answers that are constants nothing probes (they do not respond to any change of the question)")
    if constant:
        words.append(f"{constant} of its firm passes {'is' if constant == 1 else 'are'} one constant that no change of the question moved: on a null test that is the right answer, "
                     "and the fixture _nothing_happens gets it too")
    if twins:
        words.append(f"not its own: {twins} firm pass{'' if twins == 1 else 'es'} by its own code on answers identical to the status quo's")
    if lent:
        words.append(f"not its own: {lent} firm pass{'' if lent == 1 else 'es'} borrowed from another row")
    if table:
        words.append(f"not its own: {table} firm pass{'' if table == 1 else 'es'} looked up (a table, or the scored number stands in the row's files)")
    stated = _int((row.get("versus_reference") or {}).get("own_stated"))
    if stated:
        words.append(f"not included: {stated} answer{'s' if stated != 1 else ''} that pass{'' if stated != 1 else 'es'} only within the theory's own stated ±")
    line = f'<small class="also">{" · ".join(also)}</small>' if also else ""
    return (f'<td data-v="{new + 0.01 * known + 0.0001 * (added or 0):.4f}" class="ps own" title="{_esc("; ".join(words))}"><b class="n">{new}</b>'
            f'<span class="pl"> + </span><b class="s">{known}</b>{line}</td>')


STRIP_WORD = {"own": "passes of its own", "known": "passes only on answers known beforehand", "not-own": "passes, none of them its own",
              "no-pass": "answers, and passes nothing", "out": "out of scope: no answer"}
STRIP_CLASS = {"own": "sg", "known": "sk", "not-own": "ss", "no-pass": "sr", "out": "so"}


def _imported_cell(row, own_new=0):
    """The one 'imported' number of a row: the share of it that is someone else's, as a bar; both measures in the tooltip."""
    share, source = imported_share(row, own_new)
    sharing = row.get("sharing") if isinstance(row.get("sharing"), dict) else {}
    trace, lent, retyped = (_num(sharing.get(key)) for key in ("imported_share", "borrowed_share", "retyped_share"))
    meta = row.get("metadata") or {}
    lent_bits, length = _num(meta.get("borrowed_code_bits")), _length(row)
    words = []
    if trace is not None:
        words.append(f"from the trace of the lines that ran for its passing answers: {100 * trace:.0f}% imported or typed again"
                     + (f" ({100 * lent:.0f}% in files borrowed from other theories, {100 * retyped:.0f}% in its own files but run only for answers that are another row's)"
                        if lent is not None and retyped is not None else ""))
    else:
        words.append("no trace of its executed lines (it passes nothing on the counted evals, was not run with the line tracer, or one of its files could alter the trace)")
    if lent_bits is not None and length > 0:
        words.append(f"of its description length, {100 * lent_bits / length:.0f}% is borrowed code")
    if source == "length" and trace is not None:
        words.append("the trace saw none of the row's own lines although the row has passes of its own, so the number printed is the share of the description length")
    elif source == "length":
        words.append("the number printed is the share of the description length")
    if share is None:
        return f'<td class="ref" data-v="-1" title="{_esc("; ".join(words))}">–</td>'
    return (f'<td class="im" data-v="{share:.5f}" title="{_esc("the share of this row that is someone else&#39;s; ".replace("&#39;", chr(39)) + "; ".join(words))}"><b>{100 * share:.0f}%</b>'
            f'<span class="two"><i style="width:{100 - 100 * share:.1f}%"></i><u style="width:{100 * share:.1f}%"></u></span></td>')


def _shared_cell(row):
    """Lines shared between sectors, from the trace of executed lines.  The column is drawn only when some row has a value above zero."""
    sharing = row.get("sharing")
    note = ("a description of the implementation, reported by a line tracer that runs inside the theory&#39;s own process; not a measure of the idea")
    if not isinstance(sharing, dict):
        return ('<td class="ref" data-v="-1" title="not traced: this row was not run with the line tracer, passes nothing on the counted evals, '
                'or one of its files could alter the trace">–</td>')
    executed = _int(sharing.get("executed_bytes"))
    size = f"{executed / 1000.0:.1f} kB" if executed >= 1000 else f"{executed} B"
    sectors = ", ".join(str(sector) for sector in (sharing.get("sectors") or []))
    shared = _num(sharing.get("shared_core"))
    if shared is None:
        return (f'<td class="ref" data-v="-1" title="its passing answers lie in one sector ({_esc(sectors)}): there is nothing to share between sectors. {note}">–'
                f'<small>{size} ran, 1 sector</small></td>')
    return (f'<td data-v="{shared:.5f}" title="of the {executed:,} bytes of its code that ran for passing answers of its own ({_esc(sectors)}), '
            f'{_int(sharing.get("shared_bytes")):,} ran for two or more sectors. {note}"><b>{100 * shared:.0f}%</b><small>of {size} run</small></td>')


def shares_lines(rows):
    """Does any theory (not a fixture, not an off-the-shelf code) have passing answers of its own in two areas of physics that run
    through the same lines?"""
    return any(_is_theory(row) and isinstance(row.get("sharing"), dict) and (_num(row["sharing"].get("shared_core")) or 0.0) > 0 for row in rows)


def pass_kind(cell, whole=False):
    """What a firm pass counts as: 'own' (the row's own code, an answer of its own), 'known' (its own, on an eval whose author
    knew the answer), 'constant' (its own, one constant that no change of the question moved: the right answer to a null test,
    and the answer of a row that says 'nothing happens' to everything; not in N for any row), 'lookup' (a table, or the scored
    number stands in the row's files), 'identical' (its own code, the status quo's answer again) or 'borrowed' (another row's
    answer).  None for a cell that is not a firm pass.  The board says
    ('counts_as'); on an older board it is read from the flags ('whole': the status quo or a part of it, whose answers are the
    status quo's by construction and are counted in full)."""
    if not _firm(cell):
        return None
    if cell.get("counts_as") in PASS_KINDS:
        return cell["counts_as"]
    if not _own(cell):
        return "borrowed"
    if _known(cell):
        return "known"
    if not whole and cell.get("versus_reference") == "identical":
        return "identical"
    return "constant" if _unprobed(cell) else "own"


def same_as_status_quo(row, reference=None):
    """Does the row answer something, and is every one of its counted answers identical to the status quo's or borrowed from it?
    Not asked of the status quo or of its parts, whose answers are the status quo's by construction."""
    if row["theory"] == reference or _kind(row) in ("status-quo-part", "fixture"):
        return False
    versus = row.get("versus_reference") or {}
    return _int(versus.get("answers")) > 0 and _int(versus.get("identical")) == _int(versus.get("answers"))


def sector_strip(row, mine, sectors):
    """{area: 'own' | 'known' | 'not-own' | 'no-pass' | 'out'} over the areas of physics that have counted packs: the best a row
    does in each.  The board's own field where it has it, the tallies of the packs otherwise."""
    strip = row.get("sector_strip")
    if isinstance(strip, dict):
        return {sector: strip.get(sector) if strip.get(sector) in STRIP_WORD else "out" for sector in sectors}
    out = {}
    for sector in sectors:
        packs = [entry for pack, entry in (mine.get("packs") or {}).items() if sector_of(pack) == sector and entry.get("evals")]
        out[sector] = ("own" if any(entry["own"] for entry in packs) else "known" if any(entry["known"] for entry in packs)
                       else "not-own" if any(entry["same"] or entry["constant"] for entry in packs) else "no-pass" if any(entry["answered"] for entry in packs) else "out")
    return out


def _strip_cell(row, mine, sectors):
    """The areas of physics as a strip of small squares, one per area in a fixed order.  A unified theory would be green in every
    square; a stapled one is pale in every square.  The cell sorts by the number of areas with a pass of the row's own."""
    strip = sector_strip(row, mine, sectors)
    own = _int(row["areas_with_own_pass"]) if row.get("areas_with_own_pass") is not None else sum(1 for value in strip.values() if value == "own")
    title = "; ".join(f"{sector}: {STRIP_WORD[strip[sector]]}" for sector in sectors)
    return (f'<td class="sq" data-v="{own + 0.01 * sum(1 for value in strip.values() if value == "known"):.2f}" title="{_esc(title)}"><span class="strip">'
            + "".join(f'<i class="{STRIP_CLASS[strip[sector]]}"></i>' for sector in sectors) + "</span></td>")


def page_sectors(board):
    """The areas of physics that have counted packs, in the fixed order of the page."""
    sectors = board.get("sectors") or sorted({sector_of(pack) for pack in counted_packs(board)})
    return sorted(sectors, key=lambda sector: (SECTOR_ORDER.index(sector) if sector in SECTOR_ORDER else len(SECTOR_ORDER), sector))


def _away(sigma):
    """A distance in sigma as the worked example prints it: three significant figures, so that the printed value and error give
    the printed distance."""
    sigma = _num(sigma)
    if sigma is None:
        return "–"
    if sigma >= 100:
        digits = 2 - math.floor(math.log10(sigma))
        return f"{round(sigma, digits):,.0f} σ"
    return f"{sigma:.2f} σ" if sigma < 10 else f"{sigma:.1f} σ"


def economy_table(board, rows, tally, edge=()):
    """One row per theory: its one pass number, what it costs to describe, how much of it is someone else's, what it invokes,
    the ages of discovery, and its answers against the status quo's."""
    reference = board.get("reference")
    eras = [era for era in (board.get("eras") or []) if any(key == era for key, _, _, _ in ERAS)] or []
    if not eras:
        eras = [key for key, _, _, _ in ERAS if any(key in (row.get("eras") or {}) or key in tally.get(row["theory"], {}).get("eras", {}) for row in rows)]
    shared = shares_lines(rows)
    sectors = page_sectors(board)
    group = ['<th class="name"></th>', '<th colspan="2">passes of its own</th>', f'<th colspan="{3 if shared else 2}">what it costs to describe</th>', '<th>what it invokes</th>']
    if eras:
        group.append(f'<th colspan="{len(eras)}">firm passes of any kind, by age of discovery</th>')
    group.append('<th colspan="4">its answers against the status quo&#39;s</th>')
    head = ['<th class="name" data-sort="text">theory</th>',
            '<th data-sort="num" title="N + S. N (green): the passes of its own, the number on the chart: counted evals passed firmly by the row&#39;s own code and not known beforehand; '
            'for every row other than the status quo and its parts only on answers that differ from the status quo&#39;s. S (blue-grey): passes of its own that were known beforehand '
            '(the eval was added by someone who already knew this theory&#39;s answer). The small line under the sum names the firm passes that are not its own; hover over a cell for all of it. Sorts by N">N + S<br>'
            '<span>own + known beforehand</span></th>',
            '<th data-sort="num" title="the areas of physics that have counted packs, one square each, in this order: ' + _esc(", ".join(sectors)) + '. '
            'Green: the row has a pass of its own there. Blue-grey: only passes known beforehand. Pale: passes, none of them its own. Red: answers, and passes nothing. '
            'Dark: out of scope. A unified theory would be green in every square; a stapled one is pale in every square. Sorts by the number of green squares">areas<br>of physics</th>',
            '<th data-sort="num" title="description length: the compressed size of the code that runs, the row&#39;s own plus every borrowed file in full, plus its parameters and the numbers it fits at run time. In kilobits">description<br>length, kbit</th>',
            '<th data-sort="num" title="the share of the row that is someone else&#39;s: from the trace of the lines that ran for its passing answers, the share that sits in files borrowed from other theories '
            'or ran only for answers that are another row&#39;s; where there is no such trace, the share of the description length that is borrowed code. Hover over a cell for both">imported</th>']
    if shared:
        head.append('<th data-sort="num" title="lines shared between sectors: the share of the row&#39;s executed code that ran for passing answers of its own in two or more sectors of physics. '
                    'A description of the implementation, reported by a line tracer that runs inside the theory&#39;s own process; not a measure of the idea">lines shared<br>between sectors</th>')
    head.append('<th data-sort="num" title="unseen share: the part of the cosmic energy budget that the theory needs and nobody has observed directly (dark matter, dark energy, a medium...), '
                'as its own manifest states it, or as it inherits it by showing another theory&#39;s cosmology or galaxy answers (then: through whom). Hover for what it consists of">unseen share of<br>the cosmic energy</th>')
    for key, tag, years, what in ERAS:
        if key in eras:
            head.append(f'<th data-sort="num" class="erh" title="measurements first decided in the age of {_esc(what)} ({years}): firm passes of any kind out of the counted evals of that age; the bar says what kind they are">{AGE_NAME.get(key, key)}<br><span>{years}</span></th>')
    head += ['<th data-sort="num" title="counted evals the theory answers; the rest are out of scope">answers</th>',
             '<th data-sort="num" title="answers identical to the status quo&#39;s, borrowed or re-derived: consistency, not a result of this theory">answers identical to the<br>status quo&#39;s (passing or not)</th>',
             '<th data-sort="num" title="where both the row and the status quo answer, and the answers differ: how many get a better strict verdict than the status quo&#39;s answer. Not the same as a pass the status quo lacks: the better answer may be fitted to the same data">better verdict<br>where both answer</th>',
             '<th data-sort="num" title="answers that differ from the status quo&#39;s and get a worse strict verdict than the status quo&#39;s answer">worse<br>verdict</th>']
    body, previous = [], None
    plan = arranged(rows, tally, reference)
    for row, fold in plan:
        name, kind = row["theory"], _kind(row)
        versus = row.get("versus_reference") or {}
        mine = tally.get(name, {})
        counted = mine.get("counted") or _counted(row)
        cells = [_name_cell(row, name in edge, mostly_imported(row, reference, mine.get("N", 0)), same_as_status_quo(row, reference)),
                 _n_cell(row, mine, counted, reference), _strip_cell(row, mine, sectors)]
        meta = row.get("metadata") or {}
        length = _length(row)
        own_bits, lent_bits = _num(meta.get("own_code_bits")), _num(meta.get("borrowed_code_bits"))
        title = ""
        if own_bits is not None and lent_bits is not None and length > 0:
            title = (f' title="own code {_kbit(own_bits)} kbit + borrowed code {_kbit(lent_bits)} kbit (charged in full) + parameters and numbers fitted at run time '
                     f'{_kbit(max(0.0, length - own_bits - lent_bits))} kbit"')
        cells.append(f'<td class="dl" data-v="{length:.1f}"{title}><b>{_kbit(length)}</b></td>')
        cells.append(_imported_cell(row, mine.get("N", 0)))
        if shared:
            cells.append(_shared_cell(row))
        cells.append(_unseen_cell(row))
        for era in eras:
            cells.append(_era_cell(era, (mine.get("eras") or {}).get(era)))
        answers = _int(versus.get("answers", row.get("evals_answered", 0)))
        cells.append(f'<td data-v="{answers}">{answers}<span class="of">/{counted}</span></td>')
        if name == reference:
            cells.append('<td data-v="-1" colspan="3" class="ref">is the reference</td><td class="gone" data-v="-1"></td><td class="gone" data-v="-1"></td>')
        else:
            better, same, worse = (_int(versus.get(key)) for key in ("better", "same", "worse"))
            cells.append(f'<td data-v="{_int(versus.get("identical"))}">{_int(versus.get("identical"))}</td>')
            cells.append(f'<td data-v="{better}" title="of which with no caveat on either answer (such as approximate, fitted to the same data, or known beforehand): '
                         f'{_int(versus.get("better_unqualified"))}; answers that differ and get the same verdict: {same}"><span class="{"bt" if better else "of"}">{better}</span></td>')
            cells.append(f'<td data-v="{worse}"><span class="{"ws" if worse else "of"}">{worse}</span></td>')
        if fold is not None and (previous is None or previous[1] != fold):
            body.append(_block_row(row, previous and previous[0], reference, len(head))
                        + _fold_row("summary", fold, [other for other, block in plan if block == fold], tally, len(head)))
            previous = (row, fold)
        body.append(_block_row(row, previous and previous[0], reference, len(head)) + f'<tr class="k-{kind}{f" z z-summary-{fold}" if fold is not None else ""}">' + "".join(cells) + "</tr>")
        previous = (row, fold)
    return (_fold_boxes("summary", plan) + '<table class="summary sortable" id="summary"><thead><tr class="grp">' + "".join(group) + "</tr><tr>" + "".join(head) + "</tr></thead>\n<tbody>\n"
            + "\n".join(body) + "\n</tbody></table>")


def _pack_cell(pack_name, pack, mine=None, preview=False):
    """One cell of the table of packs: the firm passes of any kind of the row in that pack out of its counted evals, the stacked
    bar that says what kind they are (as in the age cells), and under it the closeness of the pack with out of scope = 0.  Last,
    the evals of the pack that are shown but not counted.  A pack the row does not answer at all is one dark hatched cell that
    says 'out of scope'."""
    mine = mine or {}
    shown = mine.get("shown") or {}
    tail, tail_title = "", ""
    if shown.get("evals"):
        if shown.get("answered"):
            tail = f'<small class="nc">not counted: {shown.get("firm", 0)} of {shown.get("answered", 0)} pass</small>'
        tail_title = (f"; shown, not counted: {shown.get('firm', 0)} firm pass{'es' if shown.get('firm', 0) != 1 else ''} of {shown.get('answered', 0)} answered "
                      f"({shown['evals']} such evals in the pack)")
    if not pack or not pack.get("evals"):
        if shown.get("evals"):
            title = f"{pack_name}: a preview, no eval of this pack is counted{tail_title}"
            if not shown.get("answered"):
                return f'<td class="pk o pv" data-v="-1" title="{_esc(title)}">out of scope{tail}</td>'
            return f'<td class="pk pv" data-v="{shown.get("firm", 0)}" title="{_esc(title)}">preview{tail}</td>'
        return '<td class="pk o" data-v="-1" title="no counted eval in this pack">out of scope</td>'
    evals, answered = int(pack.get("evals", 0)), int(pack.get("answered", 0))
    if mine.get("evals"):                                           # the kinds of its passes, from the cells
        own, known, constant, same = mine.get("own", 0), mine.get("known", 0), mine.get("constant", 0), mine.get("same", 0)
    else:                                                           # a board without cells: the pack's own totals
        known = _int(pack.get("PASS_selected"))
        own, constant, same = int(pack.get("PASS", 0)) - known, 0, 0
    closeness = _num(pack.get("closeness")) or 0.0
    same += constant                                                # below, 'same' is every firm pass that is neither own nor known; the bar keeps the constants apart
    title = (f"{pack_name}: {evals} counted evals. Firm passes of any kind: {own + known + same}. Of its own: {own}; of its own, known beforehand: {known}; "
             f"a constant answer where a constant passes: {constant}; identical to the status quo's, borrowed or looked up: {same - constant}; "
             f"answered and not a firm pass: {max(0, answered - own - known - same)}; out of scope: {evals - answered}. "
             f"Closeness {100 * closeness:.1f}% of the bits of this pack (out of scope counts as zero)")
    if _num(pack.get("distinct_closeness")) is not None:
        title += f"; with only the answers that differ from the status quo's: {100 * max(0.0, _num(pack.get('distinct_closeness'))):.1f}%"
    if own + known + same > 0 and closeness < 0.2:
        title += ("; the closeness of a pack weights each eval by how much it measures (its bits), and the evals this row passes carry a small part of what the pack measures"
                  + (f": {_num(pack.get('matched')):,.0f} of {_num(pack.get('available')):,.0f} bits" if _num(pack.get("matched")) is not None and _num(pack.get("available")) else ""))
    title += tail_title
    if answered == 0:
        return f'<td class="pk o" data-v="-1" title="{_esc(title)}">out of scope<small>0 of {evals}</small>{tail}</td>'
    bar = _stack(own, same - constant, known, max(0, answered - own - known - same), evals - answered, evals, constant)
    return (f'<td class="pk" data-v="{own + 0.9 * known + 0.5 * same + 0.001 * closeness:.5f}" title="{_esc(title)}"><b>{own + known + same}</b><span class="of">/{evals}</span>{bar}'
            f'<small>closeness {_percent(closeness)}%</small>{tail}</td>')


def _stack(own, same, known, failed, out, evals, constant=0):
    """The stacked bar of a cell: what became of the counted evals it stands for, left to right: firm passes of the row's own;
    its own and known beforehand; a constant answer on a question where a constant passes; firm passes that are identical to
    the status quo's, borrowed or looked up; answered and not a firm pass; out of scope."""
    return '<span class="stk">' + "".join(f'<i class="{css}" style="width:{100.0 * number / evals:.1f}%"></i>'
                                            for css, number in (("sg", own), ("sk", known), ("sc", constant), ("ss", same), ("sr", failed), ("so", out)) if number) + "</span>"


def pack_table(board, rows, tally):
    """One row per theory by sector and pack, in the order of the first table: per pack the firm passes of any kind, what kind
    they are, and the closeness of the pack.  The packs stand under their sector.  No mean over the sectors is printed here: the
    one pass number of a row is N, and the strip of areas of the first table says where it passes."""
    counted = counted_packs(board)
    grouped = sectors_with_packs(board, all_packs(board))
    packs = [pack for _, members in grouped for pack in members]
    reference = board.get("reference")
    sectors = page_sectors(board)
    group = ['<th class="name"></th>']
    # A sector whose packs are all previews is shown and is not one of the areas that are counted: its band says so.
    group += [f'<th colspan="{len(members)}" class="sec">{_esc(sector)}</th>' if sector in sectors else
              f'<th colspan="{len(members)}" class="sec pv" title="every pack of this sector is a preview: no eval of it is counted yet">{_esc(sector)} <span>(preview)</span></th>'
              for sector, members in grouped]
    head = ['<th class="name" data-sort="text">theory</th>']
    for pack in packs:
        preview = pack not in counted
        head.append(f'<th data-sort="num" class="pkh{" pv" if preview else ""}"{" title=&quot;a preview: no eval of this pack is counted yet&quot;" if preview else ""}>{_esc(pack).replace("electromagnetism", "electro&shy;magnetism")} '
                    f'<a href="#pack-{_esc(pack)}" title="to the evals of this pack on the full board">↓</a>{"<br><span>preview</span>" if preview else ""}</th>')
    body, previous = [], None
    plan = arranged(rows, tally, reference)
    for row, fold in plan:
        name, kind = row["theory"], _kind(row)
        mine = tally.get(name, {})
        cells = [_name_cell(row, imported=mostly_imported(row, reference, mine.get("N", 0)), same=same_as_status_quo(row, reference))]
        cells += [_pack_cell(pack, (row.get("packs") or {}).get(pack), (mine.get("packs") or {}).get(pack), pack not in counted) for pack in packs]
        if fold is not None and (previous is None or previous[1] != fold):
            body.append(_block_row(row, previous and previous[0], reference, len(head))
                        + _fold_row("packs", fold, [other for other, block in plan if block == fold], tally, len(head)))
            previous = (row, fold)
        body.append(_block_row(row, previous and previous[0], reference, len(head)) + f'<tr class="k-{kind}{f" z z-packs-{fold}" if fold is not None else ""}">' + "".join(cells) + "</tr>")
        previous = (row, fold)
    return (_fold_boxes("packs", plan) + '<table class="summary sortable" id="packs"><thead><tr class="grp">' + "".join(group) + "</tr><tr>" + "".join(head) + "</tr></thead>\n<tbody>\n"
            + "\n".join(body) + "\n</tbody></table>")


# ---------------------------------------------------------------------------------------------------------------
# by age of discovery; one question, worked; how to add a theory

AGE_NAME = {"newton": "Newton", "electric": "electricity", "einstein": "Einstein", "nuclear": "nuclear", "modern": "modern"}
# The columns of the matrix of ages: the status quo, its parts that answer anything, these names (those not on the board are
# skipped), and the other theories with the most passes of their own.
AGE_COLUMNS = ["newton"]
AGE_LEADERS = 3                                                     # how many theories with the most passes of their own are added


def ages_table(board, rows, tally):
    """(table, sentence): one row per age of discovery, one column per theory of a short list; each cell the firm passes of any
    kind out of the counted evals of that age, with the bar of what kind they are, as in the first table.  The sentence names the
    two columns that were added by a rule, with their N.  ('', '') on a board without ages."""
    reference = board.get("reference")
    eras = [item for item in ERAS if item[0] in (board.get("eras") or [])]
    by_name = {row["theory"]: row for row in rows}
    if not eras or reference not in by_name:
        return "", ""
    # The status quo, its parts that answer anything, newton, and the theories with the most passes of their own.  The rows this
    # repository was built around are not columns here (their firm passes of any kind would stand beside the status quo's in the
    # one table where a reader compares columns); each has its line of ages on its card.
    columns = [reference] + [row["theory"] for row in rows if _kind(row) == "status-quo-part" and any(entry.get("answered") for entry in tally[row["theory"]]["eras"].values())]
    columns += [name for name in AGE_COLUMNS if name in by_name and name not in columns]
    others = sorted((row["theory"] for row in rows if _is_theory(row) and _kind(row) != "status-quo-part" and row["theory"] not in columns
                     and row["theory"] not in FEATURED and tally[row["theory"]]["N"] > 0),
                    key=lambda name: (-tally[name]["N"], name))[:AGE_LEADERS]
    columns += others
    head = ['<th class="name">age of discovery</th>']
    for name in columns:
        row = by_name[name]
        what = "the status quo" if name == reference else "a part of the status quo" if _kind(row) == "status-quo-part" else "built here" if row.get("built_here") else _kind(row)
        head.append(f'<th class="agh" title="{_esc(row.get("summary", ""))}"><span class="dot" style="background:{KIND_COLOUR[_kind(row)]}"></span>{_esc(name)}<span>{what}</span></th>')
    body = []
    for key, _, years, what in eras:
        evals = max([(tally[name]["eras"].get(key) or {}).get("evals", 0) for name in columns] + [0])
        cells = [f'<th class="name">{AGE_NAME.get(key, key)}, {years}<small>{_esc(what)} · {evals} counted eval{"" if evals == 1 else "s"}</small></th>']
        cells += [_era_cell(key, tally[name]["eras"].get(key)) for name in columns]
        body.append("<tr>" + "".join(cells) + "</tr>")
    cells = ['<th class="name">all ages</th>']
    for name in columns:
        mine = [entry for entry in tally[name]["eras"].values() if entry.get("evals")]
        cells.append(_era_cell("all ages", {field: sum(entry.get(field, 0) for entry in mine) for field in ("evals", "answered", "own", "known", "constant", "same")}))
    body.append('<tr class="sum">' + "".join(cells) + "</tr>")
    note = ""
    if others:
        note = ("The last " + (f"{len(others)} columns are the other theories with the most passes of their own: " if len(others) > 1 else "column is the other theory with the most passes of its own: ")
                + "; ".join(f'<i>{_esc(name)}</i> (N = {tally[name]["N"]})' for name in others) + ".")
    return ('<table class="summary ages" id="ages"><thead><tr>' + "".join(head) + "</tr></thead>\n<tbody>\n" + "\n".join(body) + "\n</tbody></table>"), note


EXAMPLE_EVAL = "gravity/mercury-perihelion"


def _example_from_files(board, eval_id=EXAMPLE_EVAL):
    """The worked example for a board that does not carry one ('worked_example'): the question from the eval's own file and each
    theory's number from results/, where those files exist.  The measured value is in neither; it is then left out."""
    entry = next((item for item in board.get("evals") or [] if item["id"] == eval_id), None)
    manifest = paths.EVALS / eval_id / "eval.yaml"
    if entry is None or not manifest.is_file():
        return None
    lines = manifest.read_text(encoding="utf-8").splitlines()
    start = next((index for index, line in enumerate(lines) if line.startswith("question:")), None)
    if start is None:
        return None
    question = [lines[start].split(":", 1)[1].strip(" >|")]
    for line in lines[start + 1:]:
        if line and not line.startswith((" ", "\t")):
            break
        question.append(line.strip())
    answers = {}
    for row in board.get("theories", []):
        cell = (board.get("cells") or {}).get(f'{row["theory"]}::{eval_id}')
        if not _answered(cell):
            continue
        value = None
        try:
            with open(paths.RESULTS / row["theory"] / (eval_id.replace("/", "__") + ".json"), encoding="utf-8") as handle:
                case = next(iter((json.load(handle).get("answers") or {}).values()), None)
            value = _num(next(iter(case.values()), None)) if isinstance(case, dict) else None
        except (OSError, ValueError):
            pass
        answers[row["theory"]] = {"value": value, "verdict": cell.get("verdict"), "sigma": cell.get("sigma")}
    return {"eval": eval_id, "title": entry.get("title"), "question": " ".join(" ".join(question).split()), "answers": answers}


def _figure(value, error=None):
    """A number as the worked example prints it: to the decimals of the error's third significant figure when there is an error
    (42.98069 beside an error of 0.00342), to six significant figures otherwise."""
    value, error = _num(value), _num(error)
    if value is None:
        return "–"
    if error is not None and 0 < error < 1e6:
        decimals = max(0, 2 - math.floor(math.log10(error)))
        return f"{value:,.{decimals}f}" if value else "0"
    return f"{value:,.6g}"


QUALIFIERS = ("approximate", "restated", "in-sample", "implied", "lookup-like", "fits-many-numbers", "selected", "carries-answer", "changed-after-data",
              "circular-pair")


def beyond(board, rows, tally):
    """[(row, number, [titles of the evals])]: the rows with firm passes of their own that the status quo lacks, the most first.
    The number is the board's (versus_reference.distinct_firm_pass); the evals are found again from the cells (a firm pass by own
    code, not known beforehand, on an eval where the status quo is silent or gets a worse verdict, with no caveat on the
    answer) and are named only when that search finds exactly as many as the board counts."""
    reference = board.get("reference")
    cells = board.get("cells") or {}
    out = []
    for row in rows:
        number = adds(row, reference) or 0.0
        if number <= 0:
            continue
        found = []
        for entry in board.get("evals") or []:
            cell = cells.get(f'{row["theory"]}::{entry["id"]}')
            if (entry.get("counts", True) and _firm(cell) and _own(cell) and not cell.get("not_its_own")
                    and cell.get("versus_reference") in ("better", "reference_silent") and not any(flag in QUALIFIERS for flag in (cell.get("flags") or []))):
                found.append(str(entry.get("title") or entry["id"]))
        out.append((row, number, found if len(found) == round(number) else []))
    return sorted(out, key=lambda item: (-item[1], item[0]["theory"]))


def beyond_box(board, rows, tally):
    """The box 'Beyond the status quo': in words, which theories pass something the status quo does not, and on which question.
    Fixtures and off-the-shelf codes are not theories; what they would show is one grey line."""
    found = beyond(board, rows, tally)
    theories = [(row, number, titles) for row, number, titles in found if _is_theory(row)]
    marks = [(row, number) for row, number, _ in found if not _is_theory(row)]
    if theories:
        text = ("Passes something the status quo does not: "
                + "; ".join(f'<b>{_esc(row["theory"])}</b> {number:.0f}' + (f' ({_esc("; ".join(titles))})' if titles else "") for row, number, titles in theories) + ". Nobody else.")
    else:
        text = "No theory passes something the status quo does not."
    aside = ("<p class=\"meta\">Not theories, for reference: " + ", ".join(f'{_esc(row["theory"])} {number:.0f}' for row, number in marks)
             + " (a lookup table or a table of constants passes where the status quo takes the number as an input).</p>" if marks else "")
    return ('<div class="example beyond"><h3>Beyond the status quo: passes something the status quo does not, with nothing fitted to the same data</h3>'
            f'<p>{text}</p><p class="meta">Counted here: firm passes of a row&#39;s own on evals where the status quo is silent or gets a worse verdict; '
            f'not borrowed, not fitted to the same data, not known beforehand. A better verdict on data a row was fitted to is not counted here; the first table counts it under “better verdict”.</p>{aside}</div>')


FEATURED_WORDS = {"fluid4d": "built in this repository", "asymmetric-tensor-fork": "a fork of asymmetric-tensor, made in this repository",
                  "asymmetric-tensor": "one collaborator&#39;s manuscripts, kept untouched",
                  "_patchwork": "a fixture: published theories stapled together, with no idea behind it"}
BELL_EVAL = "quantum/bell-chsh"
SLIT_EVAL, DIP_EVAL = "quantum/double-slit-electrons", "quantum/hom-quantum-dot"
# The row's own papers, linked at the foot of its card (files that do not exist are skipped).
CARD_LINKS = {"fluid4d": ["README.md", "LEDGER.md", "docs/KNOBS.md"], "asymmetric-tensor-fork": ["README.md", "LEDGER.md", "ROADMAP.md", "STRESS_TEST.md"],
              "asymmetric-tensor": ["README.md"], "_patchwork": ["README.md"]}


def _sigma(value):
    value = _num(value)
    return "?" if value is None else "more than 1,000σ" if value >= 1000 else f"{value:.0f}σ" if value >= 100 else f"{value:.1f}σ"


def featured_box(board, rows, tally):
    """The box 'The rows this repository was built around': one card each for fluid4d, the fork of asymmetric-tensor, the
    collaborator's asymmetric-tensor, and beside them the fixture _patchwork (what stapling published theories together gets).
    Every number and every sentence is computed from the board; the links at the foot of a card lead to the row's own papers."""
    reference = board.get("reference")
    by_name = {row["theory"]: row for row in rows}
    names = [name for name in FEATURED + ["_patchwork"] if name in by_name]
    if not any(name in by_name for name in FEATURED):
        return ""
    cells = board.get("cells") or {}
    counts = {entry["id"]: entry.get("counts", True) for entry in board.get("evals") or []}
    counted = [eval_id for eval_id, yes in counts.items() if yes]
    short = lambda eval_id: eval_id.split("/", 1)[-1]                # noqa: E731
    cards = []
    for name in names:
        row, mine = by_name[name], tally.get(name, {})
        whole = name == reference or _kind(row) == "status-quo-part"
        firm, known, own = mine.get("any", 0), mine.get("S", 0), mine.get("N", 0)
        # The same definition as the column 'worse verdict' of the first table: answers that differ from the status quo's and get
        # a worse strict verdict, the furthest from the measurement first.
        worse = sorted(((_num(cells[f"{name}::{eval_id}"].get("sigma")) or 0.0, eval_id) for eval_id in counted
                        if (cells.get(f"{name}::{eval_id}") or {}).get("versus_reference") == "worse"), reverse=True)
        passes = [eval_id for eval_id in counted if _answered(cells.get(f"{name}::{eval_id}")) and pass_kind(cells[f"{name}::{eval_id}"], whole) == "own"]
        fitted = {eval_id for eval_id in passes if "in-sample" in (cells[f"{name}::{eval_id}"].get("flags") or [])}
        unseen = _num(row.get("unseen_share"))
        share, source = imported_share(row, own)
        ages = "".join(f'<span>{AGE_NAME.get(key, key)} ' + (f'<b>{entry["own"] + entry["known"] + entry["constant"] + entry["same"]}</b>' if entry["answered"] else "–") + f'/{entry["evals"]}'
                       + _stack(entry["own"], entry["same"], entry["known"], max(0, entry["answered"] - entry["own"] - entry["known"] - entry["constant"] - entry["same"]),
                                entry["evals"] - entry["answered"], entry["evals"], entry["constant"]) + "</span>"
                       for key, _, _, _ in ERAS for entry in [mine.get("eras", {}).get(key)] if entry and entry.get("evals"))
        facts = [("firm passes of any kind", f"{firm} of {mine.get('counted', len(counted))}"),
                 ("of which its own (N)", f"<b>{own}</b>"),
                 ("its own, known beforehand (S)", f"{known}"),
                 ("a constant, where a constant passes", f"{mine.get('constant', 0)}"),
                 ("identical to the status quo&#39;s, borrowed or looked up", f"{mine.get('same', 0)}"),
                 ("description length", f"{_kbit(_length(row))} kbit"),
                 ("imported", "not known" if share is None else f"{100 * share:.0f}% of the code that ran" if source == "trace" else f"{100 * share:.0f}% of the description length"),
                 ("unseen share of the cosmic energy", "not stated" if unseen is None else f"{100 * min(1.0, max(0.0, unseen)):.0f}%")]
        failing = (f"on {len(worse)} counted eval{'' if len(worse) == 1 else 's'}: " + ", ".join(f"{_esc(short(eval_id))} ({_sigma(sigma)})" for sigma, eval_id in worse[:5])
                   + (f" and {len(worse) - 5} more" if len(worse) > 5 else "") + ".") if worse else "on no counted eval."
        passing = (", ".join(_esc(short(eval_id)) + (" (fitted to these data)" if eval_id in fitted else "") for eval_id in passes[:8])
                   + (f" and {len(passes) - 8} more" if len(passes) > 8 else "") + ".") if passes else "none."
        links = " · ".join(f'<a href="theories/{_esc(name)}/{_esc(file)}">{_esc(file)}</a>' for file in CARD_LINKS.get(name, []) if (paths.THEORIES / name / file).is_file())
        cards.append(f'<div class="card" style="border-top-color:{KIND_COLOUR[_kind(row)]}"><h3>{_esc(name)}</h3><p class="what">{FEATURED_WORDS.get(name, "")}</p>'
                     '<table>' + "".join(f"<tr><th>{label}</th><td>{value}</td></tr>" for label, value in facts) + "</table>"
                     f'<p><b>Worse verdict than the status quo</b> {failing}</p><p><b>Passes of its own:</b> {passing}</p>'
                     + (f'<p class="ages5" title="firm passes of any kind out of the counted evals of each age; the bar says what kind they are">firm passes of any kind by age: {ages}</p>' if ages else "")
                     + (f'<p class="links">Its own papers: {links}</p>' if links else "") + "</div>")
    # Two sentences under the cards: the Bell test of the two rows built here; the double slit and the two-photon dip.
    built = [name for name in FEATURED if name in by_name and by_name[name].get("built_here")]
    bell = [(name, (cells.get(f"{name}::{BELL_EVAL}") or {})) for name in built]
    sentences = []
    if len(built) >= 2 and all(cell.get("verdict") == "FAIL" for _, cell in bell):
        local = all("local" in str(_stance(by_name[name], "entanglement")[0] or "") for name in built)
        sentences.append(("Both rows built here treat matter as a local medium and fail the Bell tests" if local else "Both rows built here fail the Bell tests")
                         + f" ({short(BELL_EVAL)}: " + ", ".join(f"{_esc(name)} {_sigma(cell.get('sigma'))}" for name, cell in bell) + ").")
    aside = lambda eval_id: "" if counts.get(eval_id, True) else "; shown, not counted"      # noqa: E731
    slit, dip = cells.get(f"classical-particle::{SLIT_EVAL}") or {}, cells.get(f"classical-wave-light::{DIP_EVAL}") or {}
    parts = ([f"a classical particle fails the double slit with electrons ({_sigma(slit.get('sigma'))}{aside(SLIT_EVAL)})"] if slit.get("verdict") == "FAIL" else []) \
        + ([f"a classical wave fails the two-photon dip ({_sigma(dip.get('sigma'))}{aside(DIP_EVAL)})"] if dip.get("verdict") == "FAIL" else [])
    if parts:
        says = {"p": "passes", "m": "passes marginally", "t": "is in tension on", "f": "fails", "r": "answers part of", "e": "gives an error on", "o": "does not answer", "u": "is not scored on"}
        quo = [(label, cells.get(f"{reference}::{eval_id}")) for label, eval_id, cell in (("the double slit", SLIT_EVAL, slit), ("the two-photon dip", DIP_EVAL, dip)) if cell.get("verdict") == "FAIL"]
        if len(quo) == 2 and all(classify(cell) == "p" for _, cell in quo):
            end = "the status quo passes both"
        else:
            end = "the status quo " + " and ".join(f"{says[classify(cell)]} {label}" + (f" ({_sigma(cell.get('sigma'))})" if classify(cell) in "tf" else "") for label, cell in quo)
        text = " and ".join(parts) + "; " + end + "."
        sentences.append(text[0].upper() + text[1:])
    return ('<h2 id="h-featured">The rows this repository was built around</h2>'
            '<p class="meta">Sigma (σ) is the distance between an answer and the measurement in units of the measurement&#39;s error. '
            'The same numbers stand in the tables below; these rows are never folded away there.</p>'
            f'<div class="cards">{"".join(cards)}</div>' + "".join(f'<p class="verdict">{sentence}</p>' for sentence in sentences))


def worked_example(board, rows):
    """One question, the measurement, and four answers with their verdicts, so that a first-time reader sees what a cell of the
    board is: the status quo, newton, general-relativity, and the last in alphabetical order of the other theories that answer it."""
    example = board.get("worked_example")
    if not isinstance(example, dict) or not isinstance(example.get("answers"), dict):
        example = _example_from_files(board)
    if not example or not example.get("answers"):
        return ""
    eval_id = str(example.get("eval") or EXAMPLE_EVAL)
    reference = board.get("reference")
    on_board = {row["theory"] for row in rows}
    answers = {name: answer for name, answer in example["answers"].items() if isinstance(answer, dict) and name in on_board}
    others = sorted(name for name in answers if _is_theory_name(name) and name not in ("newton", "general-relativity", reference))
    chosen = [name for name in (reference, "newton", "general-relativity") if name in answers] + others[-1:]
    if not chosen:
        return ""
    lines = []
    for name in chosen:
        answer = answers[name]
        cell = (board.get("cells") or {}).get(f"{name}::{eval_id}") or {"verdict": answer.get("verdict"), "marginal": None}
        css = classify(cell)
        sigma = answer.get("sigma") if answer.get("sigma") is not None else cell.get("sigma")
        lines.append(f'<tr><th>{_esc(name)}</th><td>{_figure(answer.get("value"), example.get("error"))}</td><td>{_away(sigma)}</td><td class="{css}">{SIGN[css]} {_esc(CLASS_WORD[css])}</td></tr>')
    measured, error, unit = _num(example.get("measured")), _num(example.get("error")), str(example.get("unit") or "")
    measurement = ""
    if measured is not None:
        measurement = (f'<p><b>The measurement.</b> {_figure(measured, error)}' + (f" ± {_figure(error, error)}" if error is not None else "") + f" {_esc(unit)}. No theory is shown it.</p>")
    return (f'<div class="example"><h3>One question, worked: <code>{_esc(eval_id)}</code></h3>'
            f'<p><b>The question.</b> {_esc(example.get("question") or example.get("title") or "")}</p>{measurement}'
            f'<table class="ex"><tr><th>theory</th><th>its answer{", " + _esc(unit) if unit else ""}</th><th>distance from the measurement</th><th>verdict</th></tr>'
            + "".join(lines) + '</table>'
            '<p class="meta">Each line is one cell of <a href="#h-board">the full board</a>: the sign and the colour of a cell are this verdict. '
            'σ is the distance between the answer and the measurement in units of the measurement&#39;s error.</p></div>')


def add_your_own(rows, tally, folder=None):
    """The box 'Add your own theory': where the instructions are, and the command line of the smallest theory on the board that
    has a pass of its own (one that differs from the status quo's answer), read from its manifest."""
    folder = paths.THEORIES if folder is None else folder
    command, smallest = "", None
    for row in sorted((row for row in rows if _is_theory(row) and tally.get(row["theory"], {}).get("own_new", 0) > 0), key=lambda row: (_length(row), row["theory"])):
        manifest = folder / row["theory"] / "theory.yaml"
        if not manifest.is_file():
            continue
        found = re.search(r"^command:\s*(.+)$", manifest.read_text(encoding="utf-8"), flags=re.M)
        if found:
            command = " ".join(part.strip(" '\"") for part in found.group(1).strip().strip("[]").split(","))
            smallest = row["theory"]
            break
    started = (f' The smallest theory here with a pass of its own, <code>theories/{_esc(smallest)}</code>, is started by one line of its manifest: '
               f'<code>command: {_esc(command)}</code>.' if smallest else "")
    return ('<div class="example add"><h3>Add your own theory</h3>'
            f'<p>A theory is any program that reads the questions as lines of JSON and writes its answers back. It never sees the measurements.{started}</p>'
            '<p>How to write one: <a href="docs/WRITING_A_THEORY.md">docs/WRITING_A_THEORY.md</a>. Then <code>./pe run -t your-theory</code> puts it on this board.</p></div>')


# ---------------------------------------------------------------------------------------------------------------
# stances and badges: not scored

def _stance(row, key):
    """(value, because) of one stance; (None, None) if the row does not state it."""
    value = (row.get("stances") or {}).get(key)
    if isinstance(value, dict):
        return value.get("value"), value.get("because")
    return value, None


def _dimensions(row):
    """The number of spacetime dimensions a row states, as an integer, or None ('3+1' is 4; of several numbers the first)."""
    value, _ = _stance(row, "spacetime_dimensions")
    if value is None or isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return int(value)
    text = str(value)
    match = re.search(r"(\d+)\s*\+\s*(\d+)", text)
    if match:
        return int(match.group(1)) + int(match.group(2))
    numbers = [int(number) for number in re.findall(r"\d+", text)]
    if len(numbers) == 1 and "time" in text and "spacetime" not in text:
        return numbers[0] + 1                                       # '3 space + time'
    return numbers[0] if numbers else None                         # of several numbers the first: '10 (11 at strong coupling), of which 6 are compact'


def stances_table(rows):
    """What each theory says where no eval here decides.  A stance is not scored; the cell is the row's own word, the tooltip its reason."""
    keys = list(STANCES)
    known = {key for key, _ in keys}
    extra = sorted({str(key) for row in rows for key in (row.get("stances") or {}) if key not in known})
    keys += [(key, key.replace("_", " ")) for key in extra]
    stating = [row for row in rows if any(_stance(row, key)[0] is not None for key, _ in keys)]
    if not stating:
        return ""
    # The rows the page is about are listed even when they state nothing, and stand right after the status quo and its parts.
    stating = [row for row in rows if row in stating or row["theory"] in FEATURED]
    leading = [row for row in stating if _kind(row) in ("status-quo", "status-quo-part")]
    stating = leading + [row for name in FEATURED for row in stating if row["theory"] == name] + [row for row in stating if row not in leading and row["theory"] not in FEATURED]
    head = (['<th class="name">theory</th>',
             '<th title="the part of the cosmic energy budget that the theory needs and nobody has observed directly, as its manifest states it or as it '
             'inherits it by showing another theory&#39;s cosmology or galaxy answers (then: through whom)">unseen share of<br>the cosmic energy</th>']
            + [f"<th>{_esc(label)}</th>" for _, label in keys])
    body, cut = [], []
    for row in stating:
        cells = [_name_cell(row), _unseen_cell(row)]
        for key, label in keys:
            value, because = _stance(row, key)
            if value is None:
                cells.append('<td class="ns" title="the manifest of this row does not state this">–</td>')
                continue
            text = str(value).replace("-", " ").replace("_", " ") if not isinstance(value, (int, float)) else str(value)
            text = " ".join(text.split())
            because = " ".join(str(because).split()) if because else "no reason given in the manifest"
            quiet = " na" if text.strip() == "not addressed" else ""
            if len(text) > STANCE_LENGTH:                           # a long answer is cut; the whole of it is in the tooltip and under the table
                cut.append(f'<li><b>{_esc(row["theory"])}</b>, {_esc(label)}: {_esc(text)}</li>')
                short = text[:STANCE_LENGTH].rsplit(" ", 1)[0].rstrip(" ,;:(")
                cells.append(f'<td class="st cut" title="{_esc(row["theory"])}: {_esc(text)} — {_esc(because)}">{_esc(short)} …</td>')
            else:
                cells.append(f'<td class="st{quiet}" title="{_esc(row["theory"])}: {_esc(because)}">{_esc(text)}</td>')
        body.append(f'<tr class="k-{_kind(row)}{" ft" if row["theory"] in FEATURED else ""}">' + "".join(cells) + "</tr>")
    full = (f'\n<details class="how cut"><summary>The {len(cut)} answer{"" if len(cut) == 1 else "s"} that {"is" if len(cut) == 1 else "are"} cut short above (…), in full</summary>'
            '<ul class="gloss">' + "".join(cut) + "</ul></details>" if cut else "")
    silent = [row["theory"] for row in stating if not any(_stance(row, key)[0] is not None for key, _ in keys)]
    if silent:                                                      # a row the page is about that states nothing: one sentence under the table
        full = ('\n<p class="meta cut">' + _esc(", ".join(silent)) + f' state{"s" if len(silent) == 1 else ""} nothing here'
                + (": the collaborator&#39;s row is kept untouched." if silent == ["asymmetric-tensor"] else ".") + "</p>") + full
    return '<table class="summary stances" id="stances"><thead><tr>' + "".join(head) + "</tr></thead>\n<tbody>\n" + "\n".join(body) + "\n</tbody></table>" + full


BADGE_RULES = ("A row built in this repository cannot win a badge marked “published rows only”. A badge that reads stances, or what a theory invokes, "
               "is awarded among the theories that have stated them.")


def _cut(text, length):
    """The text, cut at a word when it is longer than the length, with '…' where it was cut."""
    text = " ".join(str(text).split())
    return text if len(text) <= length else text[:length].rsplit(" ", 1)[0].rstrip(" ,;:(") + " …"


def badges(board, rows, tally):
    """Light-hearted awards, each computed from the board by the rule printed under it.  [(title, who, rule)] as HTML strings.

    The rules of the rules (reviewer PG7): a row built here cannot win a badge that reads as praise, because its builder also
    chose what it declines, borrows and states; a badge that sorts on stances or invokes waits until every theory has filled them
    in, because otherwise it ranks who has been asked; and when a row built here wins an unflattering one, the first row that
    was not built here is named next to it."""
    reference = board.get("reference")
    real = [row for row in rows if _is_theory(row)]
    rivals = [row for row in real if row["theory"] != reference and _kind(row) != "status-quo-part"]
    unsaid = {"stances": sum(1 for row in real if not row.get("stances")), "invokes": sum(1 for row in real if _num(row.get("unseen_share")) is None)}
    waiting = {"stances": "stated their stances", "invokes": "said what they invoke"}

    def name(row):
        return f'<b>{_esc(row["theory"])}</b>' + (' <small>(built here)</small>' if row.get("built_here") else "")

    def award(title, rule, candidates, key, show, praise=False, needs=None):
        if praise:
            candidates = [row for row in candidates if not row.get("built_here")]
            rule += " Published rows only."
        ranked = [(key(row), row) for row in candidates]
        ranked = sorted([item for item in ranked if item[0] is not None], key=lambda item: item[0], reverse=True)
        best = ranked[0][0] if ranked else None
        winners = [row for value, row in ranked if value == best]
        who = ", ".join(name(row) for row in winners[:3]) + (f" and {len(winners) - 3} more" if len(winners) > 3 else "")
        who += f': {show(winners[0])}' if winners else ""
        if not ranked:
            return title, '<span class="nobody">nobody yet</span>', rule
        if needs and unsaid[needs]:                                 # awarded among the theories that have said; how many have not is under it
            who += f'<span class="unsaid">({unsaid[needs]} theories have not {waiting[needs]})</span>'
        others = [row for value, row in ranked if value != best]
        notes = []
        if any(row.get("built_here") for row in winners):
            published = next((row for value, row in ranked if not row.get("built_here")), None)
            if published is not None and published not in winners:
                notes.append(f'The winner was built in this repository; the first row that was not: {name(published)}, {show(published)}.')
            elif published is None:
                notes.append("Every candidate was built in this repository.")
        elif others and len(winners) == 1:                          # after a tie a runner-up says nothing
            notes.append(f"Runner-up: {name(others[0])}, {show(others[0])}.")
        return title, who, rule + (" " + " ".join(notes) if notes else "")

    def own(row):
        return tally.get(row["theory"], {}).get("own_new", 0)

    def versus(row, key):
        return _int((row.get("versus_reference") or {}).get(key))

    def unseen(row):
        share = _num(row.get("unseen_share"))
        return None if share is None else min(1.0, max(0.0, share))

    def fiction(row):
        allowed = _stance(row, "faster_than_light_signals")[0] == "allowed"
        dimensions = _dimensions(row) or 0
        return (int(allowed), dimensions) if allowed or dimensions > 4 else None

    def show_fiction(row):
        parts = (["faster-than-light signals allowed"] if _stance(row, "faster_than_light_signals")[0] == "allowed" else [])
        if (_dimensions(row) or 0) > 4:
            parts.append(f"{_dimensions(row)} spacetime dimensions")
        return ", ".join(parts)

    def sober(row):
        if _stance(row, "faster_than_light_signals")[0] != "forbidden" or _dimensions(row) != 4 or unseen(row) is None:
            return None
        return -unseen(row)

    return [
        award("Least likely to get you fired if you pretend to believe it",
              "Most passes of its own (N).",
              real, lambda row: own(row) or None,
              lambda row: f"{own(row)} of {tally.get(row['theory'], {}).get('counted', 0)}", praise=True),
        award("Most science fiction",
              "Allows faster-than-light signals; then the most spacetime dimensions above four.",
              real, fiction, show_fiction, needs="stances"),
        award("Least science fiction",
              "Forbids faster-than-light signals, keeps four dimensions, invokes the smallest unseen share.",
              real, sober, lambda row: f"four dimensions, no faster-than-light signals, {100 * unseen(row):.0f}% unseen", praise=True, needs="stances"),
        award("Most boring",
              f"Largest share of answers identical to the status quo&#39;s (at least {BORING_MINIMUM} answers; not the status quo or a part of it).",
              [row for row in rivals if versus(row, "answers") >= BORING_MINIMUM],
              lambda row: (round(versus(row, "identical") / versus(row, "answers"), 6), versus(row, "answers")),
              lambda row: f"{versus(row, 'identical')} of {versus(row, 'answers')} answers identical"),
        award("Least boring",
              "Most answers that differ from the status quo&#39;s. Being wrong counts.",
              rivals, lambda row: (versus(row, "answers") - versus(row, "identical")) or None,
              lambda row: f"{versus(row, 'answers') - versus(row, 'identical')} of {versus(row, 'answers')} answers differ; {versus(row, 'worse')} of them get a worse verdict, {versus(row, 'better')} a better one",
              praise=True),
        award("Easiest to explain at a cocktail party",
              "Shortest description among theories with a pass of their own that the status quo lacks.",
              [row for row in rivals if (adds(row, reference) or 0.0) >= 1], lambda row: -_length(row),
              lambda row: f"{_kbit(_length(row))} kbit, {adds(row, reference):.0f} firm pass{'' if adds(row, reference) == 1 else 'es'} the status quo lacks", praise=True),
        award("Hardest to explain at a cocktail party",
              "Longest description of any theory.",
              real, lambda row: _length(row), lambda row: f"{_kbit(_length(row))} kbit, {own(row)} passes of its own"),
        award("Most reasons given for not answering",
              "Most evals declined with a stated reason. Declining is free here.",
              real, lambda row: tally.get(row["theory"], {}).get("declined") or None,
              lambda row: f"declines {tally.get(row['theory'], {}).get('declined', 0)} evals with a stated reason", praise=True),
        award("Needs the most unseen universe",
              "Largest unseen share of the cosmic energy, declared or inherited.",
              real, lambda row: unseen(row) or None,
              lambda row: f"{100 * unseen(row):.0f}% ({_esc(_cut(', '.join(str(item.get('what', '?')) for item in (row.get('invokes') or []) if isinstance(item, dict)), 90))})",
              needs="invokes"),
    ]


def badges_box(board, rows, tally):
    items = "".join(f'<div class="badge"><h3>{title}</h3><p class="who">{who}</p><p class="rule">{rule}</p></div>' for title, who, rule in badges(board, rows, tally))
    return f'<div class="badges">{items}</div>'


# ---------------------------------------------------------------------------------------------------------------
# the full board

def _cell(name, eval_id, cell):
    css = classify(cell)
    if css == "o":
        reason = "the theory declines to answer" if cell is not None else "no answer on record"
        own = _own_words(cell)
        own = f"&#10;in its own words: {_esc(own[:300])}" if own else "&#10;it has no calculation registered for this observable" if cell is not None else ""
        own += "".join("&#10;" + _esc(line) for line in _cell_notes(cell))
        return f'<td class="o" title="{_esc(name)} · {_esc(eval_id)}&#10;OUT OF SCOPE: {reason}; scored as zero{own}">–</td>'
    closeness, sigma, count = _num(cell.get("closeness")), _num(cell.get("sigma")), cell.get("n") or 0
    chi2 = _num(cell.get("chi2_per_dof"))
    flags = [str(flag) for flag in (cell.get("flags") or [])]
    borrowed = [str(reason) for reason in (cell.get("not_its_own") or [])]
    identical = cell.get("versus_reference") == "identical" or bool(borrowed)      # the '=' badge: not this theory's own result
    lines = [f"{name} · {eval_id}", CLASS_WORD[css]]
    if closeness is not None:
        lines.append(f"closeness {100 * closeness:.1f}%")
    detail = ([f"chi2/dof {chi2:.4g}"] if chi2 is not None else []) + ([f"{sigma:.1f} sigma"] if sigma is not None else []) + [f"n = {count}"]
    lines.append(" · ".join(detail))
    if flags:
        lines.append("flags: " + ", ".join(flags))
    carries = "carries-answer" in flags
    if carries:
        found = [str(item) for item in (cell.get("carried") or [])]
        lines.append("CARRIES THE ANSWER: a measured value of this eval is written in what the theory can read"
                     + (": " + "; ".join(found[:3]) + (f"; and {len(found) - 3} more" if len(found) > 3 else "") if found else ""))
    marked = any(flag in MARKED for flag in flags)
    if "selected" in flags:
        lines.append("KNOWN BEFOREHAND: the author of this eval knew this answer when adding it (flag 'selected'); a firm pass here is printed apart, as '+1 known beforehand'")
    if "changed-after-data" in flags:
        lines.append("CHANGED AFTER DATA: the theory's answer to this eval was changed after its score had been seen (its manifest says so)")
    if borrowed:
        lines.append("= not its own: " + "; ".join(borrowed))
    elif identical:
        lines.append("= identical to the status quo's answer: it cannot favour either theory")
    elif cell.get("versus_reference") in ("better", "same", "worse"):
        lines.append(f"strict verdict against the status quo: {cell['versus_reference']}")
    if cell.get("own_code") is False and not identical:
        lines.append("not the work of this row's own code (most of the code that ran is borrowed, or the manifest names another row's calculation)")
    if _unprobed(cell) and css in ("p", "m"):
        lines.append("a constant that nothing probes: the answer does not respond to any change of the question")
    lines += _cell_notes(cell)
    # The large sign is the verdict, which is what the colour shows; the small number under it is the closeness in percent,
    # which is not the verdict (a close answer fails when the measurement is more precise than it).  Sigma is in the tooltip.
    text = SIGN[css]
    small = "" if css == "e" else _percent(closeness)
    if identical:
        small = "<i>=</i>" + small                                  # the badge: this is the status quo's answer
    if small:
        text += f"<small>{small}</small>"
    return (f'<td class="{css}{" s" if identical else ""}{" c" if carries else ""}{" k" if marked else ""}" '
            f'title="{"&#10;".join(_esc(line) for line in lines)}">{text}</td>')


def _cell_notes(cell):
    """Lines for the tooltip of a cell from what the board says about how the answer came about: a measured constant that was
    withheld from the row, one relation read in both directions, and the note of the theory's own manifest on the observable."""
    lines = []
    withheld = [str(item) for item in ((cell or {}).get("withheld_constants") or [])]
    if withheld:
        lines.append(f"this row reads the measured {', '.join(withheld)} in another module; the constant was withheld from it for this question")
    if "circular-pair" in ((cell or {}).get("flags") or []):
        lines.append("one relation read in both directions by two modules of this theory; not a pass without caveat")
    note = " ".join(str((cell or {}).get("note") or "").split())
    if note:
        lines.append("the theory's note: " + note[:300])
    return lines


def _era_tag(era):
    for key, tag, years, what in ERAS:
        if key == era:
            return f'<span class="era e-{key}" title="age of discovery: {key} ({years}): {_esc(what)}">{tag}</span>'
    return '<span class="era e-untagged" title="age of discovery: not tagged">?</span>'


# The packs in which every theory fails because the measurements are far more precise than any calculation here; the board says
# so in a line under the heading of the pack, as long as no theory has a firm pass there.
HARD_PACKS = ("atomic", "nuclear")


def board_table(board, rows, tally=None):
    """Every eval against every theory.  The rows stand by pack; each carries the tag of its age of discovery and an 'order' by
    age, and the 'group by era' switch turns the rows into flex lines (the cells have fixed widths), so that the same table is
    re-ordered by age without script and without being written twice."""
    tally = tallies(board) if tally is None else tally
    cells = board.get("cells", {})
    # The rows this repository was built around stand right after the status quo and its parts, with a mark in the column head.
    leading = [row for row in rows if block_of(row, board.get("reference")) <= 1]
    rows = leading + [row for name in FEATURED for row in rows if row["theory"] == name and row not in leading] \
        + [row for row in rows if row not in leading and row["theory"] not in FEATURED]
    headline = set(HEADLINE) | {board.get("reference")}           # what stays under the 'headline theories only' switch
    hidden = {row["theory"]: ("" if row["theory"] in headline else " nh") for row in rows}
    # The name column is as wide as the longest name needs (and wider when the switch 'group by era' adds the pack before each
    # name), and the header as high as the longest theory name: nothing on the board is cut off.
    width = lambda text, small="": int(6.5 * len(text) + 5.4 * len(small) + 56)      # noqa: E731   the tag, the padding, 11.5 px letters
    entries = board.get("evals", [])
    labels = [(entry["id"].split("/", 1)[-1], "" if entry.get("counts", True) else " not counted", entry["id"].split("/")[0] + "/") for entry in entries]
    name_w = max([262] + [width(name, small) for name, small, _ in labels] + [int(9.8 * len(pack) + 205) for pack in {pack[:-1] for _, _, pack in labels}])
    name_era_w = max([name_w] + [width(pack + name, small) for name, small, pack in labels])
    head_h = max([176] + [int(6.9 * len(row["theory"]) + 18) for row in rows])
    head = ['<th class="corner"><div>eval <span>↓</span> &nbsp; theory <span>→</span><small>cell: the sign and the colour are the verdict (✓ firm pass, ✗ fail, ~ tension); '
            'the small number is the closeness in %. The tag before each eval is its age of discovery.</small></div></th>']
    for row in rows:
        name, kind = row["theory"], _kind(row)
        mine_own = _breadth_own(row, board.get("reference"))
        title = (f"{name} ({row.get('kind')}): closeness, mean over sectors, {100 * _breadth(row):.1f}%"
                 + (f", of which its own {100 * mine_own:.1f}%" if mine_own is not None else "") + f". {row.get('summary', '')}")
        mark = " ft" if name in FEATURED else ""
        head.append(f'<th class="th{hidden[name]}{mark}" style="border-bottom-color:{KIND_COLOUR[kind]}" title="{_esc(title)}"><div>{_esc(name)}</div></th>')
    body = []
    by_pack = {}
    for entry in board.get("evals", []):
        by_pack.setdefault(entry["id"].split("/")[0], []).append(entry)
    counted = set(counted_packs(board))
    era_rank = {key: index + 1 for index, (key, _, _, _) in enumerate(ERAS)}
    position = 0
    # One switch per pack (radio buttons before the table, their labels in a line under the pack's heading; no script): show only
    # this pack, without the columns of the theories that answer nothing in it.  By default nothing is left out.
    focus = ['<input type="radio" name="focus" class="fold" id="focus-all" checked aria-label="all packs and all theories">']
    rules = []
    for pack in sorted(by_pack):
        silent = [index + 2 for index, row in enumerate(rows)
                  if not any(_answered(cells.get(f'{row["theory"]}::{entry["id"]}')) for entry in by_pack[pack])]
        focus.append(f'<input type="radio" name="focus" class="fold" id="focus-{_esc(pack)}" aria-label="only the pack {_esc(pack)} and the theories that answer in it">')
        rules.append(f"#focus-{pack}:checked ~ table.board tbody tr:not(.pk-{pack}){{display:none!important}}"
                     + (f"#focus-{pack}:checked ~ table.board :is(td,th):is(" + ",".join(f":nth-child({column})" for column in silent) + "){display:none!important}" if silent else "")
                     + f"#focus-{pack}:checked ~ table.board label.fo{{display:none}}#focus-{pack}:checked ~ table.board label.fa{{display:inline}}")
    for pack in sorted(by_pack):
        preview = pack not in counted
        in_count = sum(1 for entry in by_pack[pack] if entry.get("counts", True))
        shown = len(by_pack[pack]) - in_count
        note = "preview: no eval of this pack is counted" if preview else f"closeness % · {in_count} counted" + (f", {shown} not" if shown else "")
        line = [f'<th>{_esc(pack)}<small>{note}</small></th>']
        for row in rows:
            summary = (row.get("packs") or {}).get(pack)
            if preview:
                line.append(f'<td class="pv{hidden[row["theory"]]}">·</td>')
            elif not summary or not summary.get("answered"):
                line.append(f'<td class="o{hidden[row["theory"]]}" title="{_esc(row["theory"])} answers nothing in {_esc(pack)}: OUT OF SCOPE">–</td>')
            else:
                line.append(f'<td class="{hidden[row["theory"]].strip() or "pc"}">{_percent(summary.get("closeness"))}</td>')
        body.append(f'<tr class="pack{" preview" if preview else ""} pk-{_esc(pack)}" id="pack-{_esc(pack)}">' + "".join(line) + "</tr>")
        # Under the heading of the pack: the switch, and for a pack that no theory passes one line that says why.
        passed = any((tally.get(row["theory"], {}).get("packs", {}).get(pack) or {}).get("own") for row in rows if _is_theory(row))
        known = any((tally.get(row["theory"], {}).get("packs", {}).get(pack) or {}).get("known") for row in rows if _is_theory(row))
        why = ""
        if pack in HARD_PACKS and not preview and not passed:
            why = ("no theory passes here" + (", apart from answers known beforehand" if known else "")
                   + ": where a theory answers, the measurement is far more precise than any calculation in this repository; the small number in a cell says how close the answer is")
        body.append(f'<tr class="pack tools pk-{_esc(pack)}"><th colspan="{len(rows) + 1}"><div><label class="fo" for="focus-{_esc(pack)}">show only this pack, and hide the theories that answer nothing in it</label>'
                    f'<label class="fa" for="focus-all">show all packs and all theories again</label>{why}</div></th></tr>')
        for entry in by_pack[pack]:
            eval_id = entry["id"]
            counts = entry.get("counts", True)
            era = str(entry.get("era") or "untagged")
            position += 1
            note = "" if counts else "<small>not counted</small>"
            title = entry.get("title", "") + ("" if counts else " — shown but not counted: its data are counted by another eval, its errors are not yet to be trusted, or its pack is a preview")
            line = [f'<th title="{_esc(title)}">{_era_tag(era) if entry.get("era") or board.get("eras") else ""}<span class="pn">{_esc(pack)}/</span>{_esc(eval_id.split("/", 1)[1] if "/" in eval_id else eval_id)}{note}</th>']
            for row in rows:
                text = _cell(row["theory"], eval_id, cells.get(f'{row["theory"]}::{eval_id}'))
                if hidden[row["theory"]]:
                    text = text.replace('<td class="', '<td class="nh ', 1)
                line.append(text)
            body.append(f'<tr class="{"ev" if counts else "ev unc"} pk-{_esc(pack)}" style="order:{1000 * era_rank.get(era, len(ERAS) + 1) + position}">' + "".join(line) + "</tr>")
    # The headings of the ages, used only when the board is grouped by era.
    present = {str(entry.get("era") or "untagged") for entry in board.get("evals", [])} if board.get("eras") else set()
    for key, tag, years, what in ERAS + [("untagged", "?", "", "no age given")]:
        if key not in present:
            continue
        line = [f'<th title="{_esc(what)}: N, the firm passes of its own, on the counted evals of this age">{_esc(AGE_NAME.get(key, key))}<small>{years + " · " if years else ""}firm passes of any kind</small></th>']
        for row in rows:
            mine = (tally.get(row["theory"], {}).get("eras") or {}).get(key)
            if not mine or not mine.get("evals"):
                line.append(f'<td class="pv{hidden[row["theory"]]}">·</td>')
            elif not mine.get("answered"):
                line.append(f'<td class="o{hidden[row["theory"]]}" title="{_esc(row["theory"])} answers no counted eval of the age {_esc(key)}: OUT OF SCOPE">–</td>')
            else:
                line.append(f'<td class="{hidden[row["theory"]].strip() or "pc"}" title="{_esc(row["theory"])}: {mine["own"] + mine["known"] + mine["constant"] + mine["same"]} firm passes of any kind on the {mine["evals"]} counted evals of the age {_esc(key)}; '
                            f'of its own {mine["own"]}, its own and known beforehand {mine["known"]}">{mine["own"] + mine["known"] + mine["constant"] + mine["same"]}</td>')
        body.append(f'<tr class="pack erah" id="era-{_esc(key)}" style="order:{1000 * era_rank.get(key, len(ERAS) + 1)}">' + "".join(line) + "</tr>")
    return ("<style>" + "\n".join(rules) + "</style>" + "".join(focus)
            + f'<table class="board" id="board" style="--name:{name_w}px;--name-era:{name_era_w}px;--head:{head_h}px"><thead><tr>' + "".join(head)
            + "</tr></thead>\n<tbody>\n" + "\n".join(body) + "\n</tbody></table>")


CSS = """
:root{--hatch:repeating-linear-gradient(135deg,#3a3e46 0 4px,#50555f 4px 6px)}
*{box-sizing:border-box}
body{margin:0;padding:0 0 40px 0;font:14px/1.45 Helvetica,Arial,sans-serif;color:#111;background:#fff}
.pin{position:sticky;left:0;width:calc(100vw - 18px);max-width:2200px;padding:0 18px}
h1{font-size:24px;margin:18px 0 4px}
details.more{display:inline}
details.more summary{display:inline;cursor:pointer;color:#1a4fa0;font-size:12.5px;margin-left:2px}
details.more summary::after{content:" ▸"}
details.more[open] summary::after{content:" ▾"}
ul.findings,ul.gloss{max-width:1100px;margin:6px 0 0 0;padding-left:20px}ul.findings li{margin:4px 0}ul.gloss li{margin:2px 0 4px;font-size:13px;color:#222;break-inside:avoid}
ul.gloss.cols{max-width:1560px;column-width:480px;column-gap:34px}
p.lede{max-width:1180px;font-size:14.5px;background:#f4f4f1;border-left:5px solid #111;padding:8px 12px}
.eqb{background:#33415c;color:#fff;padding:0 4px;font-size:11px;border-radius:2px}
h2{font-size:18px;margin:30px 0 6px;border-top:2px solid #111;padding-top:10px}
h2 small{font-weight:400;font-size:13px;color:#555;margin-left:8px}
p{margin:6px 0;max-width:1180px}
.meta{color:#555;font-size:12.5px}
.stale{color:#8a4a00;font-style:italic}
code{font:12.5px Menlo,Consolas,monospace;background:#f1f1ee;padding:0 3px}
svg.pareto{width:100%;height:auto;display:block}
.panels{display:flex;flex-wrap:wrap;gap:6px 10px}
figure{margin:0;flex:1 1 600px;max-width:1080px}
figure.wide{max-width:1560px}
figure h3{font-size:15px;margin:6px 0 0 58px}
figcaption{font-size:12.5px;color:#333;padding:0 8px 0 58px}
.legend{display:flex;flex-wrap:wrap;gap:5px 14px;margin:8px 0;font-size:12.5px;align-items:center}
.legend span.sw{display:inline-block;min-width:34px;height:20px;line-height:20px;text-align:center;font-size:11px;margin-right:5px;vertical-align:middle;border:1px solid #0002;padding:0 4px}
.dot{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px;vertical-align:baseline}
table{border-collapse:separate;border-spacing:0}
/* light-hearted awards */
.badges{display:flex;flex-wrap:wrap;gap:8px;margin:8px 0;max-width:1500px}
.badge{flex:1 1 420px;max-width:520px;border:1px solid #bbb;border-left:5px solid #c9a227;background:#fbfaf3;padding:6px 10px 7px}
.badge h3{font-size:13px;margin:0 0 2px;font-weight:700}
.badge p{margin:0;font-size:12.5px}
.badge p.who small{color:#8a4a00}
.badge p.rule{color:#555;font-size:11.5px;margin-top:3px}
.badge .nobody{color:#777;font-style:italic}
.badge .unsaid{display:block;color:#777;font-size:11.5px}
/* one question, worked; add your own theory */
.boxes{display:flex;flex-wrap:wrap;gap:10px;margin:12px 0 0;max-width:1500px}
.example{flex:3 1 640px;max-width:900px;border:1px solid #bbb;border-left:5px solid #33415c;background:#f6f7fa;padding:6px 12px 8px}
.example.add{flex:1 1 360px;max-width:560px;border-left-color:#2b6a3a;background:#f4f8f4}
.example h3{font-size:14px;margin:2px 0 4px}
.example p{font-size:13px;margin:4px 0}
table.ex{font-size:13px;margin:6px 0}
table.ex th,table.ex td{padding:3px 10px;text-align:right;border-bottom:1px solid #fff;background:#fff}
table.ex th{text-align:left;font-weight:600}
table.ex tr:first-child th{background:#222;color:#fff;font-size:12px}
table.ex td.p,table.ex td.f,table.ex td.t,table.ex td.m{text-align:left}
table.ex b.eq{background:#33415c;color:#fff;padding:0 3px;font-size:9px;border-radius:2px}
/* by age of discovery */
table.ages th.agh{white-space:normal;max-width:104px;min-width:70px;vertical-align:bottom}
table.ages th.agh span:last-child{display:block}
table.ages th.name small{display:block;margin-left:0}
table.ages td.er{min-width:70px;font-size:13.5px;padding:4px 5px}
table.ages tr.sum th,table.ages tr.sum td{border-top:3px solid #fff}
table.stances td.cut{cursor:help}
table.stances tr.ft th.name{background:#fff3c4}
table.stances tr.ft th.name::before{content:"★ ";color:#b8860b}
.card p.links{font-size:11.5px;color:#555;margin-top:5px}
details.cut{margin-left:18px}
/* the rows this repository was built around */
.cards{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0;max-width:1700px}
.card{flex:1 1 330px;max-width:430px;border:1px solid #bbb;border-top:5px solid #888;background:#fff;padding:5px 10px 7px}
.card h3{font-size:14.5px;margin:2px 0 0}
.card p{font-size:12.5px;margin:4px 0 0}
.card p.what{color:#555;font-size:12px;margin:0 0 4px}
.card table{font-size:12.5px;width:100%}
.card th{text-align:left;font-weight:400;color:#333;padding:1px 0}
.card td{text-align:right;padding:1px 0 1px 8px;white-space:nowrap}
.card p.ages5{font-size:11px;color:#444}
.card p.ages5 span{display:inline-block;margin:2px 8px 0 0;white-space:nowrap}
.card p.ages5 .stk{display:inline-flex;width:42px;min-width:0;height:7px;margin:0 0 0 4px;vertical-align:middle}
p.verdict{font-size:14px;font-weight:600;background:#f4f4f1;border-left:5px solid #d9661f;padding:6px 12px;max-width:1400px}
.example.beyond{max-width:1400px;border-left-color:#1f77b4;margin-top:8px}
p.toc{font-size:13px}
p.toc a{margin-right:4px}
/* one cell, one bar: what became of the counted evals of an age */
.stk{display:flex;height:8px;margin:2px 0 1px;background:#ddd;min-width:44px}
.stk i.sg{background:#2e9e4f}
.stk i.ss{background:#b5d6bb}
.stk i.sk{background:#6f8fc0}
.stk i.sr{background:#d9412f}
.stk i.so{background:var(--hatch)}
.stk i.sc{background:repeating-linear-gradient(135deg,#2e9e4f 0 2px,#e3f3a6 2px 5px)}
.stk.lg{display:inline-flex;width:26px;height:10px;vertical-align:middle;margin:0 5px 0 0;min-width:0}
table.summary td.er.none{color:#888;font-weight:400;background:#f4f4f1}
table.summary td.im{min-width:64px;text-align:right}
table.summary td.ps small.also{color:#666;font-size:10.5px;opacity:1}
table.summary td.ps b.n{color:#1b7837;font-size:14px}
table.summary td.ps b.s{color:#4a6aa5;font-size:14px}
table.summary td.ps .pl{color:#777}
.strip{display:inline-flex;gap:2px;vertical-align:middle}
.strip i{display:inline-block;width:12px;height:12px}
.strip i.sg{background:#2e9e4f}
.strip i.ss{background:#b5d6bb}
.strip i.sk{background:#6f8fc0}
.strip i.sr{background:#d9412f}
.strip i.so{background:var(--hatch)}
table.summary td.sq{padding:2px 8px}
table.summary th.name small.same,small.same{background:#33415c;color:#fff;font-weight:700;padding:1px 5px;border-radius:2px;font-size:10.5px}
details.sect > summary{cursor:pointer;font-size:13px;color:#1a4fa0;margin:4px 18px}
p.meta.cut{margin-left:18px}
table.board thead th.ft{background:#fff3c4}
table.board thead th.ft div::before{content:"★ ";color:#b8860b}
/* one row per theory: the heading row and the names stay in place */
table.summary{font-size:12.5px;margin:6px 18px 0 18px}
table.summary th,table.summary td{padding:2px 5px;border-bottom:1px solid #fff;border-right:1px solid #fff;text-align:center;white-space:nowrap}
table.summary thead th{position:sticky;top:0;z-index:3;background:#222;color:#fff;font-weight:600;font-size:12px;line-height:1.2;padding:5px 5px;vertical-align:bottom;cursor:default}
table.summary thead tr.grp th{height:22px;line-height:14px;padding:4px 5px;font-size:11px;font-weight:400;background:#444;border-right:2px solid #fff;overflow:hidden}
table.summary thead tr.grp th.sec{background:#5b4a1e;text-transform:uppercase;letter-spacing:.5px;font-size:10.5px}
table.summary thead tr.grp th.sec span{text-transform:none;letter-spacing:0}
table.summary thead tr.grp th.sec.pv{background:#666}
table.summary thead tr.grp + tr th{top:22px}
table.summary thead th[data-sort]{cursor:pointer}
table.summary thead th a{color:#9fd0ff;text-decoration:none;padding:0 2px}
table.summary thead th span{font-weight:400;font-size:10px;color:#ccc;display:inline-block}
table.summary thead th.pv{background:#666}
table.summary thead th.pkh{white-space:normal;max-width:84px}
table.board tr.pack{scroll-margin-top:calc(var(--head,176px) + 14px)}
table.summary th.name{position:sticky;left:0;z-index:2;text-align:left;background:#f4f4f1;font-weight:600;min-width:190px;padding-left:6px;border-right:2px solid #111}
table.summary thead th.name{background:#222;z-index:5}
table.summary thead tr.grp th.name{background:#444}
table.summary th.name small{color:#666;font-weight:400;margin-left:7px;font-size:10.5px}
table.summary th.name small.rot{color:#a3216b}
table.summary th.name small.fr{color:#2b6a3a;font-weight:700}
table.summary td{background:#f4f4f1}
table.summary td small{display:block;font-weight:400;font-size:10px;line-height:1.1;opacity:.85}
table.summary td.pk{min-width:74px;font-size:13px;padding:2px 4px}
table.summary td.pk.o{font-size:11px}
table.summary td.pk small i{font-style:normal;background:var(--hatch);color:#e8eaee;padding:0 3px;border-radius:2px;white-space:nowrap}
table.summary td.pk small.nc{font-style:italic;opacity:.8;font-size:9.5px}
table.summary td.pk.pv{font-weight:400;font-size:11px;color:#777;background:#e9e9e4}
table.summary td.o{background:var(--hatch);color:#e8eaee;font-weight:400;font-size:11px}
table.summary td.uni{position:relative;min-width:84px;text-align:right;background:#e9e9e4}
table.summary td.uni .bar{position:absolute;left:0;top:0;bottom:0;background:#9bd0a4}
table.summary td.uni .bar.own{background:#3f9a55}
table.summary td.un .bar{background:#c7a6d8}
table.summary td.uni b,table.summary td.uni .of{position:relative}
table.summary td.dl{text-align:right;min-width:78px}
.two{display:flex;height:7px;margin:2px 0 1px;background:#ccc}
.two i{background:#6f7f72}
.two u{background:#d9661f}
table.summary th.name small.imp,small.imp{background:#d9661f;color:#fff;font-weight:700;padding:1px 5px;border-radius:2px;font-size:10.5px}
/* rows with no pass of their own: folded behind a line that counts them, opened by a checkbox that stands before the table */
input.fold{position:absolute;left:-9999px}
table.summary tr.z{display:none}
table.summary tr.fold th.name{font-style:normal;border-bottom:0;padding:7px 6px 7px}
table.summary tr.fold label{margin:0;color:#1a4fa0;font-weight:700;font-size:12.5px;background:#eef2f8;border:1px solid #9db2d4;border-radius:3px;padding:2px 8px}
table.summary tr.fold label::before{content:"▸ "}
table.summary tr.fold .open{display:none}
table.summary tr.fold .more{color:#444;margin-left:8px}
#open-summary-1:checked ~ table tr.z-summary-1{display:table-row}
#open-summary-1:checked ~ table label[for=open-summary-1] .shut{display:none}
#open-summary-1:checked ~ table label[for=open-summary-1] .open{display:inline}
#open-summary-1:focus-visible ~ table label[for=open-summary-1]{outline:2px solid #111}
#open-summary-2:checked ~ table tr.z-summary-2{display:table-row}
#open-summary-2:checked ~ table label[for=open-summary-2] .shut{display:none}
#open-summary-2:checked ~ table label[for=open-summary-2] .open{display:inline}
#open-summary-2:focus-visible ~ table label[for=open-summary-2]{outline:2px solid #111}
#open-summary-3:checked ~ table tr.z-summary-3{display:table-row}
#open-summary-3:checked ~ table label[for=open-summary-3] .shut{display:none}
#open-summary-3:checked ~ table label[for=open-summary-3] .open{display:inline}
#open-summary-3:focus-visible ~ table label[for=open-summary-3]{outline:2px solid #111}
#open-summary-4:checked ~ table tr.z-summary-4{display:table-row}
#open-summary-4:checked ~ table label[for=open-summary-4] .shut{display:none}
#open-summary-4:checked ~ table label[for=open-summary-4] .open{display:inline}
#open-summary-4:focus-visible ~ table label[for=open-summary-4]{outline:2px solid #111}
#open-summary-5:checked ~ table tr.z-summary-5{display:table-row}
#open-summary-5:checked ~ table label[for=open-summary-5] .shut{display:none}
#open-summary-5:checked ~ table label[for=open-summary-5] .open{display:inline}
#open-summary-5:focus-visible ~ table label[for=open-summary-5]{outline:2px solid #111}
#open-packs-1:checked ~ table tr.z-packs-1{display:table-row}
#open-packs-1:checked ~ table label[for=open-packs-1] .shut{display:none}
#open-packs-1:checked ~ table label[for=open-packs-1] .open{display:inline}
#open-packs-1:focus-visible ~ table label[for=open-packs-1]{outline:2px solid #111}
#open-packs-2:checked ~ table tr.z-packs-2{display:table-row}
#open-packs-2:checked ~ table label[for=open-packs-2] .shut{display:none}
#open-packs-2:checked ~ table label[for=open-packs-2] .open{display:inline}
#open-packs-2:focus-visible ~ table label[for=open-packs-2]{outline:2px solid #111}
#open-packs-3:checked ~ table tr.z-packs-3{display:table-row}
#open-packs-3:checked ~ table label[for=open-packs-3] .shut{display:none}
#open-packs-3:checked ~ table label[for=open-packs-3] .open{display:inline}
#open-packs-3:focus-visible ~ table label[for=open-packs-3]{outline:2px solid #111}
#open-packs-4:checked ~ table tr.z-packs-4{display:table-row}
#open-packs-4:checked ~ table label[for=open-packs-4] .shut{display:none}
#open-packs-4:checked ~ table label[for=open-packs-4] .open{display:inline}
#open-packs-4:focus-visible ~ table label[for=open-packs-4]{outline:2px solid #111}
#open-packs-5:checked ~ table tr.z-packs-5{display:table-row}
#open-packs-5:checked ~ table label[for=open-packs-5] .shut{display:none}
#open-packs-5:checked ~ table label[for=open-packs-5] .open{display:inline}
#open-packs-5:focus-visible ~ table label[for=open-packs-5]{outline:2px solid #111}
@media print{table.summary tr.z{display:table-row}}
table.summary td.ps{text-align:left;min-width:62px}
table.summary td.ps.own{background:#e4efe2}
table.summary td.ps .sel,table.summary td.er small{color:#8a4a00;font-size:10.5px;font-weight:400}
table.summary td.ps .tw{color:#33415c;font-size:10.5px}
table.summary td.er{min-width:52px;font-weight:700}
table.summary td.er.none{color:#999;font-weight:400}
table.summary td.er small{color:inherit;white-space:normal;width:58px;margin:1px auto 0}
table.summary td.ps small.sel{opacity:1}
table.summary td.ps small.np{color:#33415c;font-size:10.5px;opacity:1}
table.summary td.pk small{white-space:normal}
table.summary td.er .of{color:inherit;opacity:.75;font-weight:400}
table.summary th.erh span{display:block}
table.summary .of{color:#777;font-size:10.5px}
table.summary .bt{color:#1b7837;font-weight:700}
table.summary .ws{color:#b2182b;font-weight:700}
table.summary td.ref{color:#666;font-style:italic}
table.summary td.all{font-weight:700;color:#1b7837}
table.summary td.gone{display:none}
table.summary td.bw{box-shadow:inset 0 0 0 100px #ffffffa6;color:#333 !important}
table.summary td b.eq{background:#33415c;color:#fff;padding:0 3px;font-size:9px;border-radius:2px;font-weight:700}
table.summary tr.k-status-quo th.name{background:#ddd}
table.summary tr.blk th.name{background:#fff;color:#444;font-weight:400;font-style:italic;font-size:12px;padding:9px 6px 2px;border-right:0;border-bottom:1px solid #999;position:static;text-align:left}
table.summary tr.k-fixture th.name{font-style:italic;color:#555}
table.summary thead th.dif{background:#3b4a68}
table.summary td.dif{background:#e6ebf3}
table.stances td{white-space:normal;max-width:150px;font-size:12px;line-height:1.2;padding:3px 6px}
table.stances td.ns{color:#aaa}
table.stances td.na{color:#888;font-style:italic}
/* the full board: the header sticks to the top of the window and the eval names to its left edge */
table.board{font-size:10px;margin:6px 18px 0 0}
table.board th,table.board td{border-right:1px solid #fff;border-bottom:1px solid #fff}
table.board td{width:25px;min-width:25px;max-width:25px;height:25px;padding:0;text-align:center;line-height:1.05;position:relative;overflow:hidden;white-space:nowrap;background:#ddd}
table.board tbody td{font-size:12px}
table.board td small{display:block;font-size:8px;line-height:1;letter-spacing:-.2px;font-weight:400}
table.board td i{font-style:normal;font-weight:700;background:#33415c;color:#fff;padding:0 1.5px;border-radius:2px}
/* the status quo's column also stays, next to the eval names, so that every answer can be read against it */
table.board td:nth-child(2),table.board thead th:nth-child(2){border-right:3px solid #111;position:sticky;left:var(--name,262px);z-index:2}
table.board thead th:nth-child(2){z-index:4}
table.board thead th{position:sticky;top:0;z-index:3;background:#fff;height:var(--head,176px);vertical-align:bottom;padding:0;font-weight:600;border-bottom:6px solid #111}
table.board thead th.th div{writing-mode:vertical-rl;transform:rotate(180deg);white-space:nowrap;font-size:11.5px;line-height:24px;width:24px;text-align:left;padding:4px 0}
table.board thead th.corner{left:0;z-index:5;text-align:left;padding:6px 8px 8px 18px;font-size:12px;min-width:var(--name,262px)}
table.board thead th.corner small{display:block;font-weight:400;color:#555;font-size:10.5px;max-width:230px;white-space:normal}
table.board tbody th{position:sticky;left:0;z-index:2;background:#f4f4f1;text-align:left;font-weight:400;font-size:11.5px;padding:0 8px 0 6px;white-space:nowrap;min-width:var(--name,262px);max-width:var(--name,262px);overflow:hidden;text-overflow:ellipsis;border-right:2px solid #111}
table.board tbody th small{color:#8a4a00;margin-left:6px;font-size:9.5px}
table.board tr.pack th{background:#222;color:#fff;font-weight:700;font-size:12.5px;text-transform:uppercase;letter-spacing:.6px;padding-left:18px}
table.board tr.pack th small{color:#bbb;font-weight:400;text-transform:none;letter-spacing:0}
table.board tr.pack td{background:#222;color:#fff;font-size:9.5px;height:20px}
table.board tr.preview th,table.board tr.preview td{background:#555}
table.board tr.tools th{position:static;max-width:none;min-width:0;overflow:visible;background:#3d3d3d;color:#e4e4e4;font-weight:400;font-size:11.5px;text-transform:none;letter-spacing:0;padding:1px 8px 2px 18px;border-right:0}
table.board tr.tools th div{position:sticky;left:18px;width:max-content;max-width:92vw;white-space:normal}
table.board tr.tools label{color:#9fd0ff;text-decoration:underline;font-size:11.5px;margin-right:16px}
table.board label.fa{display:none}
table.board tr.pack td.pv{color:#888}
table.board tr.unc td{opacity:.5}
table.board tr.unc td.o{opacity:.8}
table.board tr.unc th{opacity:1;color:#777;font-style:italic}
.era{display:inline-block;width:27px;margin-right:6px;text-align:center;font-size:8.5px;font-style:normal;letter-spacing:.3px;border-radius:2px;line-height:14px;vertical-align:1px;font-weight:700}
""" + "".join(f".era.e-{key}{{background:{background};color:{colour}}}\n" for key, (background, colour) in ERA_COLOUR.items()) + """
.p{background:#2e9e4f!important;color:#fff;font-weight:700}
.m{background:#d3e59a!important;color:#2c3d00}
.t{background:#f5b83d!important;color:#3b2500}
.f{background:#d9412f!important;color:#fff}
.r{background:#b7b0e8!important;color:#1d1650}
.e{background:#b08a8a!important;color:#fff;font-style:italic}
.u{background:#ddd!important;color:#333}
.o{background:var(--hatch)!important;color:#c9cdd4!important}
table.board td.s{box-shadow:inset 0 0 0 100px #ffffff73}
table.board td.c::after,.legend .sw.c::after{content:"";position:absolute;right:0;top:0;border:5px solid;border-color:#e600e6 #e600e6 transparent transparent}
table.board td.k::before,table.summary td.k::before,.legend .sw.k::before{content:"";position:absolute;left:0;top:0;border:5px solid;border-color:#0b2a8a transparent transparent #0b2a8a}
table.summary td.er{position:relative}
details.words,details.how{max-width:1560px;margin:6px 0}
details.words summary,details.how summary{cursor:pointer;font-size:13px;color:#1a4fa0}
.legend .sw.c,.legend .sw.k{position:relative}
table.board td.s.p{color:#0d3d1c}
table.board td.s.f{color:#5c0d05}
table.board td.hi,table.board th.hi div{outline:2px solid #111;outline-offset:-2px}
.switch{margin:6px 0}
#headline-only:checked ~ table .nh{display:none!important}
#counted-only:checked ~ table tr.unc{display:none!important}
/* group by era: the rows become flex lines whose order is set in each row's style; the fixed cell widths keep the columns */
table.board tr.erah,table.board .pn{display:none}
#by-era:checked ~ table.board .pn{display:inline;color:#777}
#by-era:checked ~ table.board{display:block;--name:var(--name-era,262px) !important}
#by-era:checked ~ table.board thead{display:block;position:sticky;top:0;z-index:6}
#by-era:checked ~ table.board thead tr{display:flex}
#by-era:checked ~ table.board thead th{flex:0 0 auto}
#by-era:checked ~ table.board thead th.th{width:25px;display:flex;align-items:flex-end}
#by-era:checked ~ table.board thead th.corner{width:var(--name,262px);display:flex;flex-direction:column;justify-content:flex-end}
#by-era:checked ~ table.board tbody{display:flex;flex-direction:column}
#by-era:checked ~ table.board tbody tr{display:flex}
#by-era:checked ~ table.board tbody th{flex:0 0 var(--name,262px);line-height:24px}
#by-era:checked ~ table.board tbody td{flex:0 0 25px;display:flex;flex-direction:column;justify-content:center}
#by-era:checked ~ table.board tr.pack{display:none}
#by-era:checked ~ table.board tr.erah{display:flex}
#by-era:checked ~ table.board tr.erah th{line-height:19px}
label{font-size:13px;margin-right:18px;cursor:pointer}
input.ctl{margin-left:18px}
@media print{table.board thead th,table.summary thead th{position:static}}
"""

JS = """
(function(){
  // Optional extras; the page is complete without them.
  Array.prototype.forEach.call(document.querySelectorAll('table.sortable'),function(summary){
    var rows=summary.tHead.rows,heads=rows[rows.length-1].cells;
    Array.prototype.forEach.call(heads,function(th,index){
      if(!th.getAttribute('data-sort'))return;
      th.title=(th.title?th.title+' — ':'')+'click to sort';
      th.addEventListener('click',function(){
        var body=summary.tBodies[0],all=Array.prototype.slice.call(body.rows),text=th.getAttribute('data-sort')==='text';
        var rows=all.filter(function(row){if(row.className.indexOf('blk')===0){row.style.display='none';return false;}return true;});
        Array.prototype.forEach.call(document.querySelectorAll('input.fold[data-table="'+summary.id+'"]'),function(box){box.checked=true;});
        var down=th.getAttribute('data-dir')!=='down';
        Array.prototype.forEach.call(heads,function(other){other.removeAttribute('data-dir');});
        th.setAttribute('data-dir',down?'down':'up');
        function key(row){var cell=row.cells[index];if(!cell)return text?'':-1e9;return text?cell.textContent.toLowerCase():parseFloat(cell.getAttribute('data-v'));}
        rows.sort(function(a,b){var x=key(a),y=key(b);if(text)return (x<y?-1:x>y?1:0)*(down?1:-1);return (y-x)*(down?1:-1);});
        rows.forEach(function(row){body.appendChild(row);});
      });
    });
  });
  var board=document.getElementById('board');
  if(board){
    var last=null,head=board.tHead.rows[0];
    board.addEventListener('mouseover',function(event){
      var cell=event.target.closest('td');
      if(last){last.classList.remove('hi');last=null;}
      if(!cell)return;
      last=head.cells[cell.cellIndex];
      if(last)last.classList.add('hi');
    });
  }
})();
"""


def findings(counted=None, path=None):
    """The hand-written notes of the last run (scoreboard/FINDINGS.md), as HTML: what a reader must not have to find in a tooltip.

    The format the box reads:
        # What this run shows (77 counted evals)      <- first line; the number must be the number of counted evals of the board
        A line or two of plain text, [links](path) allowed: the small grey line under the heading.
        - **The claim in bold.** One finding per line starting with '- '; **bold**, [links](path) and code in backticks are rendered.
          The text up to the end of the first bold part stays in view; the rest of the line is folded behind 'more' (no script).
    Notes of another run are not shown: if the first line does not carry the current number of counted evals, '' is returned and
    the box prints the computed sentences in their place (reviewer PG8: a stale text above fresh tables is worse than none)."""
    path = paths.SCOREBOARD / "FINDINGS.md" if path is None else path
    if not os.path.isfile(path):
        return ""

    def inline(text):
        text = _esc(text)
        text = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', text)
        text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
        return re.sub(chr(96) + r"(.+?)" + chr(96), r"<code>\1</code>", text)

    with open(path, encoding="utf-8") as handle:
        lines = [line.strip() for line in handle.read().splitlines()]
    first = next((line for line in lines if line), "")
    stated = re.search(r"(\d+)\s+counted", first)
    if counted is not None and (stated is None or int(stated.group(1)) != counted):
        return ""
    items, head = [], []
    for line in lines:
        if line.startswith("- "):
            # The lead of a finding (up to the end of its first bold part) is what a reader scans; the rest opens on a click.
            cut = re.match(r"(.*?\*\*.+?\*\*)(.*)$", line[2:])
            if cut and cut.group(2).strip():
                items.append(f'<li>{inline(cut.group(1))} <details class="more"><summary>more</summary>{inline(cut.group(2).strip())}</details></li>')
            else:
                items.append(f"<li>{inline(line[2:])}</li>")
        elif line and not line.startswith("#"):
            head.append(inline(line))
    if not items:
        return ""
    return '<p class="meta">' + " ".join(head) + '</p><ul class="findings">' + "".join(items) + "</ul>"


WHY_THE_STATUS_QUO_FAILS = ("The status quo fails many atomic and nuclear questions because its answers here are calculations cut off at a finite order or fits, "
                            "and the measurements are more precise than either; those cells measure this repository&#39;s implementation.")


def _when(stamp):
    """'2026-12-16 04:39 UTC (2026-12-15 20:39 PST)' from the time stamp of a board; the stamp as it is if it cannot be read."""
    try:
        moment = datetime.strptime(str(stamp), "%Y-%m-%dT%H:%M:%S%z")
    except ValueError:
        return str(stamp)
    return (f"{moment.astimezone(timezone.utc):%Y-%m-%d %H:%M} UTC "
            f"({moment.astimezone(timezone(timedelta(hours=-8))):%Y-%m-%d %H:%M} PST)")


def _is_theory_name(name):
    """Read from a name alone, for a record that holds no kinds: not a fixture ('_...') and not an engineering code ('lib-...')."""
    return not str(name).startswith(("_", "lib-"))


PREVIOUS_RUN_GAP = timedelta(hours=2)                               # a record younger than this is a redraw of the same run


def since_previous(board, path=None):
    """'Since the previous recorded run (when): +E evals, +T theories, +P packs', from scoreboard/history.jsonl: counted against
    the latest record that is more than PREVIOUS_RUN_GAP older than this board (a board is redrawn many times in the hours
    after its run, and each redraw leaves a record: those are this run, not the previous one).  '' when there is no such
    record.  A number the record does not hold is left out."""
    path = paths.SCOREBOARD / "history.jsonl" if path is None else path
    if not os.path.isfile(path):
        return ""

    def moment(stamp):
        try:
            return datetime.strptime(str(stamp), "%Y-%m-%dT%H:%M:%S%z")
        except ValueError:
            return None

    now = moment(board.get("generated"))
    if now is None:
        return ""
    previous, latest = None, None
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            try:
                record = json.loads(line)
            except ValueError:
                continue
            when = moment(record.get("time")) if isinstance(record, dict) else None
            if when is not None and now - when > PREVIOUS_RUN_GAP and (latest is None or when >= latest):
                previous, latest = record, when
    if previous is None:
        return ""
    size = lambda value: len(value) if isinstance(value, (list, dict)) else _int(value)      # noqa: E731
    changes = []
    if previous.get("evals") is not None:
        changes.append(f'{len(board.get("evals") or []) - size(previous["evals"]):+d} evals')
    if previous.get("counted") is not None:
        changes.append(f'{sum(1 for entry in board.get("evals") or [] if entry.get("counts", True)) - size(previous["counted"]):+d} counted evals')
    if isinstance(previous.get("theories"), (list, dict)):
        before = sum(1 for name in previous["theories"] if _is_theory_name(name))
        changes.append(f'{sum(1 for row in board.get("theories", []) if _is_theory_name(row["theory"])) - before:+d} theories')
    if previous.get("packs") is not None:
        changes.append(f'{len(all_packs(board)) - size(previous["packs"]):+d} packs')
    if not changes:
        return ""
    return f'Since the previous recorded run ({_esc(_when(previous.get("time")))}): ' + ", ".join(changes).replace("-", "−") + "."


def computed_findings(board, rows, tally):
    """The sentences the page can compute by itself, for the box 'What this run shows' while the hand-written ones are missing or
    of another run.  Every count of passes is N, the one pass number of a row (for the status quo: all its firm passes that were
    not known beforehand; for the others: those of their own that differ from the status quo's answer)."""
    reference = board.get("reference")
    mine = tally.get(reference, {})
    by_name = {row["theory"]: row for row in rows}
    items = []
    if reference in by_name:
        counted = mine.get("counted", 0)
        answers = _int((by_name[reference].get("versus_reference") or {}).get("answers", by_name[reference].get("evals_answered", 0)))
        firm, known, constant = mine.get("N", 0), mine.get("S", 0), mine.get("constant", 0)
        text = f"<b>The status quo passes {firm} of the {counted} counted questions with an answer of its own that is not a constant</b>"
        more = ([f"{constant} more {'is a null test' if constant == 1 else 'are null tests'} on which a constant passes"] if constant else []) \
            + ([f"{known} more {'was' if known == 1 else 'were'} known beforehand (questions added by someone who already knew its answer)"] if known else [])
        text += ("; " + ", and ".join(more) if more else "") + "."
        rest = answers - firm - known - constant
        if answers and rest > 0:
            text += f" Of its {answers} answers, {rest} {'is' if rest == 1 else 'are'} not a firm pass."
        items.append(text)
    others = [row for row in rows if row["theory"] != reference and _is_theory(row) and _kind(row) != "status-quo-part"]
    if others:
        best = max(tally[row["theory"]]["own_new"] for row in others)
        if best > 0:
            holders = [row["theory"] for row in others if tally[row["theory"]]["own_new"] == best]
            listed = ", ".join(f'<code>{_esc(name)}</code> {tally[name]["own_new"]}' for name in holders[:4])
            items.append(f"<b>No other theory has more than {best} firm pass{'' if best == 1 else 'es'} of its own that differ{'s' if best == 1 else ''} from the status quo&#39;s answer.</b> "
                         f"{listed}{' and ' + str(len(holders) - 4) + ' more' if len(holders) > 4 else ''}. The parts of the status quo are not in this comparison.")
        else:
            items.append("<b>No other theory has a firm pass of its own that differs from the status quo&#39;s answer.</b>")
        beyond = sorted(((adds(row, reference) or 0.0, row["theory"]) for row in others if (adds(row, reference) or 0.0) > 0), key=lambda item: (-item[0], item[1]))
        if beyond:
            total = sum(number for number, _ in beyond)
            items.append(f"<b>{len(beyond)} theor{'y passes' if len(beyond) == 1 else 'ies pass'} something the status quo does not</b> ({total:.0f} such pass{'' if total == 1 else 'es'} in all): "
                         + ", ".join(f"<code>{_esc(name)}</code> {number:.0f}" for number, name in beyond[:8]) + (f" and {len(beyond) - 8} more" if len(beyond) > 8 else "") + ".")
        else:
            items.append("<b>No theory passes something the status quo does not.</b>")
        without = [row for row in others if tally[row["theory"]]["own_new"] == 0]
        lent = sorted(((tally[row["theory"]]["any"], row["theory"]) for row in without if tally[row["theory"]]["any"] > 0), key=lambda item: (-item[0], item[1]))
        text = f"<b>{len(without)} of the {len(others)} other theories have no firm pass of their own.</b>"
        if lent:
            text += (f" {len(lent)} of them show{'s' if len(lent) == 1 else ''} firm passes that are not {'its' if len(lent) == 1 else 'their'} own: known beforehand, a constant, identical to the status quo&#39;s, borrowed or looked up (the most: "
                     + ", ".join(f"<code>{_esc(name)}</code> {number}" for number, name in lent[:3]) + ").")
        items.append(text)
    items.append(WHY_THE_STATUS_QUO_FAILS)
    return '<ul class="findings">' + "".join(f"<li>{item}</li>" for item in items) + "</ul>"


def findings_box(board, rows, tally, counted, path=None, history=None):
    """The box 'What this run shows': the hand-written findings when they are of this run, the computed sentences otherwise (the box
    is never empty), and under either what is new since the previous recorded run."""
    written = findings(counted, path)
    body = written or ('<p class="stale">Computed from this run (the hand-written findings are being rewritten).</p>' + computed_findings(board, rows, tally))
    new = since_previous(board, history)
    return '<h2 id="h-findings">What this run shows</h2>' + body + (f'<p class="meta new">{new}</p>' if new else "")


# The three rows that declare themselves as the standard cosmology with added parameters (each borrows the status quo's
# cosmology); the sentence about them is printed only while they, and nobody else, are the leaders named under the chart.
COSMOLOGY_REFITS = {"chaplygin-gas", "string-swampland", "w0wa-cdm"}


def render(board):
    tally = tallies(board)
    rows = ordered_theories(board, tally)
    reference = board.get("reference")
    evals = board.get("evals", [])
    counted = sum(1 for entry in evals if entry.get("counts", True))
    counted_evals = max([tally.get(row["theory"], {}).get("counted", 0) for row in rows] + [1])
    top_own, step = chart_top(rows, lambda row: elegance(row, tally, reference))
    svg_own, edge_own, named_own = chart(board, rows, tally, "own", top_own, step,
                                         f"N: passes of its own (of {counted_evals} counted evals)", width=1480, height=560)
    by_name = {row["theory"]: row for row in rows}
    others = [row for row in rows if row["theory"] != reference and _is_theory(row) and _kind(row) != "status-quo-part"]
    # The rows with the most firm passes by their own code on answers identical to the status quo's: the reader must be able to
    # see how much own code gives the status quo's answer again (the whisker on the chart).
    listed = sorted((row for row in others if tally.get(row["theory"], {}).get("identical", 0) > 0),
                    key=lambda row: (-tally[row["theory"]]["identical"], row["theory"]))[:8]
    twins = "; ".join(f'{_esc(row["theory"])} {tally[row["theory"]]["identical"]} (N = {tally[row["theory"]]["N"]})' for row in listed)
    highest = max([elegance(row, tally, reference) for row in others] + [0.0])
    holders = [row["theory"] for row in others if elegance(row, tally, reference) == highest and highest > 0]
    finding = (f"No theory other than the status quo and its parts has more than {highest:.0f} firm pass{'' if highest == 1 else 'es'} by its own code "
               f"on answers that are not the status quo&#39;s ({_esc(', '.join(holders[:4]))}{' and others' if len(holders) > 4 else ''})." if highest > 0 else
               "No theory other than the status quo and its parts has a firm pass by its own code on an answer that is not the status quo&#39;s.")
    # How many of the leaders' passes are on evals that the status quo passes too: a different answer, not a better one.
    cells = board.get("cells") or {}
    also, refits = [], []
    for name in holders[:4]:
        mine_new = [entry["id"] for entry in evals if entry.get("counts", True) and _firm(cells.get(f"{name}::{entry['id']}"))
                    and _own(cells[f"{name}::{entry['id']}"]) and not _known(cells[f"{name}::{entry['id']}"])
                    and cells[f"{name}::{entry['id']}"].get("versus_reference") != "identical"]
        shared = sum(1 for eval_id in mine_new if _firm(cells.get(f"{reference}::{eval_id}")))
        fitted = sum(1 for eval_id in mine_new if "in-sample" in (cells[f"{name}::{eval_id}"].get("flags") or []))
        packs_here = sorted({eval_id.split("/")[0] for eval_id in mine_new})
        if mine_new:
            numbers = _int(((by_name[name].get("metadata") or {}).get("parameters") or {}).get("fitted"))
            also.append(f"{_esc(name)} (a model with {numbers} fitted number{'' if numbers == 1 else 's'}): {shared} of {len(mine_new)} on evals that the status quo also passes firmly, "
                        f"{fitted} of {len(mine_new)} on data its own numbers were fitted to (in-sample), all in {_esc(', '.join(packs_here))}")
            refits.append(shared == len(mine_new) and fitted == len(mine_new))
    detail = ""
    if also:
        finding += (" These are refits of data the status quo already fits, with a different answer and the same verdict: they are not runners-up." if all(refits) else "")
        if all(refits) and set(holders) == COSMOLOGY_REFITS:
            finding += " " + _esc(", ".join(sorted(holders)[:-1]) + " and " + sorted(holders)[-1]) + " are the standard cosmology with one or two more fitted numbers."
        detail = "<li>The leaders, one by one: " + "; ".join(also) + ".</li>"
    if twins:
        detail += ("<li>Firm passes by own code on answers identical to the status quo&#39;s (the whisker, not counted in the height), "
                   "for the rows with the most: " + twins + ".</li>")
    packs = counted_packs(board)
    previews = [pack for pack in all_packs(board) if pack not in packs]
    sectors = board.get("sectors") or sorted({sector_of(pack) for pack in packs})
    real = [row for row in rows if _is_theory(row)]
    codes = [row for row in rows if _kind(row) == "engineering"]
    kinds = [kind for kind in KIND_ORDER if any(_kind(row) == kind for row in rows)]
    kind_text = {"status-quo": "the status quo", "status-quo-part": "its parts, each alone", "alternative": "alternatives from the literature",
                 "historical": "historical theories", "engineering": "engineering codes, run as they ship", "fixture": "fixtures",
                 "continuum": "<i>continuum</i>, theories that treat space or matter as a medium, which this repository was built to test"}
    kind_words = "; ".join(kind_text[kind] for kind in KIND_ORDER if kind in kinds and kind != "fixture")
    kind_legend = "".join(f'<span><span class="dot" style="background:{KIND_COLOUR[kind]}"></span>{kind}</span>' for kind in kinds)
    verdict_legend = "".join(f'<span title="{_esc(explanation)}"><span class="sw {css}">{SIGN[css]}</span>{_esc(word)}: {_esc(explanation)}</span>'
                             for css, word, explanation in VERDICTS)
    everywhere = sum(1 for row in real if all(((row.get("sectors") or {}).get(sector) or {}).get("answered") for sector in sectors)) if any(row.get("sectors") for row in real) else \
        sum(1 for row in real if all(((row.get("packs") or {}).get(pack) or {}).get("answered") for pack in packs))
    mine = tally.get(reference, {})
    quo = (f" The status quo has {mine.get('N', 0)} + {mine.get('S', 0)}." if reference in tally else "")
    example = f"{mine.get('N', 0)} + {mine.get('S', 0)}" if mine.get("S") else "28 + 20"
    eras_present = [item for item in ERAS if item[0] in (board.get("eras") or [])]
    era_legend = "".join(f'<span>{_era_tag(key)}{AGE_NAME.get(key, key)}, {years}: {_esc(what)}</span>' for key, _, years, what in eras_present)
    era_words = "; ".join(f"<i>{AGE_NAME.get(key, key)}</i> ({years}: {_esc(what)})" for key, _, years, what in (eras_present or ERAS))
    stances = stances_table(rows)
    featured = featured_box(board, rows, tally)
    ages, ages_note = ages_table(board, rows, tally)
    ages_section = ""
    if ages:
        ages_section = (f'<h2 id="h-ages">By age of discovery</h2>\n<p>An <b>age</b> is the period of physics in which a kind of measurement was first decided, '
                        f'not the year of the best data: {era_words}. Each cell: the firm passes of any kind of one theory, out of the counted evals of one age. '
                        f'The bar under the number says what kind they are, and what became of the other evals of that age; only the green part is in N. {ages_note}</p>\n<div class="legend">{STACK_LEGEND}</div>\n</div>\n{ages}\n<div class="pin">\n')
    # A finding, not a bug: no row has passing answers of its own in two areas of physics that run through the same lines.
    # The caption of the strip of areas, under the first table: computed, both halves.
    wide = [row["theory"] for row in rows if _is_theory(row) and row["theory"] != reference and _kind(row) != "status-quo-part"
            and sum(1 for value in sector_strip(row, tally.get(row["theory"], {}), page_sectors(board)).values() if value == "own") >= 2]
    unified = ((f"{len(wide)} theor{'y' if len(wide) == 1 else 'ies'} other than the status quo and its parts {'is' if len(wide) == 1 else 'are'} green in two or more areas: {_esc(', '.join(wide))}"
                if wide else "No theory other than the status quo and its parts is green in two areas")
               + ("." if shares_lines(rows) else "; and no theory at all has passes of its own in two areas that run through the same lines of its code."))
    unified = f'<p class="verdict" style="border-left-color:#33415c">{unified}</p>'
    _unused = ("" if shares_lines(rows) else
               '<p class="verdict" style="border-left-color:#33415c">No theory here has passing answers of its own in two areas of physics that run through the same lines of its code; '
               'that would be the mark of a unified theory, and the column for it is empty.</p>')
    patchwork = ""
    if any(row["theory"] == "_patchwork" for row in rows):
        patchwork = ('<b>⊞ _patchwork</b> staples published theories together with no idea behind it: it is charged for all the code it borrows and '
                     'credited with none of the answers, which is where any row that mostly imports other theories lands.')
    fixture_names = _esc(", ".join(row["theory"] for row in rows if _kind(row) == "fixture")) or "none on this board"
    oracle_words = f' (the lookup table <i>_oracle</i> has N = {tally["_oracle"]["N"]}: its other passes count as looked up)' if "_oracle" in tally and any(row["theory"] == "_oracle" for row in rows) else ""
    # The example of a borrowed answer that fails is printed only while the board holds it.
    borrowed_fails = ""
    if any(cell.get("verdict") == "FAIL" and "borrows:local-hidden-variables" in (cell.get("flags") or []) for key, cell in cells.items() if key.startswith("fluid4d::")):
        borrowed_fails = " (and can fail, as <i>fluid4d</i>&#39;s borrowed <i>local-hidden-variables</i> answers do)"
    toc = [("h-findings", "What this run shows")] + ([("h-featured", "The rows this repository was built around")] if featured else []) \
        + [("h-charts", "Elegance (the chart)"), ("h-badges", "Badges")] + ([("h-ages", "By age of discovery")] if ages else []) \
        + [("h-economy", "One row per theory"), ("h-packs", "By sector and pack")] \
        + ([("h-stances", "What each theory says where nothing here decides")] if stances else []) + [("h-board", "The full board")]
    toc = " · ".join(f'<a href="#{anchor}">{label}</a>' for anchor, label in toc)
    parts = [f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>physics-evals: the board</title>
<style>{CSS}</style></head><body>
<div class="pin">
<h1>physics-evals: the board</h1>
<p class="meta">Board built {_esc(_when(board.get("generated", "?")))} at commit <code>{_esc(board.get("commit", "?"))}</code> ·
{len(real)} theories{f", {len(codes)} engineering codes" if codes else ""} and {len(rows) - len(real) - len(codes)} fixtures · {len(evals)} evals, {counted} of them counted, in {len(packs)} packs{f" (and {len(previews)} packs that are previews)" if previews else ""} ·
generated by <code>./pe report</code>; this file fetches nothing.</p>
<p class="lede"><b>In one minute.</b> Every theory is asked the same questions through the same interface and never sees the answers; each answer is then checked against the measurement.
A <b>firm pass</b>: the measurement does not exclude the answer under a strict test. The <b>status quo</b>, the row every other row is read against: general relativity, ΛCDM and the Standard Model with the usual fits, used together.
<b>N, the passes of its own</b>: firm passes by a row's own code that were not known beforehand, are not a constant, and, for every row but the status quo and its parts, differ from the status quo's answer.
A pale cell marked <b class="eqb">=</b> is not the row's own answer: it repeats the status quo's, or is borrowed from another row{borrowed_fails}.
A dark hatched cell: the theory gives no answer there; it scores zero.</p>
<p class="toc"><b>On this page:</b> {toc}</p>
<details class="words"><summary>The words used on this page (__TERMS__ entries): open this when a word is not clear</summary>
<ul class="gloss cols">
<li><b>Eval</b>: one question put to nature, with its measured answer. Evals are grouped in <b>packs</b> (atoms, cosmology, …) and the packs in <b>sectors</b>, the areas of physics ({_esc(", ".join(sectors))}). An eval is <b>counted</b> unless its data are already counted by another eval, its errors are not yet to be trusted, or its pack is still a preview; the others are <b>shown, not counted</b> (dimmed), and their tally is printed apart.</li>
<li><b>Firm pass</b>: the measurement does not exclude the theory's answer under a strict χ² test (the answer is taken as exact), and still would not if the error bars were 10% smaller. The passes of its own of a row are printed as <b>N + S</b>: N, and S known beforehand.{quo}</li>
<li><b>Known beforehand</b>{KNOWN_WORDS[len("known beforehand"):]}. The S of “N + S” are such passes; they are kept out of N, out of the chart and out of the order of the rows.</li>
<li><b>Passes of its own</b> (N): the number on the chart. Two quantities are printed, and never mixed. N stands in the headline, on the chart, in the first table and on the cards. <b>Firm passes of any kind</b> stand in the cells by age and by pack: all firm passes of a row, its own or not, with a bar that says what kind each is. An answer is a row's own when the code that produced it is the row's, not borrowed from another row, not looked up in a table, and not a number that stands in the row's files (and, for a row built in this repository, not identical to a published theory's answer). Own code is not yet an own result: a theory that types the status quo's formula again passes by its own code with the status quo's answer, and such a pass is not in N; it is printed in the small line as “+12 = status quo”. {CONSTANT_WORDS} Such a pass is printed as “+8 constant”; the fixture <i>_nothing_happens</i> gets these too, and this holds for every row, the status quo included. A <b>part</b> of the status quo is the status quo restricted to one of the theories it is made of (general relativity alone, ΛCDM alone, …); its answers are the status quo's by construction, and its N counts them in full.</li>
<li><b>Description length</b>: how much it takes to write the theory down so that it runs: the compressed size of its executable code, plus every file it borrows from another theory <i>in full</i>, plus its parameters and the numbers it fits at run time, in kilobits. The universal constants (G, c, ħ and the like) are free for every row. A theory that incorporates another pays for all of it. Comments and docstrings are not charged; that they carry nothing is checked by running every Python row without them (<code>./pe skeleton</code>); rows in other languages are not checked this way.</li>
<li><b>Imported</b>: the share of a row that is someone else's. Where the lines that ran for its passing answers were traced: the share of them that sits in files borrowed from other theories, or that ran only for answers which are another row's. Otherwise: the share of its description length that is borrowed code. A description of the implementation; not a measure of the idea.</li>
<li><b>Closeness</b>: how much of the measured precision an answer reproduces, from 0 to 100%: three right digits of six measured is about 50%. Below zero: the answer is further off than a random draw from a wide range of plausible values. It is generous to wrong answers, and it is not the verdict: an answer can be 98% close and still fail, when the measurement is more precise than the answer. The headline closeness is the mean over sectors, so that each area of physics has one vote however many packs it has.</li>
<li><b>Out of scope</b>: the theory gives no answer. Drawn dark and hatched; scores zero, so a theory that covers one corner of physics is shown as covering one corner. Of the {len(real)} theories, {everywhere} answer{"s" if everywhere == 1 else ""} something in every sector.</li>
<li><b>Age</b> (in the files: era): the period of physics in which a kind of measurement was first decided, not the year of the best data: {era_words}.</li>
<li><b>Unseen share</b>: the part of the cosmic energy budget a theory needs and nobody has observed directly (dark matter, dark energy, a medium), as the theory's own manifest states it; a row that shows another theory's cosmology or galaxy answers inherits that theory's share, and the cell says through whom. <b>Stance</b>: what a theory says on a question that no eval here decides. Neither is scored.</li>
<li><b>Manifest</b>: the file in which a theory declares itself (<code>theories/NAME/theory.yaml</code>): the command that starts it, its parameters and which of them were fitted, what it borrows from other theories, what it invokes, its stances.</li>
<li><b>Fixture</b>: not a theory, a calibration. <i>_noise</i> answers at random, <i>_oracle</i> is a lookup table of the answers, <i>_patchwork</i> staples published theories together with no idea behind them, <i>_nothing_happens</i> answers zero to every question (<i>_halofit</i> and <i>_spline</i> are curve fits used by two galaxy evals).</li>
<li><b>Kinds</b> (the colours): {kind_words}. Rows marked <i>built here</i> were constructed in this repository; every other row is a theory from the literature, except <i>asymmetric-tensor</i>, which is one collaborator's manuscripts.</li>
</ul>
<p class="meta">In full: <a href="docs/SCORING.md">docs/SCORING.md</a>. The same numbers as text: <a href="scoreboard/SCOREBOARD.md">scoreboard/SCOREBOARD.md</a>.</p>
</details>

{findings_box(board, rows, tally, counted)}
{featured}
<div class="boxes">{worked_example(board, rows)}{add_your_own(rows, tally)}</div>
<h2 id="h-charts">Elegance: what a theory passes by itself against what it takes to describe it</h2>
<div class="legend">{kind_legend}<span>◇ fixtures: reference marks, not theories{oracle_words}. One that would stand above the axis or on the frontier line is not drawn; it is named at the top edge with its number</span>
{"<span>□ engineering codes: off-the-shelf codes run as they ship; reference marks; » at the right edge: longer than the scale</span>" if codes else ""}
<span style="color:#2b6a3a">╌╌ frontier: the theories that no other theory beats on both axes (a description no longer, and more passes)</span></div>
<ul class="gloss">
<li><b>Across:</b> the description length of the theory. Borrowed code is charged in full, so a theory that incorporates another theory mostly as it is moves to the <b>right</b>.
<b>Up:</b> N, the passes of its own. Borrowed answers lift nothing, and neither does typing the status quo's formula again.</li>
<li><b>Hollow circles</b> are the status quo and its parts (<i>lambda-cdm</i>, <i>general-relativity</i>, …). {PARTS_WORDS}
The rows that stand at zero are drawn as one grey mark that counts them. The rows this page is about (<i>fluid4d</i>, <i>asymmetric-tensor</i> and its fork) and the fixture <i>_patchwork</i> have a ring around their mark, and their name beside it.</li>
</ul>
<div class="panels">
<figure class="wide"><h3>Elegance</h3>{svg_own}<figcaption>N, the passes of a row's own, against its description length.
<b>{finding}</b> Frontier (no theory is both shorter and passes more): {_esc(", ".join(edge_own)) or "nobody"}.
<details class="how"><summary>How to read the marks, and more about the rows that stand highest</summary>
<ul class="gloss">
<li><b>A faint line running left</b> from a point ends where the theory would stand if borrowed code were free: its length is the charge for borrowing.</li>
<li><b>A faint dotted whisker</b> above a point: further firm passes by the theory's own code on answers identical to the status quo's, shown and not counted.
Above a hollow circle (the status quo or a part of it) the whisker is its passes that were known beforehand.</li>
<li><b>Names:</b> a name is written beside its own mark, and only where it collides with nothing; the other rows are not named. Hover over any point for its name and numbers.</li>
{detail}
</ul>
</details></figcaption></figure>
</div>
{beyond_box(board, rows, tally)}
<p class="meta">{patchwork}</p>

<h2 id="h-badges">Badges <small>light-hearted; each is a sort of the table below by the rule printed under it, and none is a result</small></h2>
<p class="meta">{BADGE_RULES}</p>
{badges_box(board, rows, tally)}

{ages_section}<h2 id="h-economy">One row per theory: what it passes by itself, what it costs to describe, what it invokes</h2>
<p>The rows stand in blocks, each under a line that names it. Inside a block the order is by N, ties by name.
The rows built in this repository come after every theory from the literature, next to the fixtures they are to be read against.
Rows with no pass of their own (N = 0) are folded behind a line that counts them; click “(open)” on that line to see them. The rows this repository was built around are never folded. Click a heading to sort.</p>
<ul class="gloss cols">
<li><b>N + S</b>: the passes of its own, <b style="color:#1b7837">N</b>, plus those of its own that were known beforehand, <b style="color:#4a6aa5">S</b> ({KNOWN_WORDS[len("known beforehand: "):]}). The small grey line under the sum names the firm passes that are not in it: <b>+8 constant</b>, one constant answer that no change of the question moved, on a question where a constant passes (the fixture <i>_nothing_happens</i> gets these too); <b>+12 = status quo</b>, by its own code on answers identical to the status quo's; <b>+9 borrowed</b>, another row's answers; <b>+3 looked up</b>, from a table or from a number in its files. “1 the status quo lacks”: one of the N is on a question the status quo does not pass.</li>
<li><b>Areas of physics</b>: one small square per area, in this order: {_esc(", ".join(page_sectors(board)))}. <span class="strip"><i class="sg"></i></span> a pass of its own there; <span class="strip"><i class="sk"></i></span> only passes known beforehand; <span class="strip"><i class="ss"></i></span> passes, none of them its own; <span class="strip"><i class="sr"></i></span> answers, and passes nothing; <span class="strip"><i class="so"></i></span> out of scope. <b>A unified theory would be green in every square; a stapled one is pale in every square.</b></li>
<li><small class="same">all answers = status quo</small> after a name: the row answers something, and every one of its counted answers is identical to the status quo's or borrowed from it. Nothing on this board tells such a row apart from the status quo.</li>
<li><b>Imported</b>: the share of the row that is someone else's, with a bar <span class="two" style="display:inline-flex;width:54px;vertical-align:middle"><i style="width:40%"></i><u style="width:60%"></u></span> (grey its own, orange imported): code borrowed from another row, and code of its own that ran only for answers identical to another row's. Hover for the two parts and for how they were measured. The tag <small class="imp">mostly imported</small> after a name: more than half of the code it runs is another row's: borrowed files, plus its own lines that ran only for another row's answers. A row that ran no borrowed file is not tagged. The parts of the status quo are not tagged: their code is the status quo's by construction.</li>
<li><b style="color:#2b6a3a">◆ frontier</b>: the row is on the dashed line of the chart. No theory has both a shorter description and more passes of its own. A short theory with two passes can be on it; the mark is a position on the chart and says nothing else.</li>
<li><b style="color:#a3216b;font-weight:400">reads own text</b>: shown only when a check found it. The row was asked again with its comments removed, and answers changed: its prose is part of its calculation, and it is charged for its files whole.</li>
<li><b>Unseen share</b>: the part of the cosmic energy the theory needs and nobody has observed directly. Hover for what it consists of. <b>(through X)</b>: the share is inherited, because the row shows X's cosmology or galaxy answers.</li>
<li><b>Age cells</b>: the firm passes of any kind out of the counted evals of that age. The bar under the number says what kind they are; its colours are under this list. Only the green part is in N.</li>
<li><b>Better verdict where both answer</b>, <b>worse verdict</b>: how many of the row's answers differ from the status quo's and get a better, or a worse, strict verdict than the status quo's answer. A better verdict can rest on numbers fitted to the same data; the passes that do not are in the box “Beyond the status quo”.</li>
<li><b>–</b>: the board has no number for that row (hover for why).</li>
</ul>
<div class="legend">{STACK_LEGEND}{kind_legend}</div>
</div>
{economy_table(board, rows, tally, set(edge_own))}
<div class="pin">
{unified}
<h2 id="h-packs">One row per theory: by sector and pack</h2>
<details class="sect" open><summary>The table by sector and pack: the same rows in the same order (click to close or open)</summary>
<p>Each pack cell: the firm passes of any kind of the row in that pack out of its counted evals, and the bar that says what kind they are, as in the age cells. Under the bar: the closeness over the whole pack, an unanswered eval counting as zero;
and <i>not counted: p of a pass</i>: of the evals of the pack that are shown but not counted, the theory answers a and passes p firmly. Whether an eval is counted is a decision made in this repository, so both tallies are printed.</p>
<p><b>{CLOSENESS_WORDS.split(":", 1)[0]}</b>:{CLOSENESS_WORDS.split(":", 1)[1]}
The closeness of a pack weights each eval by how much it measures, so a row can pass one eval of three and stand near 0% when the other two carry most of what the pack measures.
A dark hatched cell: the theory answers nothing in that pack. The packs stand under their sector; a sector marked “(preview)” has no counted pack yet.</p>
<div class="legend">{STACK_LEGEND}</div>
</div>
{pack_table(board, rows, tally)}
<div class="pin"></div>
</details>
<div class="pin">
{'<h2 id="h-stances">What each theory says where nothing here decides</h2><p>A stance is <b>not scored</b>: no eval on this board decides these questions. Each cell is the word of the row&#39;s own manifest; hover for its reason. The first column is the unseen share of the cosmic energy, as in the first table (“through X”: inherited by showing X&#39;s answers). An answer longer than a line is cut with “…”; it is printed in full under the table. A dash (–) means the manifest says nothing about it; “not addressed” is printed only where the manifest itself says that the theory does not address the question.</p></div>' + stances + '<div class="pin">' if stances else ""}
<h2 id="h-board">The full board: every eval against every theory</h2>
<p>The colour and the large sign of a cell are the <b>strict verdict</b>: ✓ a firm pass, ✗ a fail, ~ a tension. The small number is the closeness in percent. It is not the verdict: an answer can be 98% close and still fail, when the measurement is more precise than the answer. The header row and the eval names stay in place while you scroll.
Hover over a cell for χ²/dof, σ and the flags on how the answer was produced. The columns marked ★ are the rows this repository was built around.</p>
<div class="legend">{verdict_legend}<span><span class="sw p s" style="box-shadow:inset 0 0 0 100px #ffffff73;color:#0d3d1c">✓ <b style="background:#33415c;color:#fff;padding:0 3px;font-size:9px;border-radius:2px">=</b></span>paler, with “=”: not the theory's own (identical to the status quo's answer, or borrowed from another theory)</span>
<span><span class="sw p c">✓</span>magenta corner: a measured value of the eval is written in the theory's files</span>
<span><span class="sw p k">✓</span>blue corner: known beforehand (the eval's author knew this answer) or changed after its score was seen; such a pass is not counted in N</span>
<span style="color:#777;font-style:italic">dimmed row: shown but not counted</span></div>
{f'<div class="legend">{era_legend}</div>' if era_legend else ""}
</div>
<input type="checkbox" id="headline-only" class="ctl"><label for="headline-only"> headline theories only</label>
<input type="checkbox" id="counted-only" class="ctl"><label for="counted-only"> counted evals only</label>
<input type="checkbox" id="by-era" class="ctl"><label for="by-era"> group by age instead of by pack</label>
{board_table(board, rows, tally)}
<div class="pin"><p class="meta" style="margin-top:18px">The same numbers as text, with how each answer was produced (numbers carried, numbers fitted, probes):
<a href="scoreboard/SCOREBOARD.md">scoreboard/SCOREBOARD.md</a>. What the words mean: <a href="docs/SCORING.md">docs/SCORING.md</a>.
This page is rewritten by <code>./pe run</code> and <code>./pe report</code>; <code>tools/screenshot.sh</code> redraws its pictures in the README.
Calibration fixtures ({fixture_names}) are columns here; the entries built to fool the scoring are listed in <a href="scoreboard/SCOREBOARD.md">scoreboard/SCOREBOARD.md</a>.</p></div>
<script>{JS}</script>
</body></html>
"""]
    page = "".join(parts)
    words = page.split('<details class="words">', 1)[1].split("</details>", 1)[0].count("<li>")
    return page.replace("__TERMS__", str(words))


def write_index(board, path=None):
    """Write the page from a board dictionary (what scoreboard.build returns, or scoreboard.json read back)."""
    path = INDEX if path is None else path
    text = render(board)
    temporary = str(path) + ".tmp"
    with open(temporary, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.replace(temporary, path)
    return path


# ---------------------------------------------------------------------------------------------------------------
# the pictures for the README

def find_chrome():
    """A Chrome or Chromium to draw the page with: PE_CHROME, the one puppeteer keeps in its cache, or one on the PATH."""
    candidates = [os.environ.get("PE_CHROME")] + sorted(glob.glob(os.path.expanduser("~/.cache/puppeteer/chrome/*/chrome-*/chrome")), reverse=True)
    candidates += sorted(glob.glob("/home/*/.cache/puppeteer/chrome/*/chrome-*/chrome"), reverse=True)
    for name in ("google-chrome", "chromium", "chromium-browser"):
        for folder in os.environ.get("PATH", "").split(os.pathsep):
            candidates.append(os.path.join(folder, name))
    for candidate in candidates:
        if candidate and os.path.isfile(candidate) and os.access(candidate, os.X_OK):
            return candidate
    return None


def _shoot(chrome, index, width, height, target):
    """One headless-Chrome picture of the whole page at the given window width, the blank tail cut off."""
    from PIL import Image

    for _ in range(3):
        subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        f"--screenshot={target}", f"--window-size={width},{height}", index.as_uri() if hasattr(index, "as_uri") else "file://" + str(index)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
        image = Image.open(target).convert("RGB")
        pixels = image.load()
        bottom = image.height - 1
        while bottom > 0 and all(pixels[x, bottom] == (255, 255, 255) for x in range(0, image.width, 7)):
            bottom -= 1
        if bottom < image.height - 8:                                 # the page ends inside the window
            break
        height *= 2
    return image.crop((0, 0, image.width, min(image.height, bottom + 24)))


def _rules(image):
    """The y of each section heading's rule (a thin dark line across the left of the page, with the page's white above and below
    it), in the order of the headings.  The gaps between the lines of text in a dark table heading are thin and dark too, but
    not between white rows."""
    pixels = image.load()
    columns = range(40, min(640, image.width), 8)
    light = lambda y: 0 <= y < image.height and all(min(pixels[x, y]) > 200 for x in columns)      # noqa: E731
    found, run = [], 0
    for y in range(image.height):
        dark = all(max(pixels[x, y]) < 70 for x in columns)
        if not dark and 1 <= run <= 3 and light(y) and light(y - run - 1):
            found.append(y - run)
        run = run + 1 if dark else 0
    return found


def _trim_right(image, margin=18):
    """The picture without the white to the right of what is drawn (a table is narrower than the window it was drawn in)."""
    pixels = image.load()
    right = image.width - 1
    while right > 0 and all(min(pixels[right, y]) > 245 for y in range(0, image.height, 9)):
        right -= 1
    return image.crop((0, 0, min(image.width, right + margin), image.height))


def _heading(text, anchor):
    """Which section heading (0 for the first <h2> of the page) carries the given id; None if the page has none."""
    where = text.find(f'<h2 id="{anchor}"')
    return None if where < 0 else text[:where].count("<h2")


def _slices(image, slices, gap=30):
    """One picture made of horizontal slices of another, one under the other; between two slices a grey line says that the
    page goes on there."""
    from PIL import Image, ImageDraw, ImageFont

    try:
        font = ImageFont.load_default(15)                           # Pillow 10.1 and later: a scalable default font
    except TypeError:
        font = ImageFont.load_default()
    slices = [(max(0, top), min(image.height, bottom)) for top, bottom in slices if bottom > top]
    out = Image.new("RGB", (image.width, sum(bottom - top for top, bottom in slices) + gap * (len(slices) - 1)), (255, 255, 255))
    draw, y = ImageDraw.Draw(out), 0
    for index, (top, bottom) in enumerate(slices):
        out.paste(image.crop((0, top, image.width, bottom)), (0, y))
        y += bottom - top
        if index + 1 < len(slices):
            draw.rectangle((0, y, image.width, y + gap - 1), fill=(236, 236, 232))
            draw.text((18, y + gap // 2 - 9), "· · ·   the table goes on in index.html   · · ·", fill=(90, 90, 90), font=font)
            y += gap
    return out


def screenshot(index=None, folder=None, narrow=1760):
    """The pictures for the README, drawn from index.html by headless Chrome.  Returns the names written.

    index.png        the top of the page, at a window narrow enough to stay legible in a README: what the run shows, the rows
                     this repository was built around, one question worked, the chart, the badges and the ages of discovery
    index_packs.png  three cuts, one under the other: the top of the first table (one row per theory: its pass number,
                     description length, imported share, ages), the top of the table by sector and pack, the top of the stances
    index_board.png  the full board, every eval against every theory, at the width it needs
    index_full.png   the whole page in one picture"""
    from PIL import Image

    index = INDEX if index is None else index
    folder = paths.SCOREBOARD if folder is None else folder
    chrome = find_chrome()
    if chrome is None:
        raise RuntimeError("no Chrome found (set PE_CHROME to a Chrome or Chromium binary)")
    text = open(index, encoding="utf-8").read()
    columns = text.split('id="board"', 1)[1].split("</thead>", 1)[0].count('<th class="th') if 'id="board"' in text else 40
    rows = text.count("<tr")
    name = re.search(r'id="board" style="--name:(\d+)px', text)
    width = max(narrow, (int(name.group(1)) if name else 262) + 26 * columns + 40)
    height = 2400 + 40 * rows                                         # generous: the blank tail is trimmed
    economy_at, packs_at, stances_at, board_at = (_heading(text, anchor) for anchor in ("h-economy", "h-packs", "h-stances", "h-board"))
    full = _shoot(chrome, index, width, height, folder / "index_full.png")
    pictures = {"index_full.png": full}
    rules = _rules(full)
    if board_at is not None and len(rules) > board_at:
        pictures["index_board.png"] = _trim_right(full.crop((0, rules[board_at] - 8, full.width, full.height)))
    scratch = folder / "index_narrow.tmp.png"                        # not index.png: a reader of the folder must never meet a half-made picture
    top = _shoot(chrome, index, narrow, height, scratch) if width > narrow else full
    if scratch.exists():
        scratch.unlink()
    rules = _rules(top)
    if None not in (economy_at, packs_at, board_at) and len(rules) > board_at:
        pictures["index.png"] = top.crop((0, 0, top.width, rules[economy_at] - 12))
        after_packs = rules[stances_at] if stances_at is not None else rules[board_at]
        cuts = [(rules[economy_at] - 8, min(rules[economy_at] + 1900, rules[packs_at] - 12)), (rules[packs_at] - 8, min(rules[packs_at] + 1650, after_packs - 12))]
        if stances_at is not None:
            cuts.append((rules[stances_at] - 8, min(rules[stances_at] + 1250, rules[board_at] - 12)))
        pictures["index_packs.png"] = _slices(top, cuts)
    else:
        pictures["index.png"] = top.crop((0, 0, top.width, min(top.height, 1900)))
    for name, picture in pictures.items():
        # A 256-colour palette (octree, no dithering) keeps the flat colours of the page and is a third of the true-colour file.
        picture.quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(folder / name, optimize=True)
    return sorted(pictures)


if __name__ == "__main__":
    import json
    from pathlib import Path
    # python3 -m harness.html [board.json] [--out=FOLDER] [--screenshot]     (FOLDER: write the page and the pictures elsewhere, for a look)
    source = next((Path(argument) for argument in sys.argv[1:] if not argument.startswith("--")), paths.SCOREBOARD / "scoreboard.json")
    out = next((Path(argument.split("=", 1)[1]).resolve() for argument in sys.argv[1:] if argument.startswith("--out=")), None)
    page = write_index(json.loads(source.read_text(encoding="utf-8")), out / "index.html" if out else None)
    print(f"wrote {page}")
    if "--screenshot" in sys.argv:
        print("wrote " + ", ".join(screenshot(page, folder=out)))
