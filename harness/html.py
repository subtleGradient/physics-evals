"""The double-clickable board:  ./pe report  ->  index.html in the repository root.

One self-contained file (inline CSS, inline SVG, a little optional script; nothing is fetched), built from the
same dictionary as scoreboard/scoreboard.json.  It is readable with scripting off: the tables and the picture
are static, the 'headline theories only' switch is a CSS checkbox, and script only adds sorting and a column
highlight.  A cell a theory does not answer is drawn dark and hatched and says OUT OF SCOPE, so that a blank
can never be read as 'nothing wrong here'.
"""
from pathlib import Path
import glob
import html as html_module
import math
import os
import subprocess
import sys

from . import paths, scope as scope_module

INDEX = paths.ROOT / "index.html"
# What the colours stand for.  'blessed' is not a kind but a tag (docs/TAGS.md): a row tagged blessed is drawn as blessed
# whatever its kind.  The retired kinds 'status-quo' and 'status-quo-part' are read by harness/theory.py as 'established'.
KIND_ORDER = ["blessed", "engineering", "continuum", "alternative", "historical", "fixture"]
KIND_COLOUR = {"blessed": "#111111", "engineering": "#2a9d8f", "continuum": "#d9661f", "alternative": "#1f77b4", "historical": "#8a5fb5", "fixture": "#8c8c8c"}
# The short list behind the 'headline theories only' switch (names that do not exist are skipped).  Every blessed row is
# a main row too.
HEADLINE = ["general-relativity", "lambda-cdm", "standard-model", "quantum-theory", "maxwell-electrodynamics",
            "string-theory", "loop-quantum-gravity", "asymptotic-safety", "mond", "newton", "local-hidden-variables", "pilot-wave",
            "geometric-unity", "wolfram-model", "hydrino-gutcp", "quantized-inertia", "eng-camb", "eng-rebound", "eng-mujoco", "eng-pypde",
            "fluid4d", "asymmetric-tensor", "asymmetric-tensor-fork", "_patchwork", "_noise", "_oracle"]


def _versus(row):
    """The row's comparison with the blessed rows (harness/scoreboard.py)."""
    return row.get("versus_blessed") or {}


def _blessed(row):
    return bool(row.get("blessed"))


def headline_rows(board, rows):
    """The main rows, shown when 'all theories' is not ticked: the short list above, the blessed rows, every row with a
    firm pass of its own that no other blessed row has, and every badge holder."""
    names = set(HEADLINE) | {row["theory"] for row in rows if _blessed(row)}
    names |= {badge.get("theory") for badge in (board.get("badges") or [])}
    for row in rows:
        if _kind(row) not in ("fixture", "engineering") and (_num(_versus(row).get("distinct_firm_pass")) or 0) > 0:
            names.add(row["theory"])
    return names


ERA_HEAD = {"cross-sector": "needs two sectors"}                       # the heading of the column of two-sector evals
HEAT = ["#b2182b", "#f4a582", "#fddbc7", "#d9f0d3", "#5aae61", "#1b7837"]
# class, word on the legend, explanation
VERDICTS = [("p", "PASS", "firm pass of the strict test"),
            ("m", "pass?", "marginal pass: the held-out cases or the bootstrap disagree; not counted as a pass"),
            ("t", "tension", "between the pass and the fail band (3 to 5 sigma by default)"),
            ("f", "FAIL", "excluded by the strict test"),
            ("r", "partial", "answered only part of the cases"),
            ("e", "error", "malformed, late or circular answer"),
            ("d", "todo", "no answer in a pack the theory claims, marked todo: an owned, acknowledged failure (a fail on the strict side)"),
            ("g", "gap", "no answer in a pack the theory claims: an owned gap (a fail on the strict side)"),
            ("n", "·", "no result for a reason outside the theory (not run, library not installed here)"),
            ("o", "out of scope", "no answer, outside the packs the theory claims: neutral")]
CLASS_WORD = {"p": "PASS", "m": "PASS (marginal, not counted as a pass)", "t": "TENSION", "f": "FAIL", "r": "PARTIAL", "e": "ERROR",
              "o": "OUT OF SCOPE", "u": "UNSCORED", "d": "TODO", "g": "OWNED GAP", "n": "NOT RUN HERE"}


def _num(value):
    """A finite float, or None."""
    if value is None or isinstance(value, bool):
        return None
    try:
        value = float(value)
    except (TypeError, ValueError):
        return None
    return value if math.isfinite(value) else None


def _esc(text):
    return html_module.escape(str(text), quote=True)


def _kind(row):
    if _blessed(row):
        return "blessed"
    return row.get("kind") if row.get("kind") in KIND_ORDER else "alternative"


def _told(row):
    """The cost of a row: the description length of everything it runs, in kbit (harness/complexity.py), plus ten bits
    per number fitted at run time.  Boards older than that measure fall back on the bits of numbers told."""
    described = _num((row.get("complexity") or {}).get("description_bits"))
    fitted = _num(row.get("runtime_fit_bits")) or 0.0
    if described is None:
        return (_num(row.get("knob_bits")) or 0.0) + fitted
    return (described + fitted) / 1000.0


def _imported(row):
    return _num((row.get("complexity") or {}).get("imported_share"))


def _breadth(row):
    return max(0.0, _num(row.get("breadth")) or 0.0)


def ordered_theories(board):
    """The blessed rows; the engineering libraries; the rows with a firm pass of their own that no blessed row has; every
    other published theory by closeness; the rows built in this repository; the fixtures, the patchwork first.  Rows built
    here come last among the theories, next to the fixture they are to be read against, so that position never flatters
    them.  The red team's cheats are not on this page."""
    rows = [row for row in board.get("theories", []) if not row["theory"].startswith("_cheat_")]

    def key(row):
        name = row["theory"]
        if _kind(row) == "blessed":
            return (1, -_breadth(row), 0.0, name)
        if _kind(row) == "engineering":                             # installed libraries answering through adapters: implementations, not theories
            return (1.5, -_breadth(row), 0.0, name)
        if _kind(row) == "fixture":
            return (5, 0.0 if name == "_patchwork" else 1.0, -_breadth(row), name)
        own = solid(row, "firm") or 0.0
        if own > 0:
            return (2, -own, _told(row), name)
        return (4 if row.get("built_here") else 3, -_breadth(row), 0.0, name)

    return sorted(rows, key=key)


def classify(cell, in_scope=False):
    """The strict verdict of a cell as a one-letter CSS class.  No answer (no cell, or an abstention) is, in a pack the row
    claims (harness/scope.py), a TODO ('d'), an owned gap ('g') or not run here ('n'); outside it, neutral out of scope ('o')."""
    state = (cell or {}).get("scope_state")
    if cell is None or cell.get("verdict") == "ABSTAIN":
        if state in ("todo", "gap", "unrun"):
            return {"todo": "d", "gap": "g", "unrun": "n"}[state]
        if not in_scope or state == "out":
            return "o"
        return {"todo": "d", "gap": "g", "unrun": "n"}[scope_module.cell_state(cell and cell.get("verdict"), None, (cell or {}).get("reason"), True)]
    verdict = cell.get("verdict")
    if verdict == "PASS":
        return "m" if cell.get("marginal") else "p"
    return {"TENSION": "t", "FAIL": "f", "PARTIAL": "r", "ERROR": "e"}.get(verdict, "u")


def _heat(fraction):
    """Background and text colour for a closeness between 0 and 1."""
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


def _bits(value):
    return "none" if value < 1 else f"{value:,.0f}"


# ---------------------------------------------------------------------------------------------------------------
# the Pareto picture

def scores(row, metric):
    """(total, distinct) on one of the two axes, 'closeness' in percent or 'firm' in evals.

    total counts every answer; distinct counts only the row's own answers on evals where no other blessed row does as
    well (not identical to a blessed row's, not borrowed).  distinct is None where the board does not say (a board
    written before the field existed, a fixture).  A blessed row is read like any other, against the other blessed rows."""
    versus = _versus(row)
    if metric == "firm":
        # The solid marker: firm passes of the row's own that could have failed and that no other blessed row has.  (For an
        # hour it was 'passes not run from borrowed code'; the reviewer showed that this rewards retyping a published
        # answer exactly as the old bits-told axis rewarded borrowing it, and put the lead's own fork on top.)
        total, distinct = float(row.get("counted_PASS", 0) or 0), _num(versus.get("distinct_firm_pass"))
    else:
        total, distinct = 100 * _breadth(row), _num(row.get("distinct_breadth"))
        distinct = None if distinct is None else 100 * max(0.0, distinct)
    if _kind(row) == "fixture":
        return total, None
    return total, (None if distinct is None else min(distinct, total))


def solid(row, metric):
    """Where the solid marker of a theory goes: what it says that no other blessed row does."""
    total, distinct = scores(row, metric)
    return total if distinct is None else distinct


def frontier(rows, metric="closeness"):
    """The real theories that no other real theory beats on both axes: told less or the same, and scoring more with its own answers.
    Fixtures are not candidates, and neither is the blessed column, which is not a row."""
    best, chosen = 0.0, []
    candidates = [row for row in rows if _kind(row) != "fixture"]
    for row in sorted(candidates, key=lambda row: (max(_told(row), 1.0), -solid(row, metric))):
        if solid(row, metric) > best:
            best = solid(row, metric)
            chosen.append(row)
    return chosen


def _counted(row):
    return sum(int(pack.get("evals", 0)) for pack in (row.get("packs") or {}).values())


def _overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def _marker(x, y, colour, filled, edge=False):
    if filled:
        return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6 if edge else 4.5}" fill="{colour}" stroke="{"#2b6a3a" if edge else "#fff"}" '
                f'stroke-width="{2.5 if edge else 1}"/>')
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#fff" fill-opacity="0.7" stroke="{colour}" stroke-width="1.6"/>'


def pareto_svg(board, rows, metric="closeness", top_value=100.0, step=10.0, unit="%", axis="closeness over all packs: mean over packs, out of scope = 0",
               width=770, height=610):
    """One panel: what a theory scores against the bits it had to be told.

    Solid marker: with the row's own answers on evals where no other blessed row does as well.  Hollow marker, joined to
    it: with every answer.  The frontier runs through the solid markers.  The blessed column is not a row and is not drawn."""
    blessed = {row["theory"] for row in rows if _blessed(row)}
    left, right, top, bottom = 58, 34, 22, 52
    told_max = max([max(_told(row), 1.0) for row in rows] + [10.0])
    decades = max(1, math.ceil(math.log10(told_max) + 0.08))
    plot_w, plot_h = width - left - right, height - top - bottom
    pad = 26                                                       # room left of '1 = none' so that those points are not on the axis

    def sx(told):
        return left + pad + (plot_w - pad - 10) * math.log10(max(told, 1.0)) / decades

    def sy(score):
        return top + 12 + (plot_h - 24) * (1.0 - score / top_value)

    out = [f'<svg class="pareto" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" '
           f'aria-label="Pareto frontier: {_esc(axis)} against description length" xmlns="http://www.w3.org/2000/svg" font-family="Helvetica,Arial,sans-serif">',
           f'<rect x="{left}" y="{top}" width="{plot_w}" height="{plot_h}" fill="#fcfcfb" stroke="#999"/>']
    for tick in range(0, int(top_value / step + 1e-9) + 1):
        y = sy(tick * step)
        out.append(f'<line x1="{left}" x2="{left + plot_w}" y1="{y:.1f}" y2="{y:.1f}" stroke="#e4e4e0"/>'
                   f'<text x="{left - 7}" y="{y + 4:.1f}" font-size="12" text-anchor="end" fill="#333">{tick * step:g}{unit}</text>')
    for decade in range(decades + 1):
        x = sx(10 ** decade)
        label = f"{10 ** decade:,}"
        out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{top}" y2="{top + plot_h}" stroke="#e4e4e0"/>'
                   f'<text x="{x:.1f}" y="{top + plot_h + 17}" font-size="12" text-anchor="middle" fill="#333">{label}</text>')
    out.append(f'<text x="{left + plot_w / 2}" y="{height - 8}" font-size="13" text-anchor="middle" fill="#111">description length in kbit: everything the row runs, borrowed code included '
               '(log scale)</text>')
    out.append(f'<text transform="translate(16 {top + plot_h / 2}) rotate(-90)" font-size="13" text-anchor="middle" fill="#111">'
               f'{_esc(axis)}</text>')
    out.append(f'<text x="{left + 10}" y="{top + 16}" font-size="12" fill="#2b6a3a" font-style="italic">↖ reproduces much, told little</text>')

    # One entry per theory: x, the y of its solid marker (None: it has none), the y of its hollow marker (None: the same place).
    points = []
    for row in rows:
        total, distinct = scores(row, metric)
        x, y_total = sx(_told(row)), sy(total)
        if _kind(row) == "fixture":
            points.append((row, x, None, y_total))
        elif distinct is None or abs(sy(distinct) - y_total) < 3:
            points.append((row, x, sy(total if distinct is None else distinct), None))
        else:
            points.append((row, x, sy(distinct), y_total))
    edge = frontier(rows, metric)
    on_edge = {row["theory"] for row in edge}
    corners = [(sx(_told(row)), sy(solid(row, metric))) for row in edge]
    if edge:
        path = []
        for index, (x, y) in enumerate(corners):
            if index:
                path.append(f"L{x:.1f} {corners[index - 1][1]:.1f}")
            path.append(f"{'L' if index else 'M'}{x:.1f} {y:.1f}")
        path.append(f"L{left + plot_w:.1f} {corners[-1][1]:.1f}")
        area = f"M{corners[0][0]:.1f} {top + plot_h} L" + " ".join(path)[1:] + f" L{left + plot_w:.1f} {top + plot_h} Z"
        out.append(f'<path d="{area}" fill="#2b6a3a" fill-opacity="0.05"/>')
        out.append(f'<path d="{" ".join(path)}" fill="none" stroke="#2b6a3a" stroke-width="2" stroke-dasharray="7 4"><title>Pareto frontier: '
                   'no real theory is both told less and scores more with its own answers than a theory on this line</title></path>')

    # Labels: the frontier and the headline first, each at the first free place around its marker, with a leader line when far.
    def anchor(item):
        return item[1], (item[2] if item[2] is not None else item[3])

    def anchors(item):                                              # the name may hang on either marker of a pair
        if item[0]["theory"] in ghosts and item[2] is not None:     # ... but a row built here is named where its solid marker is
            return [(item[1], item[2])]
        return [(item[1], y) for y in (item[2], item[3]) if y is not None]

    floor = 0.5
    named = {"_patchwork", "_oracle", "_noise"} | on_edge | {name for name in blessed if name in HEADLINE}
    named |= {row["theory"] for row in rows if _kind(row) != "fixture" and (solid(row, metric) or 0.0) >= floor}
    # The continuum rows of the headline list (the subject of the repository) are named too, in grey, on their grey
    # circles: a reader looking for them must find them, and must not take the grey circle for a result.
    ghosts = {row["theory"] for row in rows if _kind(row) == "continuum" and row["theory"] in HEADLINE} - named
    named |= ghosts
    order = sorted(points, key=lambda item: (item[0]["theory"] not in on_edge, item[0]["theory"] != "_patchwork", item[0]["theory"] not in ghosts, not _blessed(item[0]),
                                             item[0]["theory"] not in HEADLINE, anchor(item)[1]))
    taken = []
    for row, x, y_solid, y_hollow in points:
        for y in (y_solid, y_hollow):
            if y is not None:
                taken.append((x - 7, y - 7, x + 7, y + 7))
        if y_solid is not None and y_hollow is not None:
            taken.append((x - 2, min(y_solid, y_hollow), x + 2, max(y_solid, y_hollow)))
    for index, (x, y) in enumerate(corners):                      # the frontier line is not to be written over
        following = corners[index + 1][0] if index + 1 < len(corners) else left + plot_w
        taken.append((x, y - 3, following, y + 3))
        if index:
            taken.append((x - 3, y, x + 3, corners[index - 1][1]))
    labels, numbered = [], []
    placed = set()
    if metric == "firm":
        # The rows built here: a list at the floor, right of the blessed rows, largest total at the bottom.  Each
        # name stands level with its solid marker (what the row adds), never beside the ring of what it borrows.
        stack = sorted((item for item in points if item[0]["theory"] in ghosts and item[2] is not None),
                       key=lambda item: -scores(item[0], metric)[0])
        anchor_x = max([x for row, x, _, _ in points if row["theory"] in blessed] + [left + 0.55 * plot_w])
        for index, item in enumerate(stack):
            row = item[0]
            total, distinct = scores(row, metric)
            text = f"{row['theory']}\n{0 if distinct is None else distinct:.0f} own, {total:.0f} in all"   # two lines: name, numbers
            text_w = 6.3 * len(row["theory"]) + 4
            x0 = min(anchor_x + 14, left + plot_w - 4 - text_w)
            y1 = sy(0) - 5 - 28 * index
            box = (x0, y1 - 26, x0 + text_w, y1)
            taken.append(box)
            labels.append((row, item[1], item[2], box, 99, text))
            placed.add(row["theory"])
    angles = [20, -20, 0, 50, -50, 160, -160, 180, 130, -130, 90, -90, 70, -70, 110, -110]
    # A point with no room for its name gets a number instead, and the caption spells the numbers out.
    # On a crowded panel only the headline rows and the frontier are written out; the rest are numbered from the start.
    # Only what carries meaning is named: the main blessed rows, the fixtures, and the rows that add something of
    # their own (a solid marker above the floor).  Every other point is a faint circle with its name in the tooltip.
    for attempt, item in [(0, item) for item in order]:
        row = item[0]
        name = row["theory"]
        if name in placed:
            continue
        if not attempt and named is not None and name not in named:
            continue
        if attempt and any(entry[0] is row for entry in labels):
            continue
        if attempt:
            numbered.append(name)
            name = str(len(numbered))
        elif name in ghosts:
            # A row built here is named with both its numbers, so that nobody reads its grey circle as a result.
            total, distinct = scores(row, metric)
            name = f"{name}: {0 if distinct is None else distinct:.0f} own, {total:.0f} in all" if metric == "firm" else name
        text_w, text_h = (7.0 if name in on_edge or name == "_patchwork" else 6.3) * len(name) + 4, 13
        done = False
        for radius, (x, y), angle in ((radius, place, angle) for radius in ((8, 14, 20, 28, 40, 56) if attempt else (10, 22, 36, 52, 70, 92, 120, 150, 190, 240, 300))
                                      for place in anchors(item) for angle in angles):
            cosine, sine = math.cos(math.radians(angle)), math.sin(math.radians(angle))
            ax, ay = x + radius * cosine, y - radius * sine
            x0 = ax if cosine > 0.3 else ax - text_w if cosine < -0.3 else ax - text_w / 2
            y0 = ay - text_h if sine > 0.5 else ay if sine < -0.5 else ay - text_h / 2
            box = (x0, y0, x0 + text_w, y0 + text_h)
            if box[0] < left + 2 or box[2] > left + plot_w - 2 or box[1] < top + 2 or box[3] > top + plot_h - 2:
                continue
            if not attempt and row["theory"] in ghosts and box[1] < sy(0.15 * top_value):
                continue                                            # a row built here is named near the floor, where its marker is
            if any(_overlap(box, other) for other in taken):
                continue
            taken.append(box)
            labels.append((row, x, y, box, radius, name))
            done = True
            break
        if attempt and not done:                                    # no room even for a number: write it over the point
            x, y = anchor(item)
            labels.append((row, x, y, (x + 5, y - 14, x + 5 + text_w, y - 1), 0, name))
    for row, x, y, box, radius, text in labels:
        if radius > 12:
            tx, ty = min(max(x, box[0]), box[2]), min(max(y, box[1]), box[3])
            out.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="#888" stroke-width="0.7"/>')
    for row, x, y_solid, y_hollow in sorted(points, key=lambda item: item[0]["theory"] in on_edge):
        kind, name = _kind(row), row["theory"]
        colour = KIND_COLOUR[kind]
        total, distinct = scores(row, metric)
        versus = _versus(row)
        title = f"{name} ({row.get('kind')}{', blessed' if name in blessed else ''}): closeness over all packs {100 * _breadth(row):.1f}%, firm passes {row.get('counted_PASS', 0)} of {_counted(row)}, description {_bits(_told(row))} kbit"
        if distinct is not None:
            title += (f"; with only its own answers where no other blessed row does as well: {distinct:.1f}%" if metric == "closeness"
                      else f"; of them {distinct:.0f} its own, where no other blessed row passes firmly")
        if kind != "fixture":
            title += f"; {int(versus.get('identical', 0) or 0)} of its {int(versus.get('answers', 0) or 0)} answers are identical to {'another' if name in blessed else 'a'} blessed row's"
        title += " — on the frontier" if name in on_edge else ""
        shapes = []
        if name == "_patchwork":                                    # a union of other rows' answers: its own marker
            y = y_hollow
            shapes.append(f'<rect x="{x - 6:.1f}" y="{y - 6:.1f}" width="12" height="12" fill="#ffd21f" stroke="#111" stroke-width="1.8"/>'
                          f'<path d="M{x - 6:.1f} {y:.1f} H{x + 6:.1f} M{x:.1f} {y - 6:.1f} V{y + 6:.1f}" stroke="#111" stroke-width="1.2"/>')
        elif kind == "fixture":
            y = y_hollow
            shapes.append(f'<path d="M{x:.1f} {y - 6:.1f} L{x + 6:.1f} {y:.1f} L{x:.1f} {y + 6:.1f} L{x - 6:.1f} {y:.1f} Z" fill="#fff" stroke="{colour}" stroke-width="1.6"/>')
        else:
            # The hollow marker (every answer, borrowed ones included) is a grey ghost: consistency, not a result.
            shown = name in ghosts                                  # the rows built here: rings in their colour
            ghost = colour if shown else "#9a9a9a"
            faint = ' opacity="0.85"' if shown else ' opacity="0.45"'
            if y_solid is not None and y_hollow is not None:
                shapes.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y_solid:.1f}" y2="{y_hollow:.1f}" stroke="{ghost}" stroke-width="{1.2 if name in ghosts else 0.8}" stroke-dasharray="2 3" opacity="{0.85 if name in ghosts else 0.45}"/>')
            if y_hollow is not None:
                shapes.append(f'<g{faint}>{_marker(x, y_hollow, ghost, False)}</g>')
            if y_solid is not None:
                shapes.append(_marker(x, y_solid, colour, True, name in on_edge))
        out.append(f'<g>{"".join(shapes)}<title>{_esc(title)}</title></g>')
    for row, x, y, box, radius, text in labels:
        name = row["theory"]
        weight = ' font-weight="bold"' if name in on_edge or name == "_patchwork" else ""
        style = ' font-style="italic"' if _kind(row) == "fixture" else ""
        colour = "#111" if name == "_patchwork" else "#9a4a06" if name in ghosts else KIND_COLOUR[_kind(row)]
        strong = name in on_edge or name == "_patchwork" or name in blessed or name in ghosts or (solid(row, metric) or 0.0) > 0.0
        fade = "" if strong else ' fill-opacity="0.55"'
        if "\n" in text:                                            # a row built here: its name, and under it its two numbers
            first, second = text.split("\n", 1)
            out.append(f'<text x="{box[0] + 2:.1f}" y="{box[1] + 11:.1f}" font-size="11.5" fill="{colour}">{_esc(first)}</text>'
                       f'<text x="{box[0] + 2:.1f}" y="{box[3] - 3:.1f}" font-size="10.5" fill="{colour}">{_esc(second)}</text>')
            continue
        out.append(f'<text x="{box[0] + 2:.1f}" y="{box[3] - 3:.1f}" font-size="11.5" fill="{colour}"{weight}{style}{fade}>{_esc(text)}</text>')
    out.append("</svg>")
    key = "; ".join(f"{index + 1} {name}" for index, name in enumerate(numbered))
    return "\n".join(out), [row["theory"] for row in edge], key


# ---------------------------------------------------------------------------------------------------------------
# the charts within each row's own scope

MIN_SCOPE = 5                    # counted evals in scope below which a row is drawn but cannot be on the frontier
SCOPE_STATES = [                 # (key, colour or CSS background, word, explanation); the order of the segments of a bar
    ("own", "#1b7837", "own firm pass", "a firm pass that is the row's own: not borrowed, not identical to another blessed or published row's answer, and could have failed"),
    ("firm", "#8fcf9b", "firm pass, not its own", "a firm pass on an answer that is borrowed, identical to another row's, or flagged as unable to fail (in-sample, restated, carries-answer, ...)"),
    ("rest", "#f5b83d", "neither", "answered, neither a firm pass nor a fail: a marginal pass, a tension, a partial answer, an error"),
    ("fail", "#d9412f", "FAIL", "excluded by the strict test: the theory is wrong there"),
    ("todo", "repeating-linear-gradient(135deg,#d9412f 0 2px,#f6d2cc 2px 6px)", "TODO", "the theory claims the pack, abstains, and says it plans a fix (reason starting 'todo:'): an owned, acknowledged failure; counts as a fail on the strict side"),
    ("gap", "repeating-linear-gradient(135deg,#3a3e46 0 4px,#50555f 4px 6px)", "owned gap", "the theory claims the pack and gives no answer: counts as a fail on the strict side"),
    ("unrun", "repeating-linear-gradient(90deg,#c9c9c9 0 2px,#eee 2px 5px)", "not run here", "no result for a reason outside the theory: not run, or an engineering library not installed on this machine"),
]


def scope_counts(board, row):
    """{own, firm (not own), rest, fail, todo, gap, unrun, evals, uncounted, planned, out} within the row's claimed packs."""
    report = in_scope(board, row)
    totals = dict(report["totals"])
    totals["firm"], totals["own"] = totals["firm"] - totals.get("own_firm", 0), totals.get("own_firm", 0)
    totals["out"] = report.get("out", 0)
    return totals


def scope_rows(board, rows):
    """The rows drawn on the scope charts: every row with a counted eval in its scope, the engineering libraries excepted
    (not charged, so not comparable on the cost axis)."""
    return [row for row in rows if _kind(row) != "engineering" and scope_counts(board, row)["evals"] > 0]


def scope_frontier(board, rows):
    """The real theories with at least MIN_SCOPE counted evals in scope that no other such theory beats on both axes:
    cheaper (or the same) and a larger share of own firm passes within its own scope."""
    best, chosen = 0.0, []
    candidates = [row for row in scope_rows(board, rows) if _kind(row) != "fixture" and scope_counts(board, row)["evals"] >= MIN_SCOPE]
    for row in sorted(candidates, key=lambda row: (max(_told(row), 1.0), -(in_scope(board, row)["own_share"] or 0.0))):
        share = in_scope(board, row)["own_share"] or 0.0
        if share > best:
            best = share
            chosen.append(row)
    return chosen


def _radius(evals):
    return 3.0 + 1.5 * math.sqrt(max(evals, 0))


def _place(labels, taken, bounds):
    """Greedy label placement: each (key, x, y, r, text, size) at the first free spot around its marker, else skipped."""
    placed = []
    left, top, right, bottom = bounds
    for key, x, y, radius, text, size in labels:
        width, height = 0.56 * size * len(text) + 4, size + 2
        for offset in (2, 8, 16, 28):
            spots = [(x + radius + offset, y - height / 2), (x - radius - offset - width, y - height / 2),
                     (x - width / 2, y - radius - offset - height), (x - width / 2, y + radius + offset),
                     (x + radius + offset, y - radius - height), (x - radius - offset - width, y - radius - height),
                     (x + radius + offset, y + radius), (x - radius - offset - width, y + radius)]
            box = next(((x0, y0, x0 + width, y0 + height) for x0, y0 in spots
                        if x0 >= left + 2 and x0 + width <= right - 2 and y0 >= top + 2 and y0 + height <= bottom - 2
                        and not any(_overlap((x0, y0, x0 + width, y0 + height), other) for other in taken)), None)
            if box:
                taken.append(box)
                placed.append((key, x, y, box, text, size, offset > 8))
                break
    return placed


def scope_svg(board, rows, measure="pass", width=660, height=520):
    """One panel of the scope chart: cost (description length, log) across, and up:
       measure 'pass'  the share of the counted evals in the row's claimed packs that it passes firmly; a ring at all its
                       firm passes, a solid dot at its own (the frontier runs through the dots).  Owned gaps and TODO count
                       against it, as fails do.
       measure 'fail'  the share of the same evals on which the data exclude the row (FAIL), drawn downwards: up is fewer fails.
                       A row that is unfinished (gaps, TODO) but never wrong stays at the top here.
    The area of a ring is proportional to the number of counted evals in the row's scope: how much it claims."""
    drawn = scope_rows(board, rows)
    main = headline_rows(board, rows)
    left, right, top, bottom = 58, 16, 30, 50
    plot_w, plot_h = width - left - right, height - top - bottom
    told_max = max([max(_told(row), 1.0) for row in drawn] + [10.0])
    decades = max(1, math.ceil(math.log10(told_max) + 0.08))
    pad = 22

    def sx(told):
        return left + pad + (plot_w - pad - 14) * math.log10(max(told, 1.0)) / decades

    def sy(share):
        # The fail panel is drawn downwards (up is better) on a square-root scale: most rows fail a small share, and the
        # difference between none, one in twenty and one in five is what a reader needs to see.
        level = share if measure == "pass" else 1.0 - math.sqrt(max(0.0, share))
        return top + 14 + (plot_h - 34) * (1.0 - level)

    title = ("firm passes within its own scope (%)" if measure == "pass" else "fails within its own scope (%, square-root scale, downwards)")
    out = [f'<svg class="pareto" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" '
           f'aria-label="{_esc(title)} against description length" xmlns="http://www.w3.org/2000/svg" font-family="Helvetica,Arial,sans-serif">',
           f'<rect x="{left}" y="{top}" width="{plot_w}" height="{plot_h}" fill="#fcfcfb" stroke="#999"/>']
    for tick in ((0, 20, 40, 60, 80, 100) if measure == "pass" else (0, 2, 5, 10, 20, 40, 60, 100)):
        y = sy(tick / 100)
        out.append(f'<line x1="{left}" x2="{left + plot_w}" y1="{y:.1f}" y2="{y:.1f}" stroke="#e4e4e0"/>'
                   f'<text x="{left - 7}" y="{y + 4:.1f}" font-size="12" text-anchor="end" fill="#333">{tick}%</text>')
    for decade in range(decades + 1):
        x = sx(10 ** decade)
        out.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{top}" y2="{top + plot_h}" stroke="#e4e4e0"/>'
                   f'<text x="{x:.1f}" y="{top + plot_h + 17}" font-size="12" text-anchor="middle" fill="#333">{10 ** decade:,}</text>')
    out.append(f'<text x="{left + plot_w / 2}" y="{height - 8}" font-size="12.5" text-anchor="middle" fill="#111">description length in kbit, borrowed code included (log scale)</text>')
    out.append(f'<text transform="translate(15 {top + plot_h / 2}) rotate(-90)" font-size="12.5" text-anchor="middle" fill="#111">{_esc(title)}</text>')
    out.append(f'<text x="{left + 4}" y="{top - 9}" font-size="12" fill="#2b6a3a" font-style="italic">'
               + ("↖ passes most of what it claims, told little" if measure == "pass" else "↑ the data exclude little of what it claims") + '</text>')
    edge = scope_frontier(board, rows) if measure == "pass" else []
    on_edge = {row["theory"] for row in edge}
    if edge:
        corners = [(sx(_told(row)), sy(in_scope(board, row)["own_share"] or 0.0)) for row in edge]
        path = []
        for index, (x, y) in enumerate(corners):
            if index:
                path.append(f"L{x:.1f} {corners[index - 1][1]:.1f}")
            path.append(f"{'L' if index else 'M'}{x:.1f} {y:.1f}")
        path.append(f"L{left + plot_w:.1f} {corners[-1][1]:.1f}")
        out.append(f'<path d="{" ".join(path)}" fill="none" stroke="#2b6a3a" stroke-width="2" stroke-dasharray="7 4"><title>frontier: no theory with '
                   f'{MIN_SCOPE} or more counted evals in its scope is both cheaper and passes a larger share of its own scope with its own answers</title></path>')
    taken, labels, shapes = [], [], []
    for row in sorted(drawn, key=lambda row: -scope_counts(board, row)["evals"]):     # big rings first, small ones on top
        name, kind = row["theory"], _kind(row)
        counts, report = scope_counts(board, row), in_scope(board, row)
        evals = counts["evals"]
        x, r = sx(_told(row)), _radius(evals)
        colour = KIND_COLOUR[kind]
        strong = name in main or name in on_edge
        y_all = sy((counts["firm"] + counts["own"]) / evals if measure == "pass" else counts["fail"] / evals)
        y_own = sy(counts["own"] / evals) if measure == "pass" and kind != "fixture" else None
        tip = (f"{name} ({row.get('kind')}{', blessed' if _blessed(row) else ''}{', built here' if row.get('built_here') else ''}): claims "
               f"{', '.join(report['claimed'])}" + (f" (by answering: {', '.join(report['by_answer'])})" if report.get("by_answer") else "")
               + f"; {evals} counted evals in scope: {counts['own']} own firm passes, {counts['firm']} other firm passes, {counts['rest']} neither, "
               f"{counts['fail']} FAIL, {counts['todo']} TODO, {counts['gap']} owned gaps, {counts['unrun']} not run here; "
               f"{counts['out']} counted evals outside its scope (neutral); {counts['uncounted']} uncounted and {counts['planned']} planned evals in its packs; "
               f"description {_bits(_told(row))} kbit" + (" — on the frontier" if name in on_edge else ""))
        opacity = "1" if strong else "0.35"
        group = [f'<g opacity="{opacity}"><title>{_esc(tip)}</title>']
        if kind == "fixture":
            group.append(f'<path d="M{x:.1f} {y_all - r:.1f} L{x + r:.1f} {y_all:.1f} L{x:.1f} {y_all + r:.1f} L{x - r:.1f} {y_all:.1f} Z" fill="none" stroke="{colour}" stroke-width="1.4"/>')
        else:
            group.append(f'<circle cx="{x:.1f}" cy="{y_all:.1f}" r="{r:.1f}" fill="{colour}" fill-opacity="0.07" stroke="{colour}" stroke-width="{1.6 if strong else 1}"/>')
            if y_own is not None:
                if abs(y_own - y_all) > 2:
                    group.append(f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y_all:.1f}" y2="{y_own:.1f}" stroke="{colour}" stroke-width="0.9" stroke-dasharray="2 2"/>')
                group.append(_marker(x, y_own, colour, True, name in on_edge))
        group.append("</g>")
        shapes.append("".join(group))
        if y_own is not None:
            taken.append((x - 5, y_own - 5, x + 5, y_own + 5))
        if strong:                                                  # the name hangs on the ring; the dot is joined to it
            labels.append(((name not in on_edge, not _blessed(row), name), name, x, y_all, r, kind))
    out += shapes
    order = sorted(labels)
    placed = _place([(name, x, y, r, name, 11) for _, name, x, y, r, _ in order], taken, (left, top, left + plot_w, top + plot_h))
    kinds = {name: kind for _, name, _, _, _, kind in labels}
    for name, x, y, box, text, size, far in placed:
        if far:
            tx, ty = min(max(x, box[0]), box[2]), min(max(y, box[1]), box[3])
            out.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{tx:.1f}" y2="{ty:.1f}" stroke="#999" stroke-width="0.7"/>')
        weight = ' font-weight="bold"' if name in on_edge else ""
        style = ' font-style="italic"' if kinds[name] == "fixture" else ""
        out.append(f'<text x="{box[0] + 2:.1f}" y="{box[3] - 3:.1f}" font-size="{size}" fill="{KIND_COLOUR[kinds[name]]}"{weight}{style}>{_esc(text)}</text>')
    # The ring sizes, in the corner.
    sizes = [5, 25, 100]
    lx = left + plot_w - 150
    ly = top + plot_h - 16
    out.append(f'<text x="{lx - 4:.1f}" y="{ly - 40:.1f}" font-size="10.5" fill="#555">ring area: counted evals in scope</text>')
    for index, size in enumerate(sizes):
        cx = lx + 14 + 48 * index
        out.append(f'<circle cx="{cx:.1f}" cy="{ly - _radius(size):.1f}" r="{_radius(size):.1f}" fill="none" stroke="#777"/>'
                   f'<text x="{cx:.1f}" y="{ly + 11:.1f}" font-size="10" text-anchor="middle" fill="#555">{size}</text>')
    out.append("</svg>")
    return "\n".join(out), [row["theory"] for row in edge]


def scope_bars(board, rows):
    """One bar per row: the counted evals of its claimed packs, segment by state (SCOPE_STATES), its length proportional to
    their number; after it, in outline, the evals of its packs that are not counted yet and the placeholders.  The rows are
    in groups (blessed, research and the rest, built here, fixtures), each by share of firm passes within scope."""
    main = headline_rows(board, rows)
    drawn = [row for row in rows if scope_counts(board, row)["evals"] > 0 or row.get("scope")]
    if not drawn:
        return ""
    longest = max([scope_counts(board, row)["evals"] + scope_counts(board, row)["uncounted"] + scope_counts(board, row)["planned"] for row in drawn] + [1])

    def order(row):
        counts = scope_counts(board, row)
        group = 0 if _blessed(row) else 3 if _kind(row) == "fixture" else 2 if row.get("built_here") else 1
        return (group, -((counts["own"] + counts["firm"]) / counts["evals"] if counts["evals"] else -1), row["theory"])

    lines = []
    for row in sorted(drawn, key=order):
        counts, report = scope_counts(board, row), in_scope(board, row)
        name, kind = row["theory"], _kind(row)
        segments = []
        for key, colour, word, _ in SCOPE_STATES:
            if counts[key]:
                segments.append(f'<i style="width:{100 * counts[key] / longest:.3f}%;background:{colour}" title="{_esc(name)}: {counts[key]} {_esc(word)}"></i>')
        extra = counts["uncounted"] + counts["planned"]
        if extra:
            segments.append(f'<i class="later" style="width:{100 * extra / longest:.3f}%" title="{_esc(name)}: in its packs, {counts["uncounted"]} evals shown but not counted '
                            f'(their data are counted elsewhere, untrusted or missing) and {counts["planned"]} planned evals not written yet: unfinished evals, not the theory"></i>')
        evals = counts["evals"]
        share = (counts["own"] + counts["firm"]) / evals if evals else None
        bad = counts["fail"] + counts["todo"] + counts["gap"]
        words = (f'<b>{counts["own"] + counts["firm"]}</b>/{evals} firm ({100 * share:.0f}%) · ' if evals else "no counted eval in its packs · ")
        words += (f'<span class="ws">{counts["fail"]} fail</span>' if counts["fail"] else "0 fail")
        words += (f' · {counts["todo"]} TODO' if counts["todo"] else "") + (f' · {counts["gap"]} gap{"s" if counts["gap"] != 1 else ""}' if counts["gap"] else "")
        words += (f' · {counts["unrun"]} not run' if counts["unrun"] else "")
        claimed = ", ".join(pack if pack not in report.get("by_answer", []) else f"{pack}*" for pack in report["claimed"]) or "nothing"
        tip = (f"claims: {claimed}" + (" (* claimed by answering one of its evals)" if report.get("by_answer") else "")
               + f"; strict: {bad} owned failures (FAIL + TODO + gaps) of {evals}; outside its scope, neutral: {counts['out']} counted evals")
        lines.append(f'<div class="sb k-{kind}{"" if name in main else " nh"}"><span class="sn" title="{_esc(row.get("summary", ""))}">'
                     f'<span class="dot" style="background:{KIND_COLOUR[kind]}"></span>{_esc(name)}{"<small>built here</small>" if row.get("built_here") and kind != "engineering" else ""}</span>'
                     f'<span class="bar">{"".join(segments)}</span><span class="sw2" title="{_esc(tip)}">{words}</span></div>')
    legend = "".join(f'<span title="{_esc(why)}"><i style="background:{colour}"></i>{_esc(word)}</span>' for _, colour, word, why in SCOPE_STATES)
    legend += '<span title="evals of the row&#39;s packs not counted yet, and placeholders of evals still to be written"><i class="later"></i>not counted yet, or planned</span>'
    return f'<div class="sblegend">{legend}</div><div class="sbars">' + "\n".join(lines) + "</div>"


# ---------------------------------------------------------------------------------------------------------------
# the two tables

def in_scope(board, row):
    """The row's account within the packs it claims (harness/scope.py): what scoreboard.py wrote, or, for a board written
    before that, the same computed here from the cells."""
    if row.get("in_scope"):
        return row["in_scope"]
    cells = board.get("cells") or {}
    counted = [entry["id"] for entry in board.get("evals", []) if entry.get("counts", True)]
    uncounted = [entry["id"] for entry in board.get("evals", []) if not entry.get("counts", True)]
    mine = {}
    for entry in board.get("evals", []):
        cell = cells.get(f"{row['theory']}::{entry['id']}")
        if cell is not None:
            mine[entry["id"]] = (cell.get("verdict"), cell.get("marginal"), cell.get("reason"))
    own = {eval_id for eval_id in counted if (cells.get(f"{row['theory']}::{eval_id}") or {}).get("verdict") == "PASS"
           and not (cells.get(f"{row['theory']}::{eval_id}") or {}).get("not_its_own")
           and (cells.get(f"{row['theory']}::{eval_id}") or {}).get("versus_blessed") != "identical"
           and not any(str(flag).startswith("borrows:") for flag in (cells.get(f"{row['theory']}::{eval_id}") or {}).get("flags") or [])}
    report = scope_module.row_scope(row.get("scope") or [], mine, counted, uncounted, [s["id"] for s in board.get("slots") or []],
                                    {pack: status.get("planned", 0) for pack, status in (board.get("pack_status") or {}).items()},
                                    own=lambda eval_id: eval_id in own)
    report.pop("states")
    row["in_scope"] = report
    return report


def claims(board, row, eval_id):
    """Is the eval in a pack the row claims?"""
    return eval_id.split("/")[0] in set(in_scope(board, row)["claimed"])


# The buckets of a counted cell, by class: one definition of 'pass', 'fail', 'TODO', 'gap' for every table on the page.
BUCKET = {"p": "firm", "f": "fail", "d": "todo", "g": "gap", "n": "unrun", "o": "oos"}


def _tally(board, name):
    """The counted cells of a row, per pack and under 'all': firm passes, fails, TODO, owned gaps, not run here, the rest
    that was answered (marginal passes, tensions, partial answers, errors), and out of scope (outside the packs it claims,
    neutral)."""
    cells = board.get("cells") or {}
    row = next((row for row in board.get("theories", []) if row["theory"] == name), {"theory": name})
    claimed = set(in_scope(board, row)["claimed"])
    blank = {"firm": 0, "fail": 0, "todo": 0, "gap": 0, "unrun": 0, "rest": 0, "oos": 0, "evals": 0}
    tally = {"all": dict(blank)}
    for entry in board.get("evals", []):
        if not entry.get("counts", True):
            continue
        pack = entry["id"].split("/")[0]
        bucket = BUCKET.get(classify(cells.get(f"{name}::{entry['id']}"), pack in claimed), "rest")
        for key in ("all", pack):
            group = tally.setdefault(key, dict(blank))
            group[bucket] += 1
            group["evals"] += 1
    return tally


def _pack_cell(pack_name, pack, borrowed=False, tally=None, claimed=True, by_answer=False):
    """One cell of the compact table.  Outside the row's scope: neutral, light, 'not claimed'.  Inside: firm passes out of
    the counted evals of the pack, coloured by that share, with the fails, TODO, owned gaps, evals not run here and the
    answers that are neither in small print."""
    if not pack or not pack.get("evals"):
        return '<td class="pk o" data-v="-1" title="no counted eval in this pack">out of scope</td>'
    evals, answered, passes = int(pack.get("evals", 0)), int(pack.get("answered", 0)), int(pack.get("PASS", 0))
    tally = tally or {"firm": passes, "fail": 0, "todo": 0, "gap": 0, "unrun": 0, "rest": max(0, answered - passes), "oos": evals - answered, "evals": evals}
    if not claimed:
        return (f'<td class="pk o" data-v="-1" title="{_esc(pack_name)}: not in the packs this row claims, and it answers none of its {evals} counted evals: '
                f'out of scope, neutral (it counts neither for nor against the row)">out of scope</td>')
    closeness = _num(pack.get("closeness")) or 0.0
    how = "claimed by answering one of its evals (a row that answers in a pack covers the pack)" if by_answer else "claimed in its manifest"
    title = (f"{pack_name} ({how}): firm passes {passes} of {evals} counted evals; FAIL {tally['fail']}; TODO {tally.get('todo', 0)}; "
             f"owned gaps (no answer) {tally.get('gap', 0)}; not run here {tally.get('unrun', 0)}; neither (marginal pass, tension, partial answer, error) {tally['rest']}; "
             f"closeness {100 * closeness:.1f}% of the bits of this pack")
    notes = ([f'<em>{tally["fail"]} fail</em>'] if tally["fail"] else []) + ([f'<u>{tally["todo"]} todo</u>'] if tally.get("todo") else [])
    notes += ([f'<i>{tally["gap"]} gap</i>'] if tally.get("gap") else []) + ([f'{tally["unrun"]} unrun'] if tally.get("unrun") else [])
    notes += [f'{tally["rest"]} neither'] if tally["rest"] else []
    small = f'<small>{" ".join(notes)}</small>' if notes else "<small>&nbsp;</small>"
    star = '<sup title="claimed by answering">*</sup>' if by_answer else ""
    if answered == 0:
        return f'<td class="pk g" data-v="0" title="{_esc(title)}">0/{evals}{star}{small}</td>'
    background, colour = _heat(passes / evals)
    if borrowed:
        title += "; every answer of this row in this pack is identical to a blessed row's or borrowed from another row: consistency, not a result of this row"
        return (f'<td class="pk bw" data-v="{passes / evals:.5f}" style="background:{background};color:{colour}" title="{_esc(title)}">'
                f'{passes}/{evals}{star} <b class="eq">=</b>{small}</td>')
    return (f'<td class="pk" data-v="{passes / evals:.5f}" style="background:{background};color:{colour}" title="{_esc(title)}">'
            f'{passes}/{evals}{star}{small}</td>')


def counted_packs(board):
    """The packs that have at least one counted eval, in the board's order.  A pack of previews (every eval 'counts: false') is
    shown on the full board and nowhere in the totals."""
    packs = list(board.get("packs", []))
    evals = board.get("evals") or []
    if not evals:
        return packs
    with_counted = {entry["id"].split("/")[0] for entry in evals if entry.get("counts", True)}
    return [pack for pack in packs if pack in with_counted]


# One definition, printed under the short table, in the glossary, in the chart's legend and in the column's tooltip.
OWN = ("a firm pass on an answer that is the row's own (not borrowed, not identical to a blessed row's (for a blessed row: "
       "another blessed row's) and, for a row built here, not a published row's), that could have failed (not fitted to the "
       "same data, not on an eval added because the answer was known, no flag that the answer is restated, implied, approximate "
       "or insensitive to its inputs), on an eval that no blessed row other than itself also passes firmly")
OWN_SCOPE = ("a firm pass on an answer that is the row's own: not run from borrowed code, not identical to the answer of a blessed "
             "row (other than a row that extends it), not, for a row built here, a published row's answer or one the data cannot tell "
             "from it, and one that could have failed (not fitted to the same data, not on an eval added because the answer was known, "
             "not marginal, no flag that it is restated, implied, approximate or insensitive to its inputs)")
BLESSED = ("the blessed theories: the rows tagged blessed, today's consensus, each within its own domain. There is no combined "
           "row: each blessed theory is a row of its own, and the blessed column of the board only shows, per eval, the best "
           "strict verdict among them and which theory gave it")
STRICT = ("the strict test is a χ² test with the answer taken as exact: by default a pass up to 3σ, a fail beyond 5σ, a "
          "tension between; an eval may state its own bands")


def blessed_tally(board):
    """The blessed column over the counted evals: {firm, fail, rest, oos, evals, by: {theory: firm passes it gives}}."""
    best = board.get("blessed_cells") or {}
    tally = {"firm": 0, "fail": 0, "rest": 0, "oos": 0, "evals": 0, "by": {}}
    for entry in board.get("evals", []):
        if not entry.get("counts", True):
            continue
        cell = best.get(entry["id"])
        css = classify(cell)
        tally["evals"] += 1
        tally["firm" if css == "p" else "fail" if css == "f" else "oos" if css == "o" else "rest"] += 1
        if css == "p":
            tally["by"][cell["theory"]] = tally["by"].get(cell["theory"], 0) + 1
    return tally


def blessed_line(board):
    """One sentence on the blessed column: what the consensus passes between its theories.  A reference, not a row."""
    names = board.get("blessed") or []
    if not names:
        return '<p class="meta">No row is tagged <i>blessed</i> on this board, so nothing is read against the consensus.</p>'
    tally = blessed_tally(board)
    by = ", ".join(f"{_esc(name)} {count}" for name, count in sorted(tally["by"].items(), key=lambda item: (-item[1], item[0])))
    return (f'<p class="meta"><b>The blessed theories</b> ({len(names)} rows: {_esc(", ".join(names))}) between them pass '
            f'<b>{tally["firm"]}</b> of the {tally["evals"]} counted evals firmly, fail {tally["fail"]}, and leave {tally["oos"]} unanswered '
            f'(the best strict verdict among them, eval by eval; the firm passes come from {by or "none"}). This is the blessed column of the full board: '
            'a reference, not a row; it is not ranked and not on the chart.</p>')


VERDICT_ROWS = [("general-relativity", "blessed: today's theory of gravity, alone"),
                ("lambda-cdm", "blessed: today's cosmology, alone"),
                ("standard-model", "blessed: today's theory of particles, alone"),
                ("quantum-theory", "blessed: the framework of quantum theory, alone"),
                ("string-theory", "the best-known research programme beyond the blessed theories"),
                ("mond", "the best-known alternative to dark matter in galaxies"),
                ("fluid4d", "the continuum model built in this repository"),
                ("asymmetric-tensor-fork", "this repository's fork of a collaborator's model, without the general relativity it used to borrow"),
                ("asymmetric-tensor", "the collaborator's model as extracted from its manuscripts, untouched")]


def verdict_table(board, rows):
    """The short version, above everything: the main rows, each judged within the packs it claims, in the same words and
    numbers as the table below; under it, one line on the blessed column."""
    by_name = {row["theory"]: row for row in rows}
    wanted = list(VERDICT_ROWS)

    def share(name):
        counts = scope_counts(board, by_name[name])
        return (counts["own"] + counts["firm"]) / counts["evals"] if counts["evals"] else -1.0

    wanted = [(name, what) for name, what in wanted if name in by_name]
    wanted.sort(key=lambda item: (not _blessed(by_name[item[0]]), -share(item[0])))
    body = []
    for name, what in wanted:
        row = by_name[name]
        counts, report = scope_counts(board, row), in_scope(board, row)
        kind = _kind(row)
        evals = counts["evals"]
        firm = counts["own"] + counts["firm"]
        claimed = ", ".join(pack + ("*" if pack in report.get("by_answer", []) else "") for pack in report["claimed"]) or "nothing counted"
        own = "–" if kind == "fixture" else str(counts["own"])
        share_text = f'{100 * firm / evals:.0f}%' if evals else "–"
        body.append(f'<tr><th><span class="dot" style="background:{KIND_COLOUR[kind]}"></span>{_esc(name)}</th><td class="what">{_esc(what)}</td>'
                    f'<td class="cl">{_esc(claimed)}</td><td>{evals}</td><td><b>{firm}</b> <span class="of">{share_text}</span></td><td><b>{own}</b></td>'
                    f'<td class="{"bad" if counts["fail"] else ""}"><b>{counts["fail"]}</b></td><td>{counts["todo"]}</td><td>{counts["gap"]}</td>'
                    f'<td>{counts["rest"]}</td><td>{counts["unrun"]}</td><td class="of">{counts["out"]}</td>'
                    f'<td>{_bits(_told(row))}</td></tr>')
    if not body:
        return ""
    counted = sum(1 for entry in board.get("evals", []) if entry.get("counts", True))
    return (f'<table class="verdict"><thead><tr><th>of {counted} counted evals</th><th></th><th title="the packs the row claims: those in its manifest, and (*) those in which it answers an eval">claims</th>'
            '<th title="counted evals in the packs it claims">in its<br>scope</th>'
            f'<th title="{_esc(VERDICTS[0][2])}, within its scope">firm<br>passes</th>'
            f'<th title="{_esc(OWN_SCOPE)}">of them<br>its own</th><th title="excluded by the strict test: wrong">FAIL</th>'
            '<th title="no answer, marked todo: an owned, acknowledged failure">TODO</th><th title="no answer in a pack it claims: an owned gap">gaps</th>'
            '<th title="answered, and neither a firm pass nor a fail: a marginal pass, a tension, a partial answer, an error">neither</th>'
            '<th title="no result for a reason outside the theory (not run, library not installed here)">not<br>run</th>'
            '<th title="counted evals outside the packs it claims: neutral">outside<br>its scope</th>'
            '<th title="description length: the compressed size of everything the row runs, in thousands of bits">cost,<br>kbit</th></tr></thead>'
            '<tbody>' + "".join(body) + '</tbody></table>'
            '<p class="meta">Each theory is judged <b>within its own scope</b>: the packs it claims in its manifest, and every pack in which it answers an eval '
            '(marked *: answering one eval of a pack covers the pack, so that no theory can answer the easy evals of a pack and call the hard ones out of scope). '
            'In its scope every counted eval is a <b>firm pass</b> (the measurement does not exclude the answer), a <b>FAIL</b> (it does: the theory is wrong there), '
            '<b>neither</b> (a marginal pass, a tension, a partial answer), a <b>TODO</b> (no answer; the theory says it plans a fix), an owned <b>gap</b> (no answer), '
            f'or <b>not run</b> here. TODO and gaps count against the theory on the strict side, like fails, but they say <i>unfinished</i>, not <i>wrong</i>. ({_esc(STRICT)}.) '
            f'Evals outside its scope are neutral. <b>Its own</b>: {_esc(OWN_SCOPE)}. <b>Cost</b>: the description length, the compressed size of everything the row runs, in thousands of bits.</p>'
            + blessed_line(board))


def summary_table(board, rows):
    packs = counted_packs(board)
    main = headline_rows(board, rows)
    board_cells = board.get("cells") or {}
    differ = "only the row&#39;s own counted answers on evals where every other blessed row is silent or gets a worse verdict (not identical, not borrowed, not flagged)"
    head = ['<th class="name" data-sort="text">theory</th>',
            '<th data-sort="num" title="share of the counted evals in its scope (the packs it claims) that it passes firmly under the strict test. A marginal pass is not counted, and neither is a pass only within the theory&#39;s own stated ±; TODO and gaps count against it">firm passes<br>in its scope</th>',
            f'<th data-sort="num" title="{_esc(OWN_SCOPE)}">its<br>own</th>',
            '<th data-sort="num" title="counted evals in its scope on which the strict test excludes the answer: the theory is wrong there">FAIL</th>',
            '<th data-sort="num" title="counted evals in its scope it does not answer and marks todo: owned, acknowledged failures">TODO</th>',
            '<th data-sort="num" title="counted evals in its scope it does not answer: owned gaps, counted as fails on the strict side">gaps</th>',
            '<th data-sort="num" title="counted evals in its scope answered with neither a firm pass nor a fail: a marginal pass, a tension, a partial answer, an error">neither</th>',
            '<th data-sort="num" title="counted evals outside the packs it claims: out of scope, neutral">outside<br>its scope</th>',
            f'<th data-sort="num" class="dif" title="{_esc(OWN)}">adds: firm passes<br>no other blessed row has</th>']
    head += [f'<th data-sort="num" class="pkh"><a href="#pack-{_esc(pack)}" title="to the evals of this pack on the full board">{_esc(pack)}</a></th>' for pack in packs]
    era_names = [era["name"] for era in board.get("eras", [])] + (["cross-sector"] if board.get("eras") else [])
    era_what = {era["name"]: era.get("what", "") for era in board.get("eras", [])}
    era_what["cross-sector"] = "evals that need two or more sectors of physics in one calculation: the only kind that can tell a unified theory from a union of sector theories"
    head += [f'<th data-sort="num" class="erah" title="counted evals about an effect first established by measurement in {_esc(era)} (the measurement scored may be recent): {_esc(era_what.get(era, ""))}. Firm passes out of the evals of the era; out of scope counts against.">{_esc(ERA_HEAD.get(era, era)).replace("-", "–")}</th>'
             for era in era_names]
    head += ['<th data-sort="num" title="answers identical to a blessed row&#39;s (for a blessed row: another blessed row&#39;s), borrowed or re-derived: consistency, not a result of this theory">=<br>blessed</th>',
             '<th data-sort="num" title="where the answer differs from every blessed row&#39;s: strict verdict better / the same / worse than the best verdict among the (other) blessed rows that answer the eval">differs: better<br>·same·worse</th>',
             '<th data-sort="num" title="description length in kbit: the compressed size of everything the row runs (own source without comments, every file of another row it is granted, the physics helpers of the SDK it names, parameters)">cost,<br>kbit</th>',
             '<th data-sort="num" title="how much of the row is someone else&#39;s: by answers (identical to a blessed row&#39;s, not told apart from a published row&#39;s for a row built here, another row&#39;s calculation at lower order, or run from borrowed code), then by code (share of what it runs that is borrowed)">imported:<br>answers · code</th>',
             '<th data-sort="num" title="mean over the packs of the closeness (how much of the measured precision the answers reproduce), an unanswered eval counting as zero. Generous to wrong answers: read the firm passes first">closeness,<br>all packs</th>',
             f'<th data-sort="num" class="dif" title="the same, taken over {differ}">closeness<br>it adds</th>']
    body = []
    for row in rows:
        name, kind = row["theory"], _kind(row)
        versus = _versus(row)
        counted = _counted(row)
        breadth = _breadth(row)
        tally = _tally(board, name)
        built = "<small>built here</small>" if row.get("built_here") and kind != "engineering" else ""
        cells = [f'<th class="name" title="{_esc(row.get("summary", ""))}"><span class="dot" style="background:{KIND_COLOUR[kind]}"></span>{_esc(name)}{built}</th>']

        def differing(metric, form):
            total, distinct = scores(row, metric)
            if kind == "fixture" or distinct is None:
                return '<td data-v="-1" class="ref" title="not computed for a fixture">–</td>'
            return f'<td data-v="{distinct:.5f}" class="dif">{form(distinct)}</td>'

        scoped, report = scope_counts(board, row), in_scope(board, row)
        firm, evals = scoped["own"] + scoped["firm"], scoped["evals"]
        stated = int(versus.get("own_stated", 0) or 0)
        stated = f'; not included: {stated} answer{"s" if stated != 1 else ""} that pass{"" if stated != 1 else "es"} only within the theory&#39;s own stated ±' if stated else ""
        claimed = ", ".join(pack + ("*" if pack in report.get("by_answer", []) else "") for pack in report["claimed"]) or "no pack"
        if evals:
            cells.append(f'<td data-v="{firm / evals:.4f}" title="claims {_esc(claimed)}; {firm} firm passes of the {evals} counted evals there{stated}"><b>{firm}</b><span class="of">/{evals}</span></td>')
        else:
            cells.append(f'<td data-v="-1" class="ref" title="answers no counted eval and claims no pack with one">–</td>')
        cells.append(f'<td data-v="{scoped["own"]}">{scoped["own"] if kind != "fixture" else "–"}</td>')
        fails = scoped["fail"]
        cells.append(f'<td data-v="{fails}" class="{"ws" if fails else ""}">{fails}</td>')
        cells.append(f'<td data-v="{scoped["todo"]}">{scoped["todo"]}</td>')
        cells.append(f'<td data-v="{scoped["gap"]}">{scoped["gap"]}</td>')
        cells.append(f'<td data-v="{scoped["rest"]}">{scoped["rest"]}' + (f'<span class="of"> +{scoped["unrun"]} not run</span>' if scoped["unrun"] else "") + '</td>')
        cells.append(f'<td data-v="{scoped["out"]}" class="ref">{scoped["out"]}<span class="of">/{counted}</span></td>')
        cells.append(differing("firm", lambda value: f"<b>{value:.0f}</b>"))

        def all_borrowed(pack):
            """Every counted answer of this row in the pack is not its own (identical to a blessed row's, or another row's)."""
            mine = [board_cells.get(f"{name}::{entry['id']}") for entry in board.get("evals", [])
                    if entry.get("counts", True) and entry["id"].split("/")[0] == pack]
            mine = [cell for cell in mine if cell and cell.get("verdict") not in ("ABSTAIN", "ERROR", None)]
            return bool(mine) and all(cell.get("not_its_own") or cell.get("versus_blessed") == "identical" for cell in mine)

        cells += [_pack_cell(pack, (row.get("packs") or {}).get(pack), all_borrowed(pack), tally.get(pack), pack in report["claimed"],
                             pack in report.get("by_answer", [])) for pack in packs]
        for era in era_names:
            entry = (row.get("eras") or {}).get(era) or {}
            total, passed, answered_here = int(entry.get("evals", 0) or 0), int(entry.get("PASS", 0) or 0), int(entry.get("answered", 0) or 0)
            if total == 0:
                cells.append('<td class="era" data-v="-1" title="no counted eval in this group yet">·</td>')
            elif answered_here == 0:
                cells.append(f'<td class="era pk o" data-v="0" title="{_esc(era)}: out of scope on all {total} evals">0/{total}</td>')
            else:
                background, colour = _heat(passed / total)
                cells.append(f'<td class="era" data-v="{passed / total:.4f}" style="background:{background};color:{colour}" '
                             f'title="{_esc(era)}: {passed} firm passes of {total} counted evals; answers {answered_here}">{passed}/{total}</td>')
        cells.append(f'<td data-v="{int(versus.get("identical", 0) or 0)}">{int(versus.get("identical", 0) or 0)}</td>')
        better, same, worse = (int(versus.get(key, 0) or 0) for key in ("better", "same", "worse"))
        cells.append(f'<td data-v="{better - worse}"><span class="bt">{better}</span> · {same} · <span class="ws">{worse}</span></td>')
        parts = row.get("complexity") or {}
        detail = (f"own {(_num(parts.get('own_bits')) or 0) / 1000:.1f} kbit, borrowed {(_num(parts.get('borrowed_bits')) or 0) / 1000:.1f}, "
                  f"shared SDK physics {(_num(parts.get('sdk_bits')) or 0) / 1000:.1f}, parameters and charges {((_num(parts.get('parameter_bits')) or 0) + (_num(parts.get('charge_bits')) or 0)) / 1000:.2f}, "
                  f"opaque files {(_num(parts.get('opaque_bits')) or 0) / 1000:.1f}; numbers told {_bits((_num(row.get('knob_bits')) or 0.0))} bits") if parts else ""
        cells.append(f'<td data-v="{_told(row):.2f}" title="{_esc(detail)}">{_bits(_told(row))}</td>' if kind != "engineering"
                     else '<td data-v="-1" class="ref" title="an installed library: not charged, and compared with nobody on this axis">–</td>')
        share = _imported(row)
        taken, of = int(versus.get("imported_answers", 0) or 0), int(versus.get("answers", 0) or 0)
        if share is None or kind in ("fixture", "engineering"):
            cells.append('<td data-v="-1" class="ref" title="not meaningful for this row">–</td>')
        else:
            by_answers = taken / of if of else 0.0
            cells.append(f'<td data-v="{by_answers:.3f}" class="{"imp" if by_answers >= 0.5 else ""}" title="by answers: {taken} of its {of} counted answers are someone else&#39;s '
                         f'(identical to a blessed row&#39;s, a published row&#39;s for a row built here, another row&#39;s calculation at lower order, or run from borrowed code); by code: {100 * share:.0f}% of what it runs is borrowed">'
                         f'{taken}/{of}<span class="of"> · {100 * share:.0f}%</span></td>')
        cells.append(f'<td class="close" data-v="{breadth:.5f}">{100 * breadth:.1f}%</td>')
        cells.append(differing("closeness", lambda value: f"{value:.1f}%"))
        body.append(f'<tr class="k-{kind}{"" if name in main else " nh"}">' + "".join(cells) + "</tr>")
    return ('<table class="summary" id="summary"><thead><tr>' + "".join(head) + "</tr></thead>\n<tbody>\n" + "\n".join(body) + "\n</tbody></table>")


def badges_list(board):
    """The badges: playful superlatives, each a stated rule over the numbers (harness/ledger.py)."""
    badges = board.get("badges") or []
    if not badges:
        return ""
    items = "".join(f'<li><b>{_esc(badge["badge"].capitalize())}</b>: <code>{_esc(badge["theory"])}</code> <span class="of">({_esc(badge["why"])})</span></li>' for badge in badges)
    return ('<h2>Badges</h2><p class="meta">Not to be taken seriously, but not made up either: each is a fixed rule applied to the numbers on this page '
            '(the rules are in <code>harness/ledger.py</code>). Fixtures, superseded drafts and engineering libraries cannot win one; the blessed column, which is not a row, competes for none.</p>'
            f'<ul class="badges">{items}</ul>')


def _short(text, limit):
    """A cell of the claims table at one length for every row: the manifest has the rest."""
    text = " ".join(str(text).split())
    return text if len(text) <= limit else text[:limit - 1].rsplit(" ", 1)[0] + " …"


def claims_table(board, rows):
    """What each theory says about things no eval here tests: declarations from its manifest, not scores."""
    declared = [row for row in rows if (row.get("claims") or {}).get("declared") and _kind(row) != "engineering"]
    main = headline_rows(board, rows)
    if not declared:
        return ""

    def word(value):
        return "–" if value in (None, "") else _esc(str(value))

    body = []
    for row in declared:
        claims = row["claims"]
        unseen = claims.get("unseen") or []
        share = claims.get("unseen_share")
        listed = "; ".join(_esc(_short(str(item.get("name")), 170)) + (f" ({100 * item['share_of_energy_budget']:.0f}%)" if isinstance(item.get("share_of_energy_budget"), (int, float)) else "") for item in unseen) or "nothing"
        total = "" if share is None else f'<b>{100 * share:.0f}%</b> of the energy budget: '
        predictions = claims.get("untested_predictions") or []
        more = f' <span class="of">(+{len(predictions) - 2} more in its manifest)</span>' if len(predictions) > 2 else ""
        dims = "–" if claims.get("space") is None else f"{claims.get('space')}+{claims.get('time') if claims.get('time') is not None else 1}"
        body.append(f'<tr class="{"" if row["theory"] in main else "nh"}"><th><span class="dot" style="background:{KIND_COLOUR[_kind(row)]}"></span>{_esc(row["theory"])}</th>'
                    f'<td>{word(claims.get("ftl"))}</td><td>{dims}</td><td>{word(claims.get("entanglement"))}</td>'
                    f'<td>{total}{listed}</td><td>{"<br>".join(_esc(_short(text, 240)) for text in predictions[:2]) or "–"}{more}</td></tr>')
    return ('<h2>What each theory says about what has not been tested</h2>'
            '<p class="meta">Declarations taken from each theory\'s manifest (its authors\' statements, or our reading where marked there), not scores. '
            '“Unseen” is what the theory needs to exist that has not been observed directly, with its share of the energy budget of the universe where the theory gives one.</p>'
            '<table class="claims"><thead><tr><th>theory</th><th>faster than light</th><th>dimensions<br>space+time</th><th>entanglement</th>'
            '<th>what it posits unseen</th><th>predictions no eval here can test yet</th></tr></thead><tbody>' + "\n".join(body) + "</tbody></table>")


def _cell(name, eval_id, cell, owned=False):
    css = classify(cell, owned)
    if css in ("o", "d", "g", "n"):
        mark = {"o": "–", "d": "todo", "g": "gap", "n": "·"}[css]
        if css == "o":
            return f'<td class="o">{mark}</td>'                  # the legend says what grey is; the page script names the cell on hover
        own = " ".join(str((cell or {}).get("reason") or "").split())[:300]
        return f'<td class="{css}"{f' data-r="{_esc(own)}"' if own else ""}>{mark}</td>'
    closeness, sigma, count = _num(cell.get("closeness")), _num(cell.get("sigma")), cell.get("n") or 0
    chi2 = _num(cell.get("chi2_per_dof"))
    borrowed = [str(reason) for reason in (cell.get("not_its_own") or [])]
    identical = cell.get("versus_blessed") == "identical" or bool(borrowed)      # the '=' badge: not this theory's own result
    lines = [CLASS_WORD[css]]                                       # 'theory · eval' is prefixed on hover by the page script
    if closeness is not None:
        lines.append(f"closeness {100 * closeness:.1f}%")
    detail = ([f"chi2/dof {chi2:.4g}"] if chi2 is not None else []) + ([f"{sigma:.1f} sigma"] if sigma is not None else []) + [f"n = {count}"]
    lines.append(" · ".join(detail))
    if cell.get("flags"):
        lines.append("flags: " + ", ".join(cell["flags"]))
    carries = "carries-answer" in (cell.get("flags") or [])
    if carries:
        found = [str(item) for item in (cell.get("carried") or [])]
        lines.append("CARRIES THE ANSWER: a measured value of this eval is written in what the theory can read"
                     + (": " + "; ".join(found[:3]) + (f"; and {len(found) - 3} more" if len(found) > 3 else "") if found else ""))
    if borrowed:
        lines.append("= not its own: " + "; ".join(borrowed))
    elif identical:
        lines.append(f"= identical to the answer of the blessed row {cell.get('blessed_row') or ''}: it cannot favour either theory")
    elif cell.get("versus_blessed") in ("better", "same", "worse"):
        lines.append(f"strict verdict against the best blessed answer ({cell.get('blessed_row') or 'a blessed row'}): {cell['versus_blessed']}")
    elif cell.get("versus_blessed") == "blessed_silent":
        lines.append("no other blessed row answers this eval")
    text = "err" if css == "e" else _percent(closeness) + ("?" if css == "m" else "")
    small = ""
    if css != "e" and 0 < count <= 3 and sigma is not None:
        small = f"{sigma:.1f}σ" if sigma < 99.5 else "&gt;99σ"
    if identical:
        small = "<i>=</i>" + small                                  # the badge: this is a blessed row's (or another row's) answer
    if small:
        text += f"<small>{small}</small>"
    return f'<td class="{css}{" s" if identical else ""}{" c" if carries else ""}" title="{"&#10;".join(_esc(line) for line in lines)}">{text}</td>'


def _blessed_cell(eval_id, best):
    """A cell of the blessed column: the strongest strict verdict among the blessed rows, naming the row that gave it."""
    css = classify(best)
    if css == "o":
        return f'<td class="o bl" title="blessed · {_esc(eval_id)}&#10;no blessed theory answers this eval">–</td>'
    closeness, sigma, count = _num(best.get("closeness")), _num(best.get("sigma")), best.get("n") or 0
    firm = [name for name in (best.get("firm") or []) if name != best.get("theory")]
    lines = [f"blessed · {eval_id}", f"{CLASS_WORD[css]}, from {best.get('theory')}"
             + (f" (also passed firmly by {', '.join(firm)})" if firm else ""),
             "the best strict verdict among the blessed theories; a reference, not a row"]
    if closeness is not None:
        lines.append(f"closeness {100 * closeness:.1f}%")
    if best.get("flags"):
        lines.append("flags: " + ", ".join(best["flags"]))
    text = "err" if css == "e" else _percent(closeness) + ("?" if css == "m" else "")
    if css != "e" and 0 < count <= 3 and sigma is not None:
        text += f"<small>{sigma:.1f}σ</small>" if sigma < 99.5 else "<small>&gt;99σ</small>"
    return f'<td class="{css} bl" title="{"&#10;".join(_esc(line) for line in lines)}">{text}</td>'


def board_table(board, rows):
    cells = board.get("cells", {})
    blessed_cells = board.get("blessed_cells") or {}
    headline = headline_rows(board, rows)                         # what stays under the 'main theories only' switch
    hidden = {row["theory"]: ("" if row["theory"] in headline else " nh") for row in rows}
    head = ['<th class="corner">eval <span>↓</span> &nbsp; theory <span>→</span><small>cell: closeness in %, and σ when the eval has 3 numbers or fewer</small></th>',
            f'<th class="th bl" title="{_esc("The blessed column: " + BLESSED + ". Not a row: not ranked, not on the chart.")}"><div>blessed: best of {len(board.get("blessed") or [])}</div></th>']
    for row in rows:
        name, kind = row["theory"], _kind(row)
        title = f"{name} ({row.get('kind')}): closeness over all packs {100 * _breadth(row):.1f}%. {row.get('summary', '')}"
        head.append(f'<th class="th{hidden[name]}" style="border-bottom-color:{KIND_COLOUR[kind]}" title="{_esc(title)}"><div>{_esc(name)}</div></th>')
    body = []
    by_pack = {}
    for entry in board.get("evals", []):
        by_pack.setdefault(entry["id"].split("/")[0], []).append(entry)
    counted = set(counted_packs(board))
    for pack in sorted(by_pack):
        preview = pack not in counted
        line = [f'<th>{_esc(pack)}<small>{"preview: no eval of this pack is counted" if preview else "pack closeness %"}</small></th>', '<td class="bl"></td>']
        for row in rows:
            summary = (row.get("packs") or {}).get(pack)
            if preview:
                line.append(f'<td class="{hidden[row["theory"]].strip()}"></td>')
            elif not summary or not summary.get("answered"):
                if pack in in_scope(board, row)["claimed"]:
                    line.append(f'<td class="g{hidden[row["theory"]]}" title="{_esc(row["theory"])} claims {_esc(pack)} and answers none of its evals: OWNED GAPS">gap</td>')
                else:
                    line.append(f'<td class="o{hidden[row["theory"]]}" title="{_esc(row["theory"])} answers nothing in {_esc(pack)}: OUT OF SCOPE, neutral">–</td>')
            else:
                line.append(f'<td class="{hidden[row["theory"]].strip()}">{_percent(summary.get("closeness"))}</td>')
        body.append(f'<tr class="pack{" preview" if preview else ""}" id="pack-{_esc(pack)}">' + "".join(line) + "</tr>")
        for entry in by_pack[pack]:
            eval_id = entry["id"]
            counts = entry.get("counts", True)
            note = "" if counts else "<small>not counted</small>"
            title = entry.get("title", "") + ("" if counts else " — shown but not counted: another eval already counts these data")
            line = [f'<th title="{_esc(title)}">{_esc(eval_id.split("/", 1)[1] if "/" in eval_id else eval_id)}{note}</th>',
                    _blessed_cell(eval_id, blessed_cells.get(eval_id))]
            for row in rows:
                text = _cell(row["theory"], eval_id, cells.get(f'{row["theory"]}::{eval_id}'), counts and claims(board, row, eval_id))
                if hidden[row["theory"]]:
                    text = text.replace('<td class="', '<td class="nh ', 1)
                line.append(text)
            body.append(f'<tr data-e="{_esc(eval_id)}"{"" if counts else " class=unc"}>' + "".join(line) + "</tr>")
    return '<table class="board" id="board"><thead><tr>' + "".join(head) + "</tr></thead>\n<tbody>\n" + "\n".join(body) + "\n</tbody></table>"


CSS = """
:root{--hatch:repeating-linear-gradient(135deg,#3a3e46 0 4px,#50555f 4px 6px)}
*{box-sizing:border-box}
body{margin:0;padding:0 0 40px 0;font:14px/1.45 Helvetica,Arial,sans-serif;color:#111;background:#fff}
.pin{position:sticky;left:0;width:calc(100vw - 18px);max-width:2200px;padding:0 18px}
h1{font-size:24px;margin:18px 0 4px}
ul.findings,ul.gloss{max-width:1100px;margin:6px 0 0 0;padding-left:20px}ul.findings li{margin:4px 0}ul.gloss li{margin:2px 0;font-size:13px;color:#222}
h2{font-size:18px;margin:30px 0 6px;border-top:2px solid #111;padding-top:10px}
p{margin:6px 0;max-width:1180px}
.meta{color:#555;font-size:12.5px}
code{font:12.5px Menlo,Consolas,monospace;background:#f1f1ee;padding:0 3px}
svg.pareto{width:100%;height:auto;display:block}
.panels{display:flex;flex-wrap:wrap;gap:6px 10px}
figure{margin:0;flex:1 1 600px;max-width:1080px}
figcaption{font-size:12.5px;color:#333;padding:0 8px 0 58px}
.legend{display:flex;flex-wrap:wrap;gap:5px 14px;margin:8px 0;font-size:12.5px;align-items:center}
.legend span.sw{display:inline-block;min-width:34px;height:20px;line-height:20px;text-align:center;font-size:11px;margin-right:5px;vertical-align:middle;border:1px solid #0002;padding:0 4px}
.dot{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px;vertical-align:baseline}
table{border-collapse:separate;border-spacing:0}
/* the compact table */
table.summary{font-size:12.5px;margin-top:6px;width:100%;max-width:1700px}
table.summary th,table.summary td{padding:2px 4px;border-bottom:1px solid #fff;border-right:1px solid #fff;text-align:center;white-space:nowrap}
table.summary thead th{position:sticky;top:0;z-index:3;background:#222;color:#fff;font-weight:600;font-size:12px;line-height:1.2;padding:5px 4px;vertical-align:bottom;cursor:default}
table.summary thead th[data-sort]{cursor:pointer}
table.summary thead th a{color:#9fd0ff;text-decoration:none;padding:0 2px}
table.board tr.pack{scroll-margin-top:190px}
table.summary th.name{text-align:left;background:#f4f4f1;font-weight:600;min-width:170px;padding-left:6px}
table.summary thead th.name{background:#222}
table.summary th.name small{color:#666;font-weight:400;margin-left:7px;font-size:10.5px}
table.summary td{background:#f4f4f1}
table.summary td.pk{min-width:60px;font-weight:700;font-size:13px}
table.summary td.pk small em{font-style:normal;background:#b2182b;color:#fff;padding:0 3px;border-radius:2px}
table.verdict{font-size:13.5px;margin:8px 0 2px 0;border-collapse:collapse}
table.verdict th,table.verdict td{padding:4px 10px;border-bottom:1px solid #ddd;text-align:center;vertical-align:middle}
table.verdict thead th{background:#222;color:#fff;font-size:12px;font-weight:600;line-height:1.2}
table.verdict tbody th{text-align:left;white-space:nowrap;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12.5px}
table.verdict td.what{text-align:left;color:#444;font-size:12.5px;max-width:470px;min-width:250px}
table.verdict td.cl{text-align:left;color:#444;font-size:11.5px;max-width:300px;min-width:200px}
table.verdict td.bad b{color:#b2182b}
p.lead{font-size:15px;max-width:1120px;margin:8px 0 10px 0;line-height:1.45}
table.summary td.pk small{display:block;font-weight:400;font-size:10px;line-height:1.1;opacity:.85}
table.summary td.pk small i{font-style:normal;background:var(--hatch);color:#e8eaee;padding:0 3px;border-radius:2px}
table.summary td.o{background:#ecebe6;color:#a5a39b;font-weight:400;font-size:11px}
table.summary td.close{color:#555}
table.summary td.uni{position:relative;min-width:84px;text-align:right;background:#e9e9e4}
table.summary td.uni .bar{position:absolute;left:0;top:0;bottom:0;background:#9bd0a4}
table.summary td.uni b{position:relative}
table.summary .of{color:#777;font-size:10.5px}
table.summary .bt{color:#1b7837;font-weight:700}
table.summary .ws{color:#b2182b;font-weight:700}
table.summary td.ref{color:#666;font-style:italic}
table.summary td.all{font-weight:700;color:#1b7837}
table.summary td.gone{display:none}
table.summary td.imp{color:#8a4a00;font-weight:700}
table.summary td.era{min-width:46px;font-size:11.5px}
table.summary th.erah{background:#3b3054}
table.claims{font-size:12.5px;margin-top:6px;max-width:1500px}
table.claims th,table.claims td{padding:3px 7px;border-bottom:1px solid #ddd;text-align:left;vertical-align:top}
table.claims thead th{background:#222;color:#fff;position:sticky;top:0}
ul.badges{columns:2;max-width:1300px;padding-left:20px;font-size:13px}ul.badges li{margin:3px 0;break-inside:avoid}
table.summary td.pk.bw{box-shadow:inset 0 0 0 100px #ffffffa6;color:#333 !important}
table.summary td.pk b.eq{background:#33415c;color:#fff;padding:0 3px;font-size:9px;border-radius:2px;font-weight:700}
table.summary tr.k-blessed th.name{background:#ddd}
table.summary tr.k-fixture th.name{font-style:italic;color:#555}
/* the full board: the header sticks to the top of the window and the eval names to its left edge */
table.board{font-size:10px;margin:6px 18px 0 0}
table.board th,table.board td{border-right:1px solid #fff;border-bottom:1px solid #fff}
table.board td{width:25px;min-width:25px;max-width:25px;height:25px;padding:0;text-align:center;line-height:1.05;position:relative;overflow:hidden;white-space:nowrap;background:#ddd}
table.board td small{display:block;font-size:7.5px;line-height:1;letter-spacing:-.2px}
table.board td i{font-style:normal;font-weight:700;background:#33415c;color:#fff;padding:0 1.5px;border-radius:2px}
/* the blessed column (the best blessed answer per eval) also stays, next to the eval names, so that every answer can be read against it */
table.board td:nth-child(2),table.board thead th:nth-child(2){border-right:3px solid #111;position:sticky;left:262px;z-index:2}
table.board thead th:nth-child(2){z-index:4}
table.board thead th{position:sticky;top:0;z-index:3;background:#fff;height:176px;vertical-align:bottom;padding:0;font-weight:600;border-bottom:6px solid #111}
table.board thead th.th div{writing-mode:vertical-rl;transform:rotate(180deg);white-space:nowrap;font-size:11.5px;line-height:24px;width:24px;max-height:168px;overflow:hidden;text-align:left;padding:4px 0}
table.board thead th.corner{left:0;z-index:5;text-align:left;padding:6px 8px 8px 18px;font-size:12px;min-width:262px}
table.board thead th.corner small{display:block;font-weight:400;color:#555;font-size:10.5px;max-width:230px;white-space:normal}
table.board tbody th{position:sticky;left:0;z-index:2;background:#f4f4f1;text-align:left;font-weight:400;font-size:11.5px;padding:0 8px 0 18px;white-space:nowrap;min-width:262px;max-width:262px;overflow:hidden;text-overflow:ellipsis;border-right:2px solid #111}
table.board tbody th small{color:#8a4a00;margin-left:6px;font-size:9.5px}
table.board tr.pack th{background:#222;color:#fff;font-weight:700;font-size:12.5px;text-transform:uppercase;letter-spacing:.6px}
table.board tr.pack th small{color:#bbb;font-weight:400;text-transform:none;letter-spacing:0}
table.board tr.pack td{background:#222;color:#fff;font-size:9.5px;height:20px}
table.board tr.preview th,table.board tr.preview td{background:#555}
table.summary thead th.dif{background:#3b4a68}
table.summary td.dif{background:#e6ebf3}
table.board tr.unc td{opacity:.5}
table.board tr.unc td.o{opacity:.8}
table.board tr.unc th{opacity:1;color:#777;font-style:italic}
.p{background:#2e9e4f!important;color:#fff;font-weight:700}
.m{background:#d3e59a!important;color:#2c3d00}
.t{background:#f5b83d!important;color:#3b2500}
.f{background:#d9412f!important;color:#fff}
.r{background:#b7b0e8!important;color:#1d1650}
.e{background:#b08a8a!important;color:#fff;font-style:italic}
.u{background:#ddd!important;color:#333}
.o{background:#ecebe6!important;color:#a5a39b!important;font-weight:400}
.g{background:var(--hatch)!important;color:#e8eaee!important;font-weight:400}
.d{background:repeating-linear-gradient(135deg,#d9412f 0 2px,#f6d2cc 2px 6px)!important;color:#5c0d05!important;font-weight:700}
.n{background:repeating-linear-gradient(90deg,#c9c9c9 0 2px,#eee 2px 5px)!important;color:#555!important}
table.board td.d,table.board td.g{font-size:8px}
/* the bars: what fills each row's scope */
.sbars{max-width:1500px;margin:6px 0}
.sb{display:flex;align-items:center;gap:8px;font-size:12px;line-height:17px;border-bottom:1px solid #f0f0ec}
.sb .sn{flex:0 0 230px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:11.5px}
.sb .sn small{color:#9a4a06;margin-left:6px;font-family:Helvetica,Arial,sans-serif}
.sb .bar{flex:0 0 52%;display:flex;height:13px;background:#fafaf8}
.sb .bar i,.sblegend i{display:inline-block;height:13px}
.sb .bar i.later,.sblegend i.later{background:#fff;box-shadow:inset 0 0 0 1px #aaa;border-left:2px solid #fff;background-image:repeating-linear-gradient(90deg,#fff 0 5px,#ddd 5px 6px)}
.sb .sw2{flex:1 1 auto;white-space:nowrap;color:#333;font-size:11.5px}
.sb.k-fixture .sn{font-style:italic;color:#555}
.sblegend{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:12px;margin:6px 0}
.sblegend i{width:22px;vertical-align:-2px;margin-right:5px}
#bars-all:not(:checked) ~ .sbars .nh{display:none}
table.summary td.pk.g{background:var(--hatch);color:#e8eaee}
table.summary td.pk small u{text-decoration:none;background:#f6d2cc;color:#5c0d05;padding:0 3px;border-radius:2px}
table.summary td.pk sup{font-size:9px;font-weight:400}
table.board td.s{box-shadow:inset 0 0 0 100px #ffffff73}
table.board td.c::after,.legend .sw.c::after{content:"";position:absolute;right:0;top:0;border:5px solid;border-color:#e600e6 #e600e6 transparent transparent}
.legend .sw.c{position:relative}
table.board td.s.p{color:#0d3d1c}
table.board td.s.f{color:#5c0d05}
table.board td.hi,table.board th.hi div{outline:2px solid #111;outline-offset:-2px}
.switch{margin:6px 0}
#headline-only:checked ~ table .nh{display:none}
#all-rows:not(:checked) ~ table.summary tr.nh,#all-rows:not(:checked) ~ table.claims tr.nh{display:none}
#all-rows:checked ~ p .when-main,#all-rows:not(:checked) ~ p .when-all{display:none}
#counted-only:checked ~ table tr.unc{display:none}
label{font-size:13px;margin-right:18px;cursor:pointer}
.controls{position:sticky;left:0;width:calc(100vw - 18px);max-width:2200px;padding:0 18px}
input.ctl{margin-left:18px}
@media print{table.board thead th,table.summary thead th{position:static}}
"""

JS = """
(function(){
  // Full board: each cell's hover text is completed on first hover (theory · eval, and the words for an empty cell),
  // so the page does not carry the same sentences thirty thousand times.
  var board=document.getElementById('board');
  if(board){
    var names=Array.prototype.map.call(board.tHead.rows[0].cells,function(th){return th.textContent;});
    var words={o:'OUT OF SCOPE: not in the packs it claims; neutral',
               d:'TODO: in a pack it claims; an owned, acknowledged failure, counted as a fail on the strict side',
               g:'OWNED GAP: in a pack it claims; counted as a fail on the strict side',
               n:'NOT RUN HERE: in a pack it claims; no result for a reason outside the theory'};
    board.addEventListener('mouseover',function(event){
      var td=event.target.closest&&event.target.closest('td');
      if(!td||td.dataset.done||td.classList.contains('bl'))return;
      var tr=td.parentNode;if(!tr.dataset.e)return;
      td.dataset.done=1;
      var lines=[names[td.cellIndex]+' \u00b7 '+tr.dataset.e];
      for(var key in words){if(td.classList.contains(key)){lines.push(words[key]);break;}}
      if(td.dataset.r)lines.push('in its own words: '+td.dataset.r);
      if(td.title)lines.push(td.title);
      td.title=lines.join(String.fromCharCode(10));
    });
  }
  // Optional extras; the page is complete without them.
  var summary=document.getElementById('summary');
  if(summary){
    var heads=summary.tHead.rows[0].cells;
    Array.prototype.forEach.call(heads,function(th,index){
      if(!th.getAttribute('data-sort'))return;
      th.title=(th.title?th.title+' — ':'')+'click to sort';
      th.addEventListener('click',function(){
        var body=summary.tBodies[0],rows=Array.prototype.slice.call(body.rows),text=th.getAttribute('data-sort')==='text';
        var down=th.getAttribute('data-dir')!=='down';
        Array.prototype.forEach.call(heads,function(other){other.removeAttribute('data-dir');});
        th.setAttribute('data-dir',down?'down':'up');
        function key(row){var cell=row.cells[index];if(!cell)return text?'':-1e9;return text?cell.textContent.toLowerCase():parseFloat(cell.getAttribute('data-v'));}
        rows.sort(function(a,b){var x=key(a),y=key(b);if(text)return (x<y?-1:x>y?1:0)*(down?1:-1);return (y-x)*(down?1:-1);});
        rows.forEach(function(row){body.appendChild(row);});
      });
    });
  }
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


def findings(verdict=""):
    """The hand-written notes of the last run (scoreboard/FINDINGS.md), as HTML: what a reader must not have to find in a tooltip."""
    import re
    path = paths.SCOREBOARD / "FINDINGS.md"
    if not path.is_file():
        return ""

    def inline(text):
        text = _esc(text)
        text = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', text)
        text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
        return re.sub(chr(96) + r"(.+?)" + chr(96), r"<code>\1</code>", text)

    items, head, lead = [], [], []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("> "):
            lead.append(inline(line[2:]))
        elif line.startswith("- "):
            items.append(f"<li>{inline(line[2:])}</li>")
        elif line and not line.startswith("#"):
            head.append(inline(line))
    if not items:
        return ""
    return ('<h2>What this run shows</h2>' + (f'<p class="lead">{" ".join(lead)}</p>' if lead else "") + verdict
            + '<p class="meta">' + " ".join(head) + '</p><ul class="findings">' + "".join(items) + "</ul>")


def render(board):
    rows = ordered_theories(board)
    evals = board.get("evals", [])
    counted = sum(1 for entry in evals if entry.get("counts", True))
    svg_pass, edge_pass = scope_svg(board, rows, "pass")
    svg_fail, _ = scope_svg(board, rows, "fail")
    unscoped = [row["theory"] for row in rows if _kind(row) not in ("engineering", "fixture") and scope_counts(board, row)["evals"] == 0]
    status = board.get("pack_status") or {}
    unfinished = "; ".join(f"{_esc(pack)}: {entry.get('counted', 0)} counted, {entry.get('uncounted', 0)} not counted"
                           + (f", {entry['slots']} waiting for data" if entry.get("slots") else "")
                           + (f", {entry['planned']} planned" if entry.get("planned") else "")
                           for pack, entry in sorted(status.items()))
    planned_note = ("" if any(entry.get("planned") for entry in status.values())
                    else " No placeholder evals are on record yet (<code>evals/PLANNED.yaml</code> is missing or empty), so the outlines show only evals not counted.")
    counted_evals = max([_counted(row) for row in rows] + [1])
    step = 5 if counted_evals <= 60 else 10 if counted_evals <= 120 else 20
    svg_firm, edge_firm, key_firm = pareto_svg(board, rows, metric="firm", top_value=float(math.ceil(counted_evals / step) * step), step=step, unit="",
                                               axis=f"firm passes of the strict test, out of {counted_evals} counted evals")
    key_firm = f" Numbered points: {_esc(key_firm)}." if key_firm else ""
    packs = counted_packs(board)
    patchwork = ""
    if any(row["theory"] == "_patchwork" for row in rows):
        patchwork = (' <b>⊞ _patchwork.</b> A union of other theories costs what its parts cost, so it sits to the right of each part; '
                     '<i>_patchwork</i> is such a union with no idea behind it. A row near it has shown stapling, not unification. '
                     '<b>◇ _oracle</b> is a lookup table of the answers: the ceiling, at the cost of carrying them all.')
    real = [row for row in rows if _kind(row) != "fixture"]
    kinds = [kind for kind in KIND_ORDER if any(_kind(row) == kind for row in rows)]
    kind_legend = "".join(f'<span><span class="dot" style="background:{KIND_COLOUR[kind]}"></span>{kind}</span>' for kind in kinds)
    sample = {"p": "97", "m": "81?", "o": "–", "e": "err", "d": "todo", "g": "gap", "n": "·"}
    verdict_legend = "".join(f'<span title="{_esc(explanation)}"><span class="sw {css}">{sample.get(css, "64")}</span>{_esc(word)}</span>'
                             for css, word, explanation in VERDICTS)
    silent = {row["theory"]: sum(1 for pack in packs if not ((row.get("packs") or {}).get(pack) or {}).get("answered")) for row in real}
    everywhere = sum(1 for value in silent.values() if value == 0)
    parts = [f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>physics-evals: the board</title>
<style>{CSS}</style></head><body>
<div class="pin">
<h1>physics-evals: the board</h1>
<p class="meta">Run of {_esc(board.get("generated", "?"))} at commit <code>{_esc(board.get("commit", "?"))}</code> ·
{len(real)} theories and {len(rows) - len(real)} fixtures · {len(evals)} evals in {len({entry["id"].split("/")[0] for entry in evals})} packs, {counted} of them counted ({len(packs)} packs have a counted eval) ·
generated by <code>./pe report</code>; this file fetches nothing.</p>
<p>Every theory is asked the same questions through the same interface and cannot read the data. Where a number of a theory was fitted to an eval, the cell says so and the pass is not counted as its own.</p>

{findings(verdict_table(board, rows))}
<h2>The words used on this page</h2>
<ul class="gloss">
<li><b>Eval</b>: one question put to nature, with its measured answer. Evals are grouped in <b>packs</b> (atoms, cosmology, …). An eval is <b>counted</b> unless its data are already counted by another eval or its errors are not yet to be trusted; the others are shown dimmed.</li>
<li><b>Firm pass</b>: the measurement does not exclude the theory's answer under the strict test, and still would not if the error bars were 10% smaller. Read this number first. {_esc(STRICT[0].upper() + STRICT[1:])}.</li>
<li><b>Blessed</b>: {_esc(BLESSED)}.</li>
<li><b>Its own</b>: {_esc(OWN)}.</li>
<li><b>Closeness</b>: how much of the measured precision an answer reproduces, from 0 to 100%: three right digits of six measured is about 50%, and an answer further off than a random draw from a wide range of plausible values scores below zero. It is generous to wrong answers.</li>
<li><b>Scope</b>: the packs a theory claims: those its manifest lists, and every pack in which it answers a counted eval. A theory is judged within its scope and cannot opt out of the hard evals there.</li>
<li><b>Out of scope</b>: no answer, outside the theory's scope. Drawn light grey; neutral: it counts neither for nor against the theory on the scope charts (the closeness columns, a measure of breadth, still score it zero). Of the {len(real)} theories, {everywhere} answer{"s" if everywhere == 1 else ""} something in every pack.</li>
<li><b>Owned gap</b> and <b>TODO</b>: no answer, inside the theory's scope. Drawn dark and hatched (a gap) or striped red (a TODO: the theory says it plans a fix). Both count as fails on the strict side; they say <i>unfinished</i>, where a FAIL says <i>wrong</i>.</li>
<li><b>Description length</b>: the cost of a row, in thousands of bits: the compressed size of everything it runs. That is its own source (comments removed), every file of another row it is granted, the shared physics helpers it names, and its declared parameters. The row is then run from a copy that holds exactly that text and can read nothing else here, so what is not charged cannot be used. A row that incorporates another theory pays what that theory costs, so a union is never cheaper than its parts; <b>imported</b> is the borrowed share.</li>
<li><b>Fixture</b>: not a theory, a calibration. <i>_noise</i> answers at random, <i>_oracle</i> is a lookup table of the answers. (<i>_halofit</i> and <i>_spline</i> are curve fits used by two galaxy evals).</li>
<li><b>Kinds</b> (the colours): the blessed theories, each alone; <i>engineering</i>, installed professional libraries answering through an adapter (implementations, not theories: their knowledge is not charged and they win nothing); published alternatives; historical theories; and <i>continuum</i>, theories that treat space or matter as a medium, which this repository was built to test. Rows marked <i>built here</i> were constructed in this repository and are held to a stricter test: an answer of theirs that equals a published row's is that row's, not theirs.</li>
</ul>
<p class="meta">In full: <a href="docs/SCORING.md">docs/SCORING.md</a>. The same numbers as text: <a href="scoreboard/SCOREBOARD.md">scoreboard/SCOREBOARD.md</a>.</p>


<h2>The chart: each theory within its own scope</h2>
<p>A theory chooses the packs of physics it covers; answering any eval of a pack covers that pack. Within them it faces every counted eval, and
nothing outside them counts for or against it. So a narrow theory that does its corner well sits as high as a broad one that does everything
well, and a broad theory with many fails sits lower than one with few. Each ring is a theory; its area is the number of counted evals in its scope.</p>
<div class="legend">{kind_legend}<span>◇ fixtures: <i>_noise</i> is the floor and <i>_oracle</i> a lookup table of the answers; they are not on the frontier</span>
<span style="color:#2b6a3a">╌╌ frontier, through the solid dots, among theories with {MIN_SCOPE} or more counted evals in scope</span></div>
<div class="panels">
<figure>{svg_pass}<figcaption><b>Passes.</b> The ring is at the share of the evals in its scope that the theory passes firmly; the <b>solid dot</b> under it
counts only passes of its own ({_esc(OWN_SCOPE)}). TODO, owned gaps and evals not run here count against it, as fails do: this is the strict side.
Frontier: {_esc(", ".join(edge_pass)) or "nobody"}.</figcaption></figure>
<figure>{svg_fail}<figcaption><b>Fails.</b> The share of the same evals on which the data exclude the theory, drawn downwards: up is better. A theory that is
unfinished (many gaps or TODO) but never wrong stays at the top here and low on the left; a theory that is wrong sinks here.</figcaption></figure>
</div>
<p class="meta">Faint rings are rows outside the main list; hover over any ring for its numbers. Not drawn: the engineering libraries (not charged, so not
comparable on the cost axis){(" and the theories that answer no counted eval and claim no pack that has one: " + _esc(", ".join(unscoped))) if unscoped else ""}.</p>

<h2>What fills each theory's scope</h2>
<p>One bar per row: every counted eval in the packs it claims, by state, the length of the bar proportional to their number (so breadth shows). Green is passed,
red is wrong, striped red is wrong and acknowledged (TODO), dark hatching is an owned gap, light hatching was not run here; the outline after the bar is what the
<i>evals</i> have not finished: evals of its packs not counted yet, and placeholders of evals still to be written. Unfinished evals are never charged to a theory.{planned_note}</p>
<p class="meta">How finished each pack is: {unfinished}.</p>
<input type="checkbox" id="bars-all" class="ctl" style="margin-left:0"><label for="bars-all"> show all rows <span class="of">(unticked: the main rows)</span></label>
{scope_bars(board, rows)}

<details><summary class="meta">The earlier chart: firm passes over all counted evals, out of scope counting against (breadth, not fairness)</summary>
<div class="legend"><span><svg width="16" height="34" viewBox="0 0 16 34" style="vertical-align:-11px;margin-right:6px"><line x1="8" x2="8" y1="7" y2="27" stroke="#555" stroke-width="1.1"/>{_marker(8, 7, "#555", False)}{_marker(8, 27, "#555", True)}</svg>
<b>solid</b> = the firm passes that are the row's own and that no other blessed theory also has (the column <i>adds</i> below). <b>Rings</b> = its firm passes with every answer, including those borrowed from or identical to another theory's. Every counted eval is in the denominator whatever the theory claims, so this view rewards breadth: read it after the two panels above.</span></div>
<div class="panels">
<figure>{svg_firm}<figcaption><b>Firm passes over all counted evals.</b>
Frontier: {_esc(", ".join(edge_firm)) or "nobody"}.{key_firm}</figcaption></figure>
</div>
<p class="meta">Up and to the left is better.{patchwork}</p>
</details>

{badges_list(board)}
<h2>One row per theory</h2>
<input type="checkbox" id="all-rows" class="ctl" style="margin-left:0"><label for="all-rows"> show all {len(rows)} rows <span class="of">(unticked: the {len(headline_rows(board, rows) & {row["theory"] for row in rows})} main rows: the blessed theories, the best-known programmes, rows with a firm pass of their own, badge holders, a few engineering libraries, the rows built here and the fixtures)</span></label>
<p>The first columns are those of the short table at the top of the page, with the same meanings. Each pack cell gives the firm passes out of the
counted evals of the pack, and under it the fails, the answers that are neither and the evals out of scope (<i>oos</i>); colour runs from red (no firm pass)
to green (all). One pack of the {len({entry["id"].split("/")[0] for entry in evals})}, ordinary matter, has no counted eval yet and no column.
The five era columns file each counted eval under the year its effect was first established by measurement (not the year of today's best number) and give
firm passes out of the evals of the era; the years are from memory unless the eval cites a file (<a href="evals/ERAS.md">evals/ERAS.md</a>).
<i>Needs two sectors</i> counts the evals that need two sectors of physics in one calculation, wherever they are filed (two are in the pack <i>cross</i>, one in cosmology).</p>
<p class="meta"><b>= blessed</b>: answers identical to a blessed theory's (for a blessed row: another blessed theory's). <b>Differs: better · same · worse</b>: the other answers, on evals some (other) blessed theory also
answers, by whether their strict verdict is better than, the same as or worse than the best verdict among them; a better verdict that is marginal, fitted to the same data or on an
eval added knowing the answer is not a pass of the row's own, which is why a row can show “3 better” and “0 its own”. <b>Cost, kbit</b>: the description length
(engineering libraries are not charged: –). <b>Imported</b>: the share of the row's answers that are someone else's, then the share of its code that is borrowed;
in bold when half or more. <b>Closeness</b>, in the last two columns, is how much of the measured precision the answers reproduce; it is generous to wrong
answers and counts answers in tension, so “closeness it adds” can be above zero where “its own” is 0.</p>
<div class="legend"><span><span class="sw" style="background:{_heat(0.0)[0]};color:#fff">0/8</span><span class="sw" style="background:{_heat(0.25)[0]}">2/8</span><span class="sw" style="background:{_heat(0.5)[0]}">4/8</span><span class="sw" style="background:{_heat(0.75)[0]}">6/8</span><span class="sw" style="background:{_heat(1.0)[0]};color:#fff">8/8</span>firm passes of the pack</span>
<span><span class="sw o">out of scope</span>answers nothing in the pack</span><span><b style="background:#33415c;color:#fff;padding:0 3px;font-size:9px;border-radius:2px">=</b> every answer in the pack is a blessed theory's or borrowed</span>{kind_legend}</div>
{summary_table(board, rows)}

{claims_table(board, rows)}

<h2>The full board: every eval against every theory</h2>
<p>Colour is the <b>strict verdict</b>; the number is the closeness in percent. The header row and the eval names stay in place while you scroll.
Hover over a cell for χ²/dof, σ and the flags on how the answer was produced.</p>
<div class="legend">{verdict_legend}<span><span class="sw p s" style="box-shadow:inset 0 0 0 100px #ffffff73;color:#0d3d1c">97 <b style="background:#33415c;color:#fff;padding:0 3px;font-size:9px;border-radius:2px">=</b></span>paler, with “=”: not the theory's own (identical to a blessed theory's answer, or borrowed from another theory)</span>
<span><span class="sw p bl" style="position:relative">97</span>the first column, <i>blessed</i>: the best strict verdict among the blessed theories, naming in its tooltip the theory that gave it (a reference, not a row)</span>
<span><span class="sw p c">97</span>magenta corner: a measured value of the eval is written in the theory's files</span>
<span style="color:#777;font-style:italic">dimmed row: shown but not counted (its data are counted by another eval)</span></div>
</div>
<input type="checkbox" id="headline-only" class="ctl" checked><label for="headline-only"> main theories only (untick for all {len(rows)})</label>
<input type="checkbox" id="counted-only" class="ctl"><label for="counted-only"> counted evals only</label>
{board_table(board, rows)}
<div class="pin"><p class="meta" style="margin-top:18px">The same numbers as text, with how each answer was produced (numbers carried, numbers fitted, probes):
<a href="scoreboard/SCOREBOARD.md">scoreboard/SCOREBOARD.md</a>. What the words mean: <a href="docs/SCORING.md">docs/SCORING.md</a>.
This page is rewritten by <code>./pe run</code> and <code>./pe report</code>; <code>tools/screenshot.sh</code> redraws its picture in the README.
The red team's cheating fixtures are left out here; they are in the text scoreboard.</p></div>
<script>{JS}</script>
</body></html>
"""]
    return "".join(parts)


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
# the picture for the README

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
    """The y of each section heading's rule (a thin dark line across the left of the page): the frontiers, the theories, the board."""
    pixels = image.load()
    found, run = [], 0
    for y in range(image.height):
        dark = all(max(pixels[x, y]) < 70 for x in range(40, min(640, image.width), 8))
        if not dark and 1 <= run <= 3:
            found.append(y - run)
        run = run + 1 if dark else 0
    return found


def screenshot(index=None, folder=None, narrow=1600):
    """The pictures for the README, drawn from index.html by headless Chrome.  Returns the names written.

    index.png        the top of the page as it opens, at a window narrow enough to stay legible in a README: the glossary,
                     the findings, the chart and the badges
    index_board.png  the rest of the page as it opens: one row per main theory, what each says about the untested, and the
                     board of every eval against the main theories
    index_full.png   the whole page with both switches turned to 'everything': every row, every column"""
    from PIL import Image

    index = INDEX if index is None else index
    folder = paths.SCOREBOARD if folder is None else folder
    chrome = find_chrome()
    if chrome is None:
        raise RuntimeError("no Chrome found (set PE_CHROME to a Chrome or Chromium binary)")
    text = open(index, encoding="utf-8").read()
    head = text.split('<table class="board"', 1)[1].split("</thead>", 1)[0] if '<table class="board"' in text else text   # the board's own header
    columns, main = head.count('<th class="th'), head.count('<th class="th"') + head.count('<th class="th bl"')
    rows = text.count("<tr")
    height = 2400 + 36 * rows                                         # generous: the blank tail is trimmed
    everything = text.replace('id="all-rows" class="ctl" style="margin-left:0"', 'id="all-rows" class="ctl" style="margin-left:0" checked') \
                     .replace('id="headline-only" class="ctl" checked', 'id="headline-only" class="ctl"')
    expanded = Path(folder) / "_index_everything.html"
    expanded.write_text(everything, encoding="utf-8")
    try:
        full = _shoot(chrome, expanded, max(narrow, 262 + 26 * columns + 40), height, folder / "index_full.png")
    finally:
        expanded.unlink()
    pictures = {"index_full.png": full}
    wide = 520 + 66 * (text.count('class="pkh"') + text.count('class="erah"')) + 900      # the width of the one-row-per-theory table
    page = _shoot(chrome, index, max(narrow, wide, 262 + 26 * main + 40), height, folder / "index_board.png")
    rules = _rules(page)
    if len(rules) >= 5:                                               # rules: findings, words, chart, badges, one row per theory, ...
        pictures["index_board.png"] = page.crop((0, rules[4] - 8, page.width, page.height))
    top = _shoot(chrome, index, narrow, height, folder / "index.png") if page.width > narrow else page
    rules = _rules(top)
    pictures["index.png"] = top.crop((0, 0, top.width, rules[4] - 12 if len(rules) >= 5 else min(top.height, 1900)))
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
