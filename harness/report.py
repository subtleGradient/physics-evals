"""Pictures of the scoreboard:  ./pe report  ->  scoreboard/matrix.png, net_bits.png, progress.png"""
import json
import math

from . import paths

KIND_ORDER = ["status-quo", "component", "continuum", "alternative", "historical", "fixture"]
VERDICT_MARK = {"PARTIAL": "partial", "PASS": "PASS", "TENSION": "tension", "FAIL": "FAIL", "ABSTAIN": "", "ERROR": "error", "UNSCORED": "?", "OUT_OF_SCOPE": "out of scope"}
# Cells without an answer: an abstention inside the theory's scope is light grey, an eval the theory does not
# claim (OUT_OF_SCOPE, see docs/SCORING.md) is a muted purple-grey, so that a narrow theory is not read as a silent one.
NO_ANSWER_COLOUR, NO_ANSWER_TEXT = "#eeeeee", "no answer"
OUT_OF_SCOPE_COLOUR, OUT_OF_SCOPE_TEXT = "#d9d3e3", "out of scope"


def _load():
    return json.loads((paths.SCOREBOARD / "scoreboard.json").read_text(encoding="utf-8"))


# The columns of the small picture: the status quo, the continuum models and their drafts, and the
# two references every eval is calibrated against.  Names that do not exist are skipped.
HEADLINE = ["status-quo", "general-relativity", "standard-model", "fluid4d", "fluid3d-river", "fluid3d-sink", "asymmetric-tensor", "asymmetric-tensor-isotropic",
            "mond", "verlinde-emergent", "superfluid-dark-matter", "einstein-aether", "newton", "_noise", "_oracle"]


def matrix(board, path, only=None, counted_only=False):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap

    theories = sorted(board["theories"], key=lambda row: (KIND_ORDER.index(row["kind"]) if row["kind"] in KIND_ORDER else 2, -row["net_bits"]))
    names = [row["theory"] for row in theories if not row["theory"].startswith("_cheat_")]
    if only:
        names = [name for name in only if name in names]
    evals = [entry["id"] for entry in board["evals"] if not counted_only or entry.get("counts", True)]
    colours = LinearSegmentedColormap.from_list("closeness", ["#b2182b", "#f4a582", "#fddbc7", "#d9f0d3", "#5aae61", "#1b7837"])
    figure, axis = plt.subplots(figsize=(1.6 + 0.95 * len(names), 1.2 + 0.36 * len(evals)))
    for row, eval_id in enumerate(evals):
        for column, name in enumerate(names):
            cell = board["cells"].get(f"{name}::{eval_id}")
            identical = False
            muted = None
            if cell is None:
                colour, text = NO_ANSWER_COLOUR, ""
            elif cell["verdict"] == "ABSTAIN":
                colour, text, muted = NO_ANSWER_COLOUR, NO_ANSWER_TEXT, "#9a9a9a"
            elif cell["verdict"] == "OUT_OF_SCOPE":
                colour, text, muted = OUT_OF_SCOPE_COLOUR, OUT_OF_SCOPE_TEXT, "#6f6486"
            elif cell["verdict"] == "ERROR":
                colour, text = "#cccccc", "error"
            else:
                closeness = cell["closeness"] if cell["closeness"] is not None and not math.isnan(cell["closeness"]) else 0.0
                colour = colours(min(1.0, max(0.0, closeness)))
                mark = VERDICT_MARK[cell['verdict']] + ("?" if cell.get("marginal") else "")
                text = f"{mark}\n{100 * closeness:.0f}%"
                if cell.get("n") and cell["n"] <= 3 and cell.get("sigma") is not None and not math.isnan(cell["sigma"]) and cell["sigma"] < 1e4:
                    text += f" {cell['sigma']:.1f}σ"            # few numbers: say how many sigma
                if cell.get("versus_reference") == "identical":
                    # The status quo's own answer (borrowed or re-derived): it cannot favour either theory, so it gets no colour.
                    colour, text, identical = "#dbe3ee", f"=\n{mark.lower()}", True
            axis.add_patch(plt.Rectangle((column, row), 1, 1, facecolor=colour, edgecolor="white", linewidth=1.5))
            if cell is not None and not identical and cell["verdict"] in ("FAIL", "TENSION"):
                # Colour is closeness, and a close miss is green: the frame says that the strict verdict is not a pass.
                frame = "#8b0000" if cell["verdict"] == "FAIL" else "#d98200"
                axis.add_patch(plt.Rectangle((column + 0.06, row + 0.09), 0.88, 0.82, fill=False, edgecolor=frame, linewidth=1.6))
            if text:
                weight = "bold" if cell["verdict"] == "PASS" and not cell.get("marginal") and not identical else "normal"
                axis.text(column + 0.5, row + 0.5, text, ha="center", va="center", fontsize=6.5 if muted is None else 5.5,
                          fontweight=weight, color=muted or "#111111")
    axis.set_xlim(0, len(names))
    axis.set_ylim(len(evals), 0)
    axis.set_xticks([index + 0.5 for index in range(len(names))])
    axis.set_xticklabels(names, rotation=40, ha="left", fontsize=8)
    axis.xaxis.tick_top()
    axis.set_yticks([index + 0.5 for index in range(len(evals))])
    axis.set_yticklabels(evals, fontsize=8)
    axis.tick_params(length=0)
    for spine in axis.spines.values():
        spine.set_visible(False)
    previous = None
    for row, eval_id in enumerate(evals):
        pack = eval_id.split("/")[0]
        if previous is not None and pack != previous:
            axis.axhline(row, color="#444444", linewidth=1.0)
        previous = pack
    axis.set_title("closeness (colour, %) and strict verdict; '?' = marginal; grey 'no answer' = abstains, purple-grey = outside its scope; dark-red frame = FAIL, orange frame = tension\n"
                   "blue-grey '=' : the answer is identical to the status quo's, so the cell cannot favour either theory", fontsize=9, loc="left", pad=14)
    figure.tight_layout()
    figure.savefig(path, dpi=170)
    plt.close(figure)


def net_bits(board, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    rows = sorted((row for row in board["theories"] if not row["theory"].startswith("_cheat_")), key=lambda row: row["net_bits"])
    figure, axis = plt.subplots(figsize=(8.5, 0.8 + 0.42 * len(rows)))
    positions = range(len(rows))
    axis.barh(positions, [row["matched_bits"] for row in rows], color="#5aae61", label="bits of the measurements reproduced")
    axis.barh(positions, [-(row["knob_bits"] + row["runtime_fit_bits"]) for row in rows], color="#b2182b", label="bits carried or fitted")
    axis.plot([row["net_bits"] for row in rows], positions, "k|", markersize=14, markeredgewidth=2, label="net")
    axis.set_yticks(list(positions))
    axis.set_yticklabels([row["theory"] for row in rows], fontsize=8)
    axis.axvline(0, color="#444444", linewidth=0.8)
    axis.set_xscale("symlog", linthresh=100)
    axis.set_xlabel("bits (symmetric log scale)")
    axis.legend(fontsize=7, loc="lower right")
    axis.set_title("what each theory explains against what it had to be told", fontsize=9, loc="left")
    figure.tight_layout()
    figure.savefig(path, dpi=170)
    plt.close(figure)


def economy(board, path):
    """Two axes instead of one number: how much a theory reproduces with its own cells, against what it had to be told."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    colours = {"status-quo": "#1b7837", "component": "#7fbf7b", "continuum": "#2166ac", "alternative": "#762a83", "historical": "#8c8c8c", "fixture": "#b2182b"}
    figure, axis = plt.subplots(figsize=(9.5, 6.2))
    for row in board["theories"]:
        if row["theory"].startswith("_cheat_") or row["theory"] in ("_spline", "_halofit"):
            continue
        told = row["knob_bits"] + row["runtime_fit_bits"]
        x = max(told, 1.0)
        y = 100 * row.get("breadth", 0.0)
        axis.scatter([x], [y], s=36, color=colours.get(row["kind"], "#444444"), zorder=3)
        axis.annotate(row["theory"], (x, y), xytext=(4, 3), textcoords="offset points", fontsize=6.5)
    axis.set_xscale("log")
    axis.set_xlabel("bits the theory had to be told: literals, declared parameters, numbers fitted at run time (log scale; 1 = none)")
    axis.set_ylabel("closeness, mean over packs (%)")
    axis.set_title("reproduces much, told little: the upper left.  Noise sits bottom left, a lookup table top right.", fontsize=9, loc="left")
    axis.grid(alpha=0.25)
    for kind, colour in colours.items():
        axis.scatter([], [], color=colour, label=kind, s=30)
    axis.legend(fontsize=7, loc="center right")
    figure.tight_layout()
    figure.savefig(path, dpi=170)
    plt.close(figure)


def progress(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    history = paths.SCOREBOARD / "history.jsonl"
    if not history.exists():
        return False
    lines = [json.loads(line) for line in history.read_text().splitlines() if line.strip()]
    names = sorted({name for line in lines for name in line["theories"] if not name.startswith("_")})
    figure, axes = plt.subplots(1, 2, figsize=(11, 4.2))
    for name in names:
        xs = [index for index, line in enumerate(lines) if name in line["theories"]]
        axes[0].plot(xs, [lines[index]["theories"][name]["net_bits"] for index in xs], marker="o", markersize=3, label=name)
        axes[1].plot(xs, [lines[index]["theories"][name]["PASS"] for index in xs], marker="o", markersize=3, label=name)
    axes[0].set_yscale("symlog", linthresh=100)
    axes[0].set_title("net bits per recorded run", fontsize=9, loc="left")
    axes[1].set_title("evals passed per recorded run", fontsize=9, loc="left")
    axes[1].legend(fontsize=6, ncol=2)
    for axis in axes:
        axis.set_xlabel("recorded run")
    figure.tight_layout()
    figure.savefig(path, dpi=150)
    plt.close(figure)
    return True


def build():
    board = _load()
    matrix(board, paths.SCOREBOARD / "matrix.png")
    matrix(board, paths.SCOREBOARD / "matrix_headline.png", only=HEADLINE, counted_only=True)
    net_bits(board, paths.SCOREBOARD / "net_bits.png")
    economy(board, paths.SCOREBOARD / "economy.png")
    progress(paths.SCOREBOARD / "progress.png")
    from . import html                      # the double-clickable board at the repository root, from the same scoreboard.json
    html.build(board=board)
    return ["matrix.png", "matrix_headline.png", "economy.png", "net_bits.png", "progress.png", "../scoreboard.html"]
