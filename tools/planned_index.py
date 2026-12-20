#!/usr/bin/env python3
"""Check evals/PLANNED.yaml and theories/PLANNED.yaml and write their human indexes.

    python3 tools/planned_index.py          # validate, then write evals/PLANNED.md and theories/PLANNED.md
    python3 tools/planned_index.py --check  # validate, and fail if either index is not what would be written

Validation: every field of docs/TURN5-PART2.md ("Shared formats") is present and has an allowed value; ids and names
are unique; a planned eval does not exist yet as evals/<pack>/<name>/; a planned theory does not exist yet as
theories/<name>/; every row named in `invalidates` is an existing row or a planned one; every eval named in
`invalidated_by` is an existing eval or a planned one.

Blockers are sorted into kinds by words in their text (the rules are BLOCKER_KINDS below); the kind is a
reading aid, not a field of the YAML.  The URLs are not fetched here.
"""
from __future__ import annotations

import collections
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
EVALS_YAML = ROOT / "evals" / "PLANNED.yaml"
THEORIES_YAML = ROOT / "theories" / "PLANNED.yaml"
EVALS_MD = ROOT / "evals" / "PLANNED.md"
THEORIES_MD = ROOT / "theories" / "PLANNED.md"

ERAS = ["pre-1800", "1800-1899", "1900-1929", "1930-1974", "1975-today"]
REGIONS = ["west", "east", "global"]
STATUSES = ["found", "partial", "missing"]
STANDINGS = ["blessed", "superseded", "research", "fringe", "engineering", "fixture"]

# (kind, words that put a blocker in it); the first matching kind wins, so the order matters.
BLOCKER_KINDS = [
    ("judgement call for Tom", ["tom's call", "tom's ruling", "tom must", "tom should", "tom would", "judgement",
                                "needs tom", "tom's judgement"]),
    ("restricted or paywalled source", ["paywall", "jstor", "not open", "named users", "registration"]),
    ("numbers only in a figure", ["figure", "images", "by eye"]),
    ("source not located yet", ["not located", "needs locating", "need locating", "no source", "is needed",
                                "are needed", "none located"]),
    ("large data", ["large", "big data"]),
    ("theory needs a stated choice", ["must pick", "must state", "must choose", "needs a stated", "must say",
                                      "a stated", "row must"]),
    ("only an author is missing", ["needs an eval author", "needs a row author", "needs typing", "typing needed",
                                   "need typing", "must type", "free on"]),
    ("predictions identical to another row", ["identical predictions", "equivalent to gr", "interpretation row",
                                              "kinematically equivalent", "predictions are gr", "as alcubierre"]),
    ("qualitative claim only", ["qualitative", "history marker"]),
    ("data disputed: reviewer's ruling", ["reviewer", "disputed", "contradict", "unsettled", "tension",
                                          "not counted"]),
    ("eval question still to design", ["question", "eval must", "not a measurement", "not a prediction",
                                       "not measured", "missing eval", "is a missing", "not a number",
                                       "no theory", "nobody predicts", "first principles", "cross-sector",
                                       "would be scored", "eval waits"]),
    ("owned failure, row still to write", ["owned failure", "owned todo", "own those failures", "own that failure",
                                           "known failure", "inconsistencies"]),
    ("software not on this Mac", ["bundle 5", "install"]),
]
OTHER = "other (read the blocker)"


def blocker_kind(text: str) -> str:
    low = (text or "").lower()
    for kind, words in BLOCKER_KINDS:
        if any(w in low for w in words):
            return kind
    return OTHER


def existing_evals() -> set[str]:
    return {f"{p.parent.parent.name}/{p.parent.name}" for p in (ROOT / "evals").glob("*/*/eval.yaml")}


def existing_rows() -> set[str]:
    return {p.parent.name for p in (ROOT / "theories").glob("*/theory.yaml")}


def load(path: Path) -> list[dict]:
    data = yaml.safe_load(path.read_text())
    if not isinstance(data, list):
        raise SystemExit(f"{path}: expected a list of entries")
    return data


def validate(evals: list[dict], theories: list[dict]) -> list[str]:
    errors: list[str] = []
    have_evals, have_rows = existing_evals(), existing_rows()
    eval_ids = [e.get("id") for e in evals]
    names = [t.get("name") for t in theories]
    for label, keys in (("eval id", eval_ids), ("theory name", names)):
        for key, n in collections.Counter(keys).items():
            if n > 1:
                errors.append(f"duplicate {label}: {key}")
    planned_rows = set(names)
    planned_evals = set(eval_ids)
    for e in evals:
        where = f"evals/PLANNED.yaml {e.get('id')}"
        for field in ("id", "question", "observable", "era", "region", "data", "blocker", "invalidates"):
            if field not in e:
                errors.append(f"{where}: missing {field}")
        if "/" not in str(e.get("id", "")):
            errors.append(f"{where}: id is not <pack>/<name>")
        if e.get("id") in have_evals:
            errors.append(f"{where}: the eval exists already; remove the placeholder")
        if e.get("era") not in ERAS:
            errors.append(f"{where}: era {e.get('era')!r} not in {ERAS}")
        if e.get("region") not in REGIONS:
            errors.append(f"{where}: region {e.get('region')!r} not in {REGIONS}")
        data = e.get("data") or {}
        if data.get("status") not in STATUSES:
            errors.append(f"{where}: data.status {data.get('status')!r} not in {STATUSES}")
        if not isinstance(data.get("sources"), list):
            errors.append(f"{where}: data.sources is not a list")
        elif data.get("status") == "found" and not data["sources"]:
            errors.append(f"{where}: status found with no source")
        for row in e.get("invalidates") or []:
            if row not in have_rows and row not in planned_rows:
                errors.append(f"{where}: invalidates {row!r}, which is neither a row nor a planned row")
    for t in theories:
        where = f"theories/PLANNED.yaml {t.get('name')}"
        for field in ("name", "standing", "domains", "era", "sources", "blocker"):
            if field not in t:
                errors.append(f"{where}: missing {field}")
        if t.get("name") in have_rows:
            errors.append(f"{where}: the row exists already; remove the placeholder")
        if t.get("standing") not in STANDINGS:
            errors.append(f"{where}: standing {t.get('standing')!r} not in {STANDINGS}")
        if t.get("era") not in ERAS:
            errors.append(f"{where}: era {t.get('era')!r} not in {ERAS}")
        if t.get("region", "west") not in REGIONS:
            errors.append(f"{where}: region {t.get('region')!r} not in {REGIONS}")
        for ev in t.get("invalidated_by") or []:
            if ev not in have_evals and ev not in planned_evals:
                errors.append(f"{where}: invalidated_by {ev!r}, which is neither an eval nor a planned eval")
    return errors


def table(header: list[str], rows: list[list]) -> list[str]:
    out = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return out


def crosstab(items: list[dict], key_row, key_col, cols: list[str]) -> list[str]:
    counts: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
    for it in items:
        counts[key_row(it)][key_col(it)] += 1
    rows = [[r] + [counts[r][c] or "" for c in cols] + [sum(counts[r].values())] for r in sorted(counts)]
    rows.append(["**all**"] + [sum(counts[r][c] for r in counts) or "" for c in cols] + [len(items)])
    return table(["", *cols, "all"], rows)


def short(text: str, n: int = 140) -> str:
    text = " ".join(str(text).split()).replace("|", "/")
    return text if len(text) <= n else text[: n - 1].rstrip() + "…"


def evals_md(evals: list[dict]) -> str:
    pack = lambda e: e["id"].split("/")[0]
    have = {p.split("/")[0] for p in existing_evals()}
    lines = [
        "# Planned evals (generated)",
        "",
        "Generated by `tools/planned_index.py` from [PLANNED.yaml](PLANNED.yaml); edit the YAML, then run the script",
        "(`tools/pre_run_sync.sh` does). Each entry is a placeholder for an eval this package should eventually",
        "include: the question, the data and where it is, what blocks it, and which theories it could argue against.",
        "",
        f"**{len(evals)} placeholders** in {len({pack(e) for e in evals})} packs "
        f"({', '.join(sorted({pack(e) for e in evals} - have))} do not exist yet as packs).",
        "",
        "## By pack and data status",
        "",
        *crosstab(evals, pack, lambda e: e["data"]["status"], STATUSES),
        "",
        "`found`: the numbers are in a public table or paper located; `partial`: located, but behind a paywall, in a",
        "figure, or needing a choice; `missing`: no source located yet.",
        "",
        "## By pack and era",
        "",
        *crosstab(evals, pack, lambda e: e["era"], ERAS),
        "",
        "## By pack and region",
        "",
        *crosstab(evals, pack, lambda e: e["region"], REGIONS),
        "",
        "## Blockers, by kind",
        "",
        "Kinds are read from the blocker's words (rules in the script); one kind per entry.",
        "",
    ]
    kinds = collections.Counter(blocker_kind(e["blocker"]) for e in evals)
    lines += table(["kind", "entries"], [[k, n] for k, n in kinds.most_common()])
    tom = [e for e in evals if blocker_kind(e["blocker"]) == "judgement call for Tom"]
    lines += ["", "### Judgement calls for Tom", ""]
    lines += table(["eval", "blocker"], [[e["id"], short(e["blocker"], 220)] for e in tom])
    ready = [e for e in evals if e["data"]["status"] == "found"
             and blocker_kind(e["blocker"]) == "only an author is missing"]
    lines += ["", f"### Ready to build ({len(ready)}: data found, only an author missing)", ""]
    lines += table(["eval", "could argue against"],
                   [[e["id"], ", ".join(e["invalidates"]) or "-"] for e in ready])
    lines += ["", "## Most-targeted theories", "",
              "Rows named most often under `invalidates` (an argument the data could make, not a verdict).", ""]
    targets = collections.Counter(r for e in evals for r in e["invalidates"])
    lines += table(["row", "placeholders"], [[r, n] for r, n in targets.most_common(25)])
    lines += ["", "## Every placeholder", ""]
    for p in sorted({pack(e) for e in evals}):
        lines += [f"### {p}", ""]
        lines += table(["eval", "era", "region", "data", "blocker"],
                       [[e["id"].split("/", 1)[1], e["era"], e["region"], e["data"]["status"], short(e["blocker"])]
                        for e in evals if pack(e) == p])
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def theories_md(theories: list[dict]) -> str:
    standing = lambda t: t["standing"]
    lines = [
        "# Planned theory rows (generated)",
        "",
        "Generated by `tools/planned_index.py` from [PLANNED.yaml](PLANNED.yaml); edit the YAML, then run the script",
        "(`tools/pre_run_sync.sh` does). Each entry is a placeholder for a row this board should eventually include.",
        "",
        f"**{len(theories)} placeholders.**",
        "",
        "## By standing and era",
        "",
        *crosstab(theories, standing, lambda t: t["era"], ERAS),
        "",
        "## By standing and region",
        "",
        *crosstab(theories, standing, lambda t: t.get("region", "west"), REGIONS),
        "",
        "## By claimed pack",
        "",
    ]
    packs = collections.Counter(p for t in theories for p in t["domains"])
    lines += table(["pack", "placeholders claiming it"], [[p, n] for p, n in sorted(packs.items())])
    lines += ["", "## Blockers, by kind", ""]
    kinds = collections.Counter(blocker_kind(t["blocker"]) for t in theories)
    lines += table(["kind", "entries"], [[k, n] for k, n in kinds.most_common()])
    tom = [t for t in theories if blocker_kind(t["blocker"]) == "judgement call for Tom"]
    lines += ["", "### Judgement calls for Tom", ""]
    lines += table(["row", "blocker"], [[t["name"], short(t["blocker"], 220)] for t in tom])
    interp = [t["name"] for t in theories if "identical to quantum-theory" in str(t.get("notes", ""))]
    lines += ["", f"Interpretation rows whose predictions are identical to `quantum-theory`: {', '.join(interp)}.", ""]
    lines += ["## Every placeholder", ""]
    for s in STANDINGS:
        group = [t for t in theories if t["standing"] == s]
        if not group:
            continue
        lines += [f"### {s}", ""]
        lines += table(["row", "era", "region", "packs", "evals against it", "blocker"],
                       [[t["name"], t["era"], t.get("region", "west"), ", ".join(t["domains"]),
                         len(t.get("invalidated_by") or []), short(t["blocker"])] for t in group])
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str]) -> int:
    check = "--check" in argv
    evals, theories = load(EVALS_YAML), load(THEORIES_YAML)
    errors = validate(evals, theories)
    for e in errors:
        print(f"planned_index: {e}", file=sys.stderr)
    if errors:
        return 1
    outputs = {EVALS_MD: evals_md(evals), THEORIES_MD: theories_md(theories)}
    status = 0
    for path, text in outputs.items():
        rel = path.relative_to(ROOT)
        if check:
            if not path.exists() or path.read_text() != text:
                print(f"planned_index: {rel} is stale; run tools/planned_index.py", file=sys.stderr)
                status = 1
        elif not path.exists() or path.read_text() != text:
            path.write_text(text)
            print(f"wrote {rel}")
    if check and status == 0:
        print(f"planned_index: {len(evals)} planned evals and {len(theories)} planned rows; indexes current")
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
