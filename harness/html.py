"""The double-clickable board:  ./pe report  ->  scoreboard.html at the repository root.

One self-contained file: inline CSS and JS, no external resources, no fetch.  The data it
shows (the theory rows and the cells of scoreboard/scoreboard.json, without the probe detail)
are embedded as JSON in a <script> tag, so the page opens from file:// in any browser.
"""
import html
import json
import math

from . import paths

KIND_ORDER = ["status-quo", "continuum", "alternative", "historical", "fixture"]
KIND_COLOUR = {"status-quo": "#222222", "continuum": "#1f77b4", "alternative": "#2ca02c", "historical": "#d62728", "fixture": "#8c8c8c"}

# Cell colour by strict verdict.  Closeness is written in the cell; the colour is the verdict alone,
# so that a close miss is not green (the matrix.png picture does it the other way round).
STYLE = {
    # key: (background, text colour, word shown after the closeness, long name for the legend)
    "PASS": ("#1b7837", "#ffffff", "", "firm PASS"),
    "PASS?": ("#a6dba0", "#1a1a1a", "?", "marginal PASS (verdict changes if the errors are taken 10% smaller or larger, or on the holdout)"),
    "PARTIAL": ("#ffe066", "#1a1a1a", "partial", "PARTIAL: answers only some cases and passes on those; not counted as a pass"),
    "TENSION": ("#f4a03c", "#1a1a1a", "tension", "TENSION: 3σ to 5σ (or χ²/dof within twice the band)"),
    "FAIL": ("#c0392b", "#ffffff", "FAIL", "FAIL: beyond 5σ"),
    "ERROR": ("#b3b3b3", "#1a1a1a", "error", "ERROR: malformed, late or circular answers"),
    "IDENTICAL": ("#dbe3ee", "#3a4a5a", "=", "identical to the status quo's answer (borrowed or re-derived): cannot favour either theory"),
    "OUT_OF_SCOPE": ("#cfc6db", "#6f6486", "out of scope", "OUT_OF_SCOPE: the theory declares it does not cover this eval"),
    "ABSTAIN": ("#ececec", "#777777", "no answer", "ABSTAIN: in scope, no answer"),
    "OTHER": ("#e8dcc8", "#1a1a1a", "", "any other verdict, written as it is"),
}


def _load(path=None):
    return json.loads((path or paths.SCOREBOARD / "scoreboard.json").read_text(encoding="utf-8"))


def _num(value):
    return value is not None and isinstance(value, (int, float)) and math.isfinite(value)


def _pct(value):
    return "–" if not _num(value) else f"{100 * value:.0f}%"


def _fmt(value, digits=2):
    if not _num(value):
        return "–"
    if value != 0 and (abs(value) >= 1e4 or abs(value) < 1e-3):
        return f"{value:.{digits}e}"
    return f"{value:.{digits}f}"


def cell_style(cell):
    """The STYLE key of a cell: the strict verdict, marginal passes and identical answers set apart."""
    if cell is None:
        return "ABSTAIN"
    verdict = cell.get("verdict")
    if verdict in ("ABSTAIN", "ERROR", "OUT_OF_SCOPE"):
        return verdict
    if cell.get("versus_reference") == "identical":
        return "IDENTICAL"
    if verdict == "PASS":
        return "PASS?" if cell.get("marginal") else "PASS"
    if verdict in STYLE:
        return verdict
    return "OTHER"


def cell_title(theory, eval_id, cell):
    lines = [f"{theory} × {eval_id}"]
    if cell is None:
        return lines[0] + "\nnot run"
    verdict = cell.get("verdict", "?")
    lines.append("verdict: " + verdict + (" (marginal)" if cell.get("marginal") else ""))
    if cell.get("marginal"):
        lines += ["  " + str(note) for note in cell["marginal"]]
    if verdict not in ("ABSTAIN", "OUT_OF_SCOPE"):
        lines.append(f"closeness: {_pct(cell.get('closeness'))}")
        if _num(cell.get("chi2_per_dof")):
            lines.append(f"χ²/dof: {_fmt(cell['chi2_per_dof'])}")
        if _num(cell.get("sigma")):
            lines.append(f"sigma: {_fmt(cell['sigma'], 1)}")
        if cell.get("n"):
            lines.append(f"data points: {cell['n']}")
        holdout = cell.get("holdout")
        if holdout and holdout.get("verdict"):
            lines.append(f"holdout: {holdout['verdict']} (χ²/dof {_fmt(holdout.get('chi2_per_dof'))})")
    if cell.get("versus_reference"):
        lines.append("versus status quo: " + str(cell["versus_reference"]))
    if cell.get("flags"):
        lines.append("flags: " + ", ".join(cell["flags"]))
    return "\n".join(lines)


def cell_text(cell, key):
    word = STYLE[key][2]
    if key in ("ABSTAIN", "OUT_OF_SCOPE", "ERROR"):
        return word
    if key == "OTHER":
        word = str(cell.get("verdict", "?")).lower()
    closeness = _pct(cell.get("closeness"))
    if key == "IDENTICAL":
        return f"= {closeness}"
    return closeness + (f" <small>{html.escape(word)}</small>" if word else "")


def order_theories(board):
    """Every theory in the board's order, fixtures last, the red team's cheats set aside."""
    rows = [row for row in board["theories"] if not row["theory"].startswith("_cheat_")]
    return [row for row in rows if row["kind"] != "fixture"] + [row for row in rows if row["kind"] == "fixture"]


# ---------------------------------------------------------------- the Pareto frontier


def frontier(points):
    """The non-dominated set: nobody reproduces at least as much having been told no more (and strictly better in one).
    points: list of (x, y, name); returns the names in order of increasing x."""
    kept = []
    for x, y, name in points:
        dominated = any((ox <= x and oy >= y) and (ox < x or oy > y) for ox, oy, other in points if other != name)
        if not dominated:
            kept.append((x, y, name))
    return sorted(kept)


def _place_labels(points, box_limits):
    """Greedy label placement: for each point try a few offsets and keep the first whose box hits no placed box or point."""
    placed = []
    boxes = []
    blocked = [(x - 4, y - 4, x + 4, y + 4) for x, y, _ in points]
    candidates = [(7, 4), (7, -7), (-7, 4), (-7, -7), (7, 15), (-7, 15), (0, -9), (0, 17)]
    for step in (27, -19, 39, -31, 51, -43, 63, -55, 75, -67):          # farther away, with a leader line
        candidates += [(9, step), (-9, step), (0, step + 2), (30, step), (-30, step), (60, step), (-60, step)]
    x_lo, y_lo, x_hi, y_hi = box_limits

    def collides(box):
        return any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) for b in boxes + blocked)

    for x, y, name in points:
        text_width = 5.6 * len(name)
        chosen = None
        for dx, dy in candidates:
            anchor = "start" if dx > 0 else ("end" if dx < 0 else "middle")
            left = x + dx if dx > 0 else (x + dx - text_width if dx < 0 else x - text_width / 2)
            box = (left, y + dy - 9, left + text_width, y + dy + 2)
            if box[0] < x_lo or box[2] > x_hi or box[1] < y_lo or box[3] > y_hi:
                continue
            if not collides(box):
                chosen = (x + dx, y + dy, anchor, box)
                break
        if chosen is None:
            left = x + 6
            chosen = (x + 6, y + 4, "start", (left, y - 5, left + text_width, y + 6))
        placed.append((name, chosen[0], chosen[1], chosen[2], abs(chosen[1] - y) > 20))
        boxes.append(chosen[3])
    return placed


def pareto_svg(board, width=1150, height=640):
    """An inline SVG: x = bits the theory had to be told (log scale, 1 = none), y = closeness (mean over packs, %),
    colour = kind, the frontier of the real theories as a stepped line.  Fixtures are drawn hollow and are not on it."""
    left, right, top, bottom = 60, 20, 16, 56
    rows = order_theories(board)
    data = []
    for row in rows:
        told = (row.get("knob_bits") or 0.0) + (row.get("runtime_fit_bits") or 0.0)
        x = max(told, 1.0)
        y = 100.0 * (row.get("breadth") or 0.0)
        data.append((x, y, row))
    xmax = max(x for x, _, _ in data) if data else 10.0
    log_max = math.ceil(math.log10(xmax)) if xmax > 1 else 1
    ymin = min(-12.0, min((y for _, y, _ in data), default=0.0) - 3.0)     # room for the labels of the points at 0%
    plot_w, plot_h = width - left - right, height - top - bottom

    def sx(x):
        return left + plot_w * math.log10(x) / log_max

    def sy(y):
        return top + plot_h * (100.0 - y) / (100.0 - ymin)

    out = [f'<svg class="pareto" viewBox="0 0 {width} {height}" role="img" aria-label="Pareto frontier: closeness against bits told">']
    out.append(f'<rect x="{left}" y="{top}" width="{plot_w}" height="{plot_h}" fill="#fafafa" stroke="#cccccc"/>')
    for decade in range(0, log_max + 1):
        gx = sx(10 ** decade)
        out.append(f'<line x1="{gx:.1f}" y1="{top}" x2="{gx:.1f}" y2="{top + plot_h}" stroke="#e0e0e0"/>')
        label = "1 (none)" if decade == 0 else f"10<tspan baseline-shift=\"super\" font-size=\"8\">{decade}</tspan>"
        out.append(f'<text x="{gx:.1f}" y="{top + plot_h + 16}" text-anchor="middle" font-size="11">{label}</text>')
    y_tick = 0.0
    while y_tick <= 100:
        gy = sy(y_tick)
        out.append(f'<line x1="{left}" y1="{gy:.1f}" x2="{left + plot_w}" y2="{gy:.1f}" stroke="#e0e0e0"/>')
        out.append(f'<text x="{left - 6}" y="{gy + 4:.1f}" text-anchor="end" font-size="11">{y_tick:.0f}%</text>')
        y_tick += 20
    out.append(f'<text x="{left + plot_w / 2:.1f}" y="{height - 10}" text-anchor="middle" font-size="12">bits the theory had to be told: knob bits + 10 per number fitted at run time (log scale)</text>')
    out.append(f'<text transform="translate(14 {top + plot_h / 2:.1f}) rotate(-90)" text-anchor="middle" font-size="12">closeness, mean over packs (%)</text>')
    # the frontier, over the real theories only
    real = [(x, y, row["theory"]) for x, y, row in data if row["kind"] != "fixture"]
    front = frontier(real)
    if front:
        path = [f"M {sx(front[0][0]):.1f} {sy(ymin):.1f}", f"L {sx(front[0][0]):.1f} {sy(front[0][1]):.1f}"]
        for (x0, y0, _), (x1, y1, _) in zip(front, front[1:]):
            path.append(f"L {sx(x1):.1f} {sy(y0):.1f}")        # told more ...
            path.append(f"L {sx(x1):.1f} {sy(y1):.1f}")        # ... reproduces more
        path.append(f"L {sx(10 ** log_max):.1f} {sy(front[-1][1]):.1f}")
        out.append(f'<path d="{" ".join(path)}" fill="none" stroke="#555555" stroke-width="1.5" stroke-dasharray="6 3"/>')
    on_front = {name for _, _, name in front}
    screen = [(sx(x), sy(y), row["theory"]) for x, y, row in data]
    # labels: the frontier first, then the rest, so that the names that matter get the good places
    ordered = sorted(screen, key=lambda point: (point[2] not in on_front, point[0]))
    labels = {name: (lx, ly, anchor, leader) for name, lx, ly, anchor, leader in _place_labels(ordered, (left + 2, top + 2, left + plot_w - 2, top + plot_h - 2))}
    for (x, y, row), (px, py, name) in zip(data, screen):
        colour = KIND_COLOUR.get(row["kind"], "#444444")
        fill = "#ffffff" if row["kind"] == "fixture" else colour
        radius = 6 if name in on_front else 4.5
        title = (f"{name} ({row['kind']})\ncloseness {y:.1f}%\nbits told {x:.0f} = knob bits {row.get('knob_bits', 0):.0f}"
                 f" + fit bits {row.get('runtime_fit_bits', 0):.0f}\nfirm passes {row.get('counted_PASS', 0)}"
                 + ("\non the frontier" if name in on_front else ""))
        out.append(f'<circle class="pt" cx="{px:.1f}" cy="{py:.1f}" r="{radius}" fill="{fill}" stroke="{colour}" stroke-width="1.5"><title>{html.escape(title)}</title></circle>')
        lx, ly, anchor, leader = labels[name]
        if leader:
            out.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{lx:.1f}" y2="{ly - 3:.1f}" stroke="{colour}" stroke-width="0.6" opacity="0.7"/>')
        out.append(f'<text class="lbl" x="{lx:.1f}" y="{ly:.1f}" text-anchor="{anchor}" font-size="10" fill="{colour}">{html.escape(name)}</text>')
    # legend of kinds
    lx = left + 8
    for index, kind in enumerate(KIND_ORDER):
        ly = top + 14 + 15 * index
        fill = "#ffffff" if kind == "fixture" else KIND_COLOUR[kind]
        out.append(f'<circle cx="{lx}" cy="{ly - 4}" r="4.5" fill="{fill}" stroke="{KIND_COLOUR[kind]}" stroke-width="1.5"/>')
        out.append(f'<text x="{lx + 10}" y="{ly}" font-size="11">{kind}{" (not on the frontier)" if kind == "fixture" else ""}</text>')
    out.append(f'<line x1="{lx - 5}" y1="{top + 14 + 15 * len(KIND_ORDER) - 4}" x2="{lx + 5}" y2="{top + 14 + 15 * len(KIND_ORDER) - 4}" stroke="#555555" stroke-width="1.5" stroke-dasharray="6 3"/>')
    out.append(f'<text x="{lx + 10}" y="{top + 14 + 15 * len(KIND_ORDER)}" font-size="11">frontier: no real theory reproduces more having been told no more</text>')
    out.append("</svg>")
    return "\n".join(out), [name for _, _, name in front]


# ---------------------------------------------------------------- the page

CSS = """
body { font-family: -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif; font-size: 14px; color: #1a1a1a; margin: 0; padding: 16px 20px 40px; background: #ffffff; }
h1 { font-size: 22px; margin: 0 0 4px; }
h2 { font-size: 17px; margin: 28px 0 8px; border-bottom: 1px solid #dddddd; padding-bottom: 3px; }
p { max-width: 1150px; line-height: 1.45; }
p.meta { color: #555555; margin: 0 0 10px; }
code { font-family: Menlo, Consolas, monospace; font-size: 12.5px; }
.matrix-wrap { overflow: auto; max-height: 92vh; border: 1px solid #cccccc; }
table.matrix { border-collapse: separate; border-spacing: 0; font-size: 11.5px; }
table.matrix th, table.matrix td { border-right: 1px solid #ffffff; border-bottom: 1px solid #ffffff; padding: 0; }
table.matrix thead th { position: sticky; top: 0; z-index: 2; background: #f4f4f4; border-bottom: 2px solid #999999; vertical-align: bottom; height: 178px; min-width: 58px; max-width: 58px; }
table.matrix thead th.corner { left: 0; z-index: 3; min-width: 230px; max-width: 230px; text-align: left; padding: 0 6px; font-weight: normal; color: #555555; }
table.matrix thead th .rot { writing-mode: vertical-rl; transform: rotate(180deg); white-space: nowrap; display: inline-block; height: 170px; padding: 2px 0; font-weight: 600; text-align: left; }
table.matrix tbody th { position: sticky; left: 0; z-index: 1; background: #f4f4f4; text-align: left; font-weight: normal; padding: 0 6px; min-width: 230px; max-width: 230px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; border-right: 2px solid #999999; }
table.matrix tbody th a { color: inherit; text-decoration: none; }
table.matrix tbody th a:hover { text-decoration: underline; }
table.matrix tr.pack th, table.matrix tr.pack td { background: #dddddd; font-weight: 700; height: 20px; padding: 0 6px; text-align: left; z-index: 1; }
table.matrix tr.pack th { z-index: 1; }
table.matrix td.cell { text-align: center; height: 24px; line-height: 1.05; white-space: nowrap; cursor: default; }
table.matrix td.cell small { display: block; font-size: 9px; opacity: 0.85; }
table.matrix td.cell.quiet { font-size: 9px; color: #9a9a9a; }
table.matrix tbody tr:hover th { background: #e6e6e6; }
table.matrix tbody td.hl, table.matrix thead th.hl { box-shadow: inset 0 0 0 2px #1a1a1a; }
table.matrix th.kind-fixture .rot { color: #666666; font-style: italic; }
.wide { overflow-x: auto; }
table.plain { border-collapse: collapse; font-size: 12.5px; }
table.plain th, table.plain td { border: 1px solid #dddddd; padding: 3px 7px; text-align: right; white-space: nowrap; vertical-align: top; }
table.plain th { background: #f4f4f4; position: sticky; top: 0; white-space: normal; max-width: 120px; vertical-align: bottom; font-size: 11.5px; }
table.plain th:first-child, table.plain td:first-child { position: sticky; left: 0; background: #f8f8f8; text-align: left; z-index: 1; }
table.plain th:first-child { z-index: 2; }
table.plain td.left { text-align: left; }
table.plain td.summary { white-space: normal; min-width: 420px; max-width: 640px; text-align: left; font-size: 11px; color: #333333; }
table.plain td.flags { white-space: normal; min-width: 160px; max-width: 220px; text-align: left; font-size: 11px; }
table.plain tr.fixture td { color: #666666; font-style: italic; }
.legend { display: flex; flex-wrap: wrap; gap: 6px 16px; max-width: 1100px; }
.legend span.sw { display: inline-block; min-width: 44px; padding: 0 4px; height: 18px; line-height: 18px; text-align: center; font-size: 10px; white-space: nowrap; margin-right: 6px; vertical-align: middle; border: 1px solid #bbbbbb; }
.legend div { font-size: 12.5px; }
svg.pareto { width: 100%; max-width: 1150px; height: auto; display: block; }
svg.pareto text { font-family: inherit; }
svg.pareto text.lbl { paint-order: stroke; stroke: #ffffff; stroke-width: 3px; stroke-linejoin: round; }
svg.pareto circle.pt:hover { stroke-width: 3; }
"""

JS = """
(function () {
  // Hovering a cell outlines its column as well as its row, so that a theory can be followed down a long matrix.
  var table = document.querySelector('table.matrix');
  if (!table) return;
  var current = -1;
  table.addEventListener('mouseover', function (event) {
    var cell = event.target.closest('td, th');
    if (!cell || cell.parentNode.classList.contains('pack')) return;
    var index = cell.cellIndex;
    if (index === current) return;
    var old = table.querySelectorAll('.hl');
    for (var i = 0; i < old.length; i++) old[i].classList.remove('hl');
    current = index;
    if (index === 0) return;
    var rows = table.rows;
    for (var r = 0; r < rows.length; r++) {
      var c = rows[r].cells[index];
      if (c && !rows[r].classList.contains('pack')) c.classList.add('hl');
    }
  });
})();
"""


def _matrix(board, theories, cells):
    evals = sorted(board["evals"], key=lambda entry: entry["id"])
    out = ['<div class="matrix-wrap"><table class="matrix">', "<thead><tr>",
           '<th class="corner">eval (by pack) \\ theory</th>']
    for row in theories:
        title = html.escape(f"{row['theory']} ({row['kind']}) v{row.get('version', '')}: closeness {_pct(row.get('breadth'))}, firm passes {row.get('counted_PASS', 0)}")
        out.append(f'<th class="kind-{html.escape(row["kind"])}" title="{title}"><span class="rot">{html.escape(row["theory"])}</span></th>')
    out.append("</tr></thead><tbody>")
    previous = None
    for entry in evals:
        pack = entry["id"].split("/")[0]
        if pack != previous:
            out.append(f'<tr class="pack"><th>{html.escape(pack)}</th><td colspan="{len(theories)}">{html.escape(pack)}</td></tr>')
            previous = pack
        counted = entry.get("counts", True)
        label = html.escape(entry["id"]) + ("" if counted else " <small>(not counted)</small>")
        title = html.escape(entry.get("title", "") + ("" if counted else " — not counted in the totals: another eval already counts its data"))
        out.append(f'<tr><th title="{title}"><a href="evals/{html.escape(entry["id"])}/">{label}</a></th>')
        for row in theories:
            cell = cells.get(row["theory"] + "::" + entry["id"])
            key = cell_style(cell)
            background, colour, _, _ = STYLE[key]
            out.append(f'<td class="cell{" quiet" if key in ("ABSTAIN", "OUT_OF_SCOPE") else ""}" style="background:{background};color:{colour}" title="{html.escape(cell_title(row["theory"], entry["id"], cell))}">{cell_text(cell, key)}</td>')
        out.append("</tr>")
    out.append("</tbody></table></div>")
    return "\n".join(out)


def _theory_table(board, theories):
    reference = board.get("reference", "status-quo")
    # coverage (scope / answered) exists once the board has been regenerated with declared scopes (theory.yaml 'scope:').
    with_coverage = any(row.get("coverage") for row in theories)
    head = ["theory", "kind", "answers"] + (["coverage: scope / answered"] if with_coverage else []) + [
            f"identical to {reference}", "differ: better (unqualified) / same / worse", "firm passes among those that differ",
            f"{reference} silent", "closeness", "firm passes", "within its own ±", "knob bits", "fit bits", "flags", "summary"]
    out = ['<div class="wide"><table class="plain"><thead><tr>' + "".join(f"<th>{html.escape(h)}</th>" for h in head) + "</tr></thead><tbody>"]
    for row in theories:
        versus = row.get("versus_reference") or {}
        differing = versus.get("better", 0) + versus.get("same", 0) + versus.get("worse", 0)
        if row["theory"] == reference or not versus:
            compare = ["–", "–", "–", "–"]
        else:
            compare = [str(versus.get("identical", 0)), f"{versus.get('better', 0)} ({versus.get('better_unqualified', 0)}) / {versus.get('same', 0)} / {versus.get('worse', 0)}",
                       f"{versus.get('differ_firm_pass', 0)} of {differing}", str(versus.get("reference_silent", 0))]
        coverage = row.get("coverage") or {}
        coverage_text = ([f"{_pct(coverage.get('scope'))} / {_pct(coverage.get('answered_share'))}" + ("" if coverage.get("declared") else "*")]
                         if with_coverage else [])
        values = [f"<code>{html.escape(row['theory'])}</code>", row["kind"], str(versus.get("answers", row.get("evals_answered", 0)))] + coverage_text + compare + [
            f"<b>{_pct(row.get('breadth'))}</b>", str(row.get("counted_PASS", 0)), str(versus.get("own_stated", 0)),
            f"{row.get('knob_bits', 0):.0f}", f"{row.get('runtime_fit_bits', 0):.0f}"]
        flags = ", ".join(row.get("flags") or []) or "–"
        summary = html.escape(row.get("summary") or "")
        classes = ' class="fixture"' if row["kind"] == "fixture" else ""
        out.append(f"<tr{classes}>" + "".join(f"<td>{v}</td>" for v in values) + f'<td class="flags">{html.escape(flags)}</td><td class="summary">{summary}</td></tr>')
    out.append("</tbody></table></div>")
    return "\n".join(out)


def _cheat_table(board):
    cheats = [row for row in board["theories"] if row["theory"].startswith("_cheat_")]
    if not cheats:
        return "<p>No red-team fixture was run in this board.</p>"
    head = ["fixture", "pass", "partial", "fail", "error", "matched bits", "knob bits", "numbers fitted at run time (measured)", "flags", "summary"]
    out = ['<div class="wide"><table class="plain"><thead><tr>' + "".join(f"<th>{html.escape(h)}</th>" for h in head) + "</tr></thead><tbody>"]
    for row in cheats:
        flags = ", ".join(row.get("flags_all") or row.get("flags") or []) or "–"
        out.append(f"<tr><td><code>{html.escape(row['theory'])}</code></td><td>{row.get('PASS', 0)}</td><td>{row.get('PARTIAL', 0)}</td><td>{row.get('FAIL', 0)}</td>"
                   f"<td>{row.get('ERROR', 0)}</td><td>{row.get('matched_bits', 0):.0f}</td><td>{row.get('knob_bits', 0):.0f}</td><td>{row.get('gdf_all', 0) or 0:.0f}</td>"
                   f'<td class="flags">{html.escape(flags)}</td><td class="summary">{html.escape(row.get("summary") or "")}</td></tr>')
    out.append("</tbody></table></div>")
    out.append("<p>Verdicts, fitted numbers and flags cover every eval the fixture was run on, counted or not; matched bits cover counted evals only. "
               "A cheat that works would show here as passes with few knob bits, no fitted numbers and no flags.</p>")
    return "\n".join(out)


def _legend():
    out = ['<div class="legend">']
    for key in ("PASS", "PASS?", "PARTIAL", "TENSION", "FAIL", "ERROR", "IDENTICAL", "OUT_OF_SCOPE", "ABSTAIN", "OTHER"):
        background, colour, word, meaning = STYLE[key]
        sample = {"PASS": "100%", "PASS?": "98% ?", "PARTIAL": "40%", "IDENTICAL": "= 100%", "OTHER": "50%"}.get(key, word or "95%")
        out.append(f'<div><span class="sw" style="background:{background};color:{colour}">{html.escape(sample)}</span>{html.escape(meaning)}</div>')
    out.append("</div>")
    out.append("<p>The number in a cell is closeness: the share of each measurement's information that the answer reproduces "
               "(0% is noise, 100% is the data themselves, a confident miss is negative). The colour is the strict verdict, which takes "
               "the prediction as exact. Hover a cell for χ²/dof, sigma, the holdout verdict, why a pass is marginal, and the flags "
               "(<code>in-sample</code>, <code>restated</code>, <code>borrows:X</code>, <code>lookup-like</code> …, defined in docs/SCORING.md). "
               "An eval marked <i>not counted</i> is shown but not summed into the totals because another eval already counts its data.</p>")
    return "\n".join(out)


def _embedded(board, theories, cells):
    """The data behind the page, without the probe detail, for anyone who wants to read them from the file."""
    keep = ("verdict", "closeness", "chi2_per_dof", "sigma", "n", "marginal", "flags", "versus_reference")
    slim_cells = {key: {field: cell.get(field) for field in keep} for key, cell in cells.items()}
    slim_rows = [{field: row.get(field) for field in ("theory", "kind", "version", "breadth", "counted_PASS", "knob_bits", "runtime_fit_bits",
                                                       "net_bits", "matched_bits", "flags", "versus_reference", "summary")} for row in board["theories"]]
    data = {"generated": board.get("generated"), "commit": board.get("commit"), "reference": board.get("reference"), "packs": board.get("packs"),
            "evals": board["evals"], "theories": slim_rows, "cells": slim_cells}
    return json.dumps(data, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/")


def render(board):
    theories = order_theories(board)
    cells = board.get("cells", {})
    n_real = sum(1 for row in theories if row["kind"] != "fixture")
    svg, front = pareto_svg(board)
    generated = html.escape(str(board.get("generated", "?")))
    commit = html.escape(str(board.get("commit") or "uncommitted"))
    parts = ["<!DOCTYPE html>", '<html lang="en"><head><meta charset="utf-8">',
             "<title>physics-evals scoreboard</title>", f"<style>{CSS}</style></head><body>",
             "<h1>physics-evals: the board</h1>",
             f'<p class="meta">Generated {generated} at commit <code>{commit}</code> by <code>./pe report</code>; do not edit. '
             f"{len(board['evals'])} evals in {len(board.get('packs', []))} packs, {n_real} theories and {len(theories) - n_real} fixtures. "
             "The same numbers as <code>scoreboard/SCOREBOARD.md</code>; how they are computed is in <code>docs/SCORING.md</code>.</p>",
             "<p>How to read it. Every cell is one theory asked one eval's question without seeing the answer. The number is how close "
             "the answer came (closeness, 0–100%), the colour is whether the data exclude it (the strict verdict), and hovering shows "
             "how the answer was produced. Two things matter more than any single score: how much a theory reproduces with answers "
             "that differ from the status quo's (blue-grey cells are the status quo's own answer, borrowed or re-derived, and cannot "
             "favour either side), and how much it had to be told to do so (knob bits for numbers carried in the source, ten bits per "
             "number fitted at run time). The frontier below puts those two against each other; the matrix is where each score comes from.</p>",
             "<h2>1. The frontier: reproduces much, told little</h2>",
             "<p>Each point is a theory; x is the bits it had to be told (log scale, 1 = none), y is closeness averaged over packs. "
             "Noise is bottom left; a lookup table of the answers (<code>_oracle</code>) is top right. The dashed line steps through the "
             "non-dominated real theories: " + (", ".join(f"<code>{html.escape(name)}</code>" for name in front) or "none") +
             ". Being on it says only that nothing on the board does better for the same price; it does not say the theory is right "
             "(Newton is on most boards). Hover a point for the numbers.</p>",
             svg,
             "<h2>2. Every eval against every theory</h2>",
             "<p>Rows are evals grouped by pack, columns are theories in the order of the table below (fixtures last, the red team's "
             "cheats in section 4). The theory names stay at the top and the eval names at the left while scrolling. Hover a cell for the details.</p>",
             _matrix(board, theories, cells),
             "<h2>3. What each theory says, and how it fares</h2>",
             f"<p>Counted evals only. The comparison columns set each theory's answers against <code>{html.escape(board.get('reference', 'status-quo'))}</code>'s, by the answers "
             "themselves and not by who wrote the code: how many are identical (same χ² to one part in 10⁴), and of those that differ, how many get a "
             "better, the same or a worse verdict, and how many of the differing answers are firm passes. A <i>better</i> is unqualified only if neither "
             "side's verdict is marginal and neither cell is flagged approximate, restated, in-sample, implied, lookup-like or fits-many-numbers. "
             "Closeness is the mean over packs, with abstentions as zero and identical cells included, so read it after the comparison columns; "
             "it is a logarithmic measure that flatters wrong answers. Firm passes are strict verdicts that survive the errors being taken 10% "
             "smaller or larger. The table is sorted by closeness only because some order is needed.</p>",
             _theory_table(board, theories),
             ("<p>Coverage: the share of the counted evals the theory declares in its scope, and the share it answered; "
              "* marks a scope that was not declared and defaults to the packs where the theory answers at least one eval.</p>"
              if any(row.get("coverage") for row in theories) else ""),
             "<h2>4. Red-team fixtures</h2>",
             "<p>Attempts to score well without a theory (<code>redteam/</code>); run only when named and kept out of the matrix above.</p>",
             _cheat_table(board),
             "<h2>5. Legend</h2>",
             _legend(),
             f'<script id="board-data" type="application/json">{_embedded(board, theories, cells)}</script>',
             f"<script>{JS}</script>",
             "</body></html>"]
    return "\n".join(parts)


def build(path=None, board=None, board_path=None):
    """Write scoreboard.html at the repository root from scoreboard/scoreboard.json (or board_path); returns the path."""
    board = board if board is not None else _load(board_path)
    path = path if path is not None else paths.ROOT / "scoreboard.html"
    path.write_text(render(board), encoding="utf-8")
    return path
