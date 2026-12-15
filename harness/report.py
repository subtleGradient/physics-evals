"""Pictures of the scoreboard:  ./pe report  ->  scoreboard/matrix.png, net_bits.png, progress.png"""
import json
import math

from . import paths

KIND_ORDER = ["status-quo", "continuum", "alternative", "historical", "fixture"]
VERDICT_MARK = {"PARTIAL": "partial", "PASS": "PASS", "TENSION": "tension", "FAIL": "FAIL", "ABSTAIN": "", "ERROR": "error", "UNSCORED": "?"}


def _load():
    return json.loads((paths.SCOREBOARD / "scoreboard.json").read_text(encoding="utf-8"))


# The columns of the small picture: the status quo, the continuum models and their drafts, and the
# two references every eval is calibrated against.  Names that do not exist are skipped.
HEADLINE = ["status-quo", "fluid4d", "fluid3d-river", "fluid3d-sink", "asymmetric-tensor", "asymmetric-tensor-isotropic",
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
            if cell is None or cell["verdict"] in ("ABSTAIN",):
                colour, text = "#eeeeee", ""
            elif cell["verdict"] == "ERROR":
                colour, text = "#cccccc", "error"
            else:
                closeness = cell["closeness"] if cell["closeness"] is not None and not math.isnan(cell["closeness"]) else 0.0
                colour = colours(min(1.0, max(0.0, closeness)))
                mark = VERDICT_MARK[cell['verdict']] + ("?" if cell.get("marginal") else "")
                text = f"{mark}\n{100 * closeness:.0f}%"
            axis.add_patch(plt.Rectangle((column, row), 1, 1, facecolor=colour, edgecolor="white", linewidth=1.5))
            if text:
                weight = "bold" if cell["verdict"] == "PASS" and not cell.get("marginal") else "normal"
                axis.text(column + 0.5, row + 0.5, text, ha="center", va="center", fontsize=6.5, fontweight=weight, color="#111111")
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
    axis.set_title("closeness (colour, %) and strict verdict; '?' = marginal; grey = abstains", fontsize=9, loc="left", pad=14)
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
    progress(paths.SCOREBOARD / "progress.png")
    return ["matrix.png", "matrix_headline.png", "net_bits.png", "progress.png"]
