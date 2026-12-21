#!/usr/bin/env python3
"""Official numbers and a ThingBadness vector for physics-evals rows, read from results/ without touching the board.

Run from the repository root, under the harness's interpreter:

    .venv/bin/python .agents/skills/golf-physics-aylott/scripts/row_scorecard.py aylott asymmetric-tensor \
        --json OUT.json --markdown OUT.md

It calls harness.scoreboard.build() exactly as './pe scoreboard' does (so scope, own passes, twins, flags and
description length are the harness's, not a re-implementation), but with paths.SCOREBOARD pointed at a temporary
directory: scoreboard/, index.html and history.jsonl are never written.

What it cannot measure is reported as null with a reason ("unmeasured"), never as zero.
"""
import argparse
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT))

from harness import paths, scoreboard  # noqa: E402

FRAGILE = {"rough-response", "nondeterministic", "discontinuous", "order-dependent", "lookup-like"}
CANNOT_FAIL = {"in-sample", "restated", "implied", "approximate", "carries-answer", "lookup-like", "fits-many-numbers",
               "insensitive", "discontinuous", "order-dependent", "matches-measurement"}


def _num(value):
    return None if value is None or (isinstance(value, float) and math.isnan(value)) else value


def build_board():
    with tempfile.TemporaryDirectory() as scratch:
        original = paths.SCOREBOARD
        paths.SCOREBOARD = Path(scratch)
        try:
            return scoreboard.build(record=False)
        finally:
            paths.SCOREBOARD = original


def cells_of(board, name):
    out = []
    for key, cell in sorted(board["cells"].items()):
        theory, eval_id = key.split("::", 1)
        if theory != name or cell.get("scope_state") in (None, "out"):
            continue
        fit = (cell.get("probes") or {}).get("fit", {}) or {}
        out.append({"eval": eval_id, "state": cell["scope_state"], "verdict": cell["verdict"], "marginal": cell.get("marginal"),
                    "closeness": _num(cell.get("closeness")), "chi2_per_dof": _num(cell.get("chi2_per_dof")),
                    "sigma": _num(cell.get("sigma")), "n": cell.get("n"), "flags": cell.get("flags", []),
                    "fitted_estimate": fit.get("fitted_total_estimate"), "versus_blessed": cell.get("versus_blessed"),
                    "blessed_row": cell.get("blessed_row"), "not_its_own": cell.get("not_its_own"),
                    "reason": cell.get("reason") if cell["verdict"] in ("ABSTAIN", "ERROR") else None})
    return out


def vector(row, cells):
    """ThingBadness, lower is better on every axis. Each entry: value, unit, method. None = unmeasured."""
    totals = row["in_scope"]["totals"]
    comp = row.get("complexity") or {}
    meta = row["metadata"]
    answered = [c for c in cells if c["verdict"] in ("PASS", "PARTIAL", "TENSION", "FAIL")]
    closeness = [c["closeness"] for c in answered if c["closeness"] is not None]
    flags = [f for c in cells for f in c["flags"]]
    own = totals["own_firm"]
    desc = comp.get("description_bits")

    def entry(value, unit, method):
        return {"value": value, "unit": unit, "method": method}

    return {
        "prediction_error": {
            "fails": entry(totals["fail"], "evals", "strict FAIL in scope (harness verdict)"),
            "neither": entry(totals["rest"], "evals", "marginal PASS, TENSION, PARTIAL, ERROR in scope"),
            "one_minus_mean_closeness": entry(round(1 - sum(closeness) / len(closeness), 4) if closeness else None, "share",
                                              "1 - mean closeness over answered cells in scope"),
        },
        "coverage_gaps": {
            "todo": entry(totals["todo"], "evals", "abstentions starting 'todo:'"),
            "gap": entry(totals["gap"], "evals", "other abstentions in claimed packs"),
            "not_run": entry(totals["unrun"], "evals", "no result / library missing"),
        },
        "description_burden": entry(desc, "bits", "harness/complexity.py description length of the staged row"),
        "unexplained_information": {
            "knob_bits": entry(meta.get("knob_bits"), "bits", "charged literals + declared parameters + declared charges"),
            "carries_answer_cells": entry(sum(1 for c in cells if "carries-answer" in c["flags"]), "cells", "harness answer scan"),
            "matches_measurement_cells": entry(sum(1 for c in cells if "matches-measurement" in c["flags"]), "cells", "harness flag"),
        },
        "freedom_to_fit": {
            "runtime_fit_rank": entry(round(row.get("gdf_total", 0.0), 2), "numbers", "fit-rank probe, summed over counted scored cells"),
            "fits_many_numbers_cells": entry(sum(1 for c in cells if "fits-many-numbers" in c["flags"]), "cells", "probe ceiling reached"),
            "declared_parameters": entry(len(meta.get("parameters", []) or []) if isinstance(meta.get("parameters"), list) else None,
                                         "parameters", "theory.yaml parameters"),
            "declared_charge_bits": entry(comp.get("charge_bits"), "bits", "theory.yaml charges (declared data-driven choices)"),
        },
        "fragility": entry(sum(1 for f in flags if f in FRAGILE), "flags", "rough-response/nondeterministic/discontinuous/order-dependent/lookup-like"),
        "cannot_fail_cells": entry(sum(1 for c in cells if CANNOT_FAIL & set(c["flags"])), "cells",
                                   "cells with a flag that makes a pass not its own"),
        "computational_burden": entry(round(row.get("theory_seconds", 0.0), 2), "s", "seconds inside the theory, counted evals"),
        "imported": entry(_num(comp.get("imported_share")), "share", "borrowed share of code bits"),
        "bits_per_firm_pass": entry(round(desc / totals["firm"]) if desc and totals["firm"] else None, "bits/pass",
                                    "derived: description bits / firm passes in scope"),
        "bits_per_own_firm_pass": entry(round(desc / own) if desc and own else None, "bits/pass",
                                        "derived: description bits / own firm passes (null when no own pass)"),
        "unique_machinery": entry(None, None, "unmeasured: needs per-eval code attribution"),
        "unused_machinery": entry(None, None, "unmeasured: needs ablation runs"),
        "transfer_cost": entry(None, None, "unmeasured: needs a frozen core and an omitted eval"),
        "inconsistency": entry(None, None, "unmeasured by this script: see row-specific checks"),
        "physical_assumptions": entry(None, None, "manual: count postulates from README/theory.yaml"),
        "unsupported_claims": entry(None, None, "manual: claims block vs proofs/checks"),
    }


def file_breakdown(name, groups=()):
    """Leave-one-out description bits of the row's own staged files (compressed jointly, as the harness does).

    saving = bits(all own texts) - bits(all own texts without this file): what deleting the file would buy, at most.
    groups: [(label, [glob, ...])] removed together (e.g. proof-only files)."""
    from fnmatch import fnmatch
    from harness import complexity, staging, theory
    manifest = theory.load_manifest(name)
    own = staging.plan(manifest)["own"]
    texts = {}
    for relative, path in own:
        text = staging.canonical(path)
        texts[relative] = text if text is not None else None
    readable = {k: v for k, v in texts.items() if v is not None}

    def joint(keys):
        names = "\n".join(sorted(keys))
        return complexity._bits(([names] if names else []) + [readable[k] for k in sorted(keys) if k in readable])

    everything = joint(readable)
    files = []
    for relative, path in own:
        text = texts[relative]
        entry = {"file": relative, "readable": text is not None,
                 "alone_bits": round(complexity._bits([text])) if text is not None else None,
                 "opaque_bits": round(complexity._bits_opaque(Path(path).read_bytes())) if text is None else None,
                 "leave_out_saving_bits": round(everything - joint(set(readable) - {relative})) if text is not None else None}
        if text is not None and relative.endswith(".lean"):
            entry["theorems"] = sum(text.count(word) for word in ("theorem ", "lemma "))
        files.append(entry)
    out_groups = []
    for label, globs in groups:
        members = {k for k in readable if any(fnmatch(k, g) for g in globs)}
        out_groups.append({"group": label, "files": sorted(members),
                           "leave_out_saving_bits": round(everything - joint(set(readable) - members))})
    return {"own_joint_bits": round(everything), "files": files, "groups": out_groups}


def summarize(board, name):
    row = next((r for r in board["theories"] if r["theory"] == name), None)
    if row is None:
        raise SystemExit(f"no row {name!r} on the board (results/{name} missing?)")
    cells = cells_of(board, name)
    scope = row["in_scope"]
    comp = row.get("complexity") or {}
    return {
        "theory": name, "version": row["version"], "kind": row["kind"], "built_here": row["built_here"],
        "blessed": row["blessed"], "tags": row["tags"],
        "scope": {"declared": scope["declared"], "claimed": scope["claimed"], "by_answer": scope["by_answer"],
                  "totals": scope["totals"], "out": scope["out"], "pass_share": scope["pass_share"],
                  "own_share": scope["own_share"], "fail_share": scope["fail_share"],
                  "owned_fail_share": scope["owned_fail_share"], "unfinished_share": scope["unfinished_share"],
                  "packs": scope["packs"]},
        "official": {"PASS": row["PASS"], "FAIL": row["FAIL"], "TENSION": row["TENSION"], "PARTIAL": row["PARTIAL"],
                     "ABSTAIN": row["ABSTAIN"], "ERROR": row["ERROR"], "own_PASS": row["own_PASS"],
                     "counted_PASS": row["counted_PASS"], "breadth": _num(row["breadth"]), "own_breadth": _num(row["own_breadth"]),
                     "distinct_breadth": _num(row["distinct_breadth"]), "matched_bits": row["matched_bits"],
                     "knob_bits": row["knob_bits"], "net_bits": row["net_bits"], "versus_blessed": row.get("versus_blessed")},
        "complexity": {k: comp.get(k) for k in ("description_bits", "own_bits", "borrowed_bits", "sdk_bits", "opaque_bits",
                                                 "parameter_bits", "charge_bits", "imported_share", "files_own", "sdk_modules")},
        "flags": row["flags"],
        "thingbadness": vector(row, cells),
        "cells": cells,
    }


def fmt(value, digits=3):
    if value is None:
        return "—"
    if isinstance(value, float):
        return f"{value:.{digits}g}" if abs(value) < 1000 else f"{value:,.0f}"
    return str(value)


def markdown(report):
    rows = report["rows"]
    names = [r["theory"] for r in rows]
    lines = [f"Board built at commit `{report['commit']}`, {report['generated']}; results/ as on disk (other rows: their last run).", ""]
    lines += ["| official, within own scope | " + " | ".join(names) + " |", "|---|" + "---:|" * len(names)]

    def add(label, getter):
        lines.append(f"| {label} | " + " | ".join(fmt(getter(r)) for r in rows) + " |")

    add("claimed packs", lambda r: ", ".join(r["scope"]["claimed"]))
    add("counted evals in scope", lambda r: r["scope"]["totals"]["evals"])
    add("firm pass", lambda r: r["scope"]["totals"]["firm"])
    add("of them its own", lambda r: r["scope"]["totals"]["own_firm"])
    add("neither", lambda r: r["scope"]["totals"]["rest"])
    add("FAIL", lambda r: r["scope"]["totals"]["fail"])
    add("TODO", lambda r: r["scope"]["totals"]["todo"])
    add("gap", lambda r: r["scope"]["totals"]["gap"])
    add("not run", lambda r: r["scope"]["totals"]["unrun"])
    add("pass share", lambda r: r["scope"]["pass_share"])
    add("own share", lambda r: r["scope"]["own_share"])
    add("fail share", lambda r: r["scope"]["fail_share"])
    add("description, bits", lambda r: r["complexity"]["description_bits"])
    add("knob bits", lambda r: r["official"]["knob_bits"])
    add("adds (distinct firm pass)", lambda r: (r["official"]["versus_blessed"] or {}).get("distinct_firm_pass"))
    add("= blessed answers", lambda r: (r["official"]["versus_blessed"] or {}).get("same"))
    lines += ["", "| ThingBadness (lower is better) | " + " | ".join(names) + " | method |", "|---|" + "---:|" * len(names) + "---|"]

    def walk(prefix, node, paths_out):
        if "value" in node and "method" in node:
            paths_out.append((prefix, node))
            return
        for key, child in node.items():
            walk(f"{prefix}.{key}" if prefix else key, child, paths_out)

    entries = []
    walk("", rows[0]["thingbadness"], entries)
    for key, node in entries:
        values = []
        for r in rows:
            cur = r["thingbadness"]
            for part in key.split("."):
                cur = cur[part]
            values.append(fmt(cur["value"]) + (f" {cur['unit']}" if cur["value"] is not None and cur["unit"] else ""))
        lines.append(f"| {key} | " + " | ".join(values) + f" | {node['method']} |")
    for r in rows:
        fb = r.get("files")
        if fb:
            lines += ["", f"### {r['theory']}: own staged files (joint {fmt(fb['own_joint_bits'])} bits; harness adds command, SDK, parameters, charges)", "",
                      "| file | alone, bits | leave-out saving, bits | opaque bits | theorems |", "|---|---:|---:|---:|---:|"]
            for f in sorted(fb["files"], key=lambda f: -(f["leave_out_saving_bits"] or f["opaque_bits"] or 0)):
                lines.append(f"| {f['file']} | {fmt(f['alone_bits'])} | {fmt(f['leave_out_saving_bits'])} | {fmt(f['opaque_bits'])} | {fmt(f.get('theorems'))} |")
            for g in fb["groups"]:
                lines.append(f"| group **{g['group']}** ({', '.join(g['files'])}) | | {fmt(g['leave_out_saving_bits'])} | | |")
        lines += ["", f"### {r['theory']} v{r['version']}: cells in scope", "", "| eval | state | verdict | closeness | χ²/dof | σ | fit-rank | flags |",
                  "|---|---|---|---:|---:|---:|---:|---|"]
        for c in r["cells"]:
            lines.append(f"| {c['eval']} | {c['state']} | {c['verdict']}{' (marginal)' if c['marginal'] else ''} | {fmt(c['closeness'])} | "
                         f"{fmt(c['chi2_per_dof'])} | {fmt(c['sigma'])} | {fmt(c['fitted_estimate'])} | {', '.join(c['flags'])} |")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("theories", nargs="+")
    parser.add_argument("--json")
    parser.add_argument("--markdown")
    parser.add_argument("--group", action="append", default=[],
                        help="THEORY:LABEL=glob[,glob...] files removed together in the leave-out table (repeatable)")
    args = parser.parse_args()
    board = build_board()
    head = subprocess.run(["git", "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    report = {"commit": head, "board_commit": board.get("commit"), "generated": board["generated"],
              "rows": [summarize(board, name) for name in args.theories]}
    for row in report["rows"]:
        groups = []
        for spec in args.group:
            theory_name, rest = spec.split(":", 1)
            if theory_name == row["theory"]:
                label, globs = rest.split("=", 1)
                groups.append((label, globs.split(",")))
        row["files"] = file_breakdown(row["theory"], groups)
    if args.json:
        Path(args.json).write_text(json.dumps(report, indent=1, sort_keys=True, default=str) + "\n")
    text = markdown(report)
    if args.markdown:
        Path(args.markdown).write_text(text)
    print(text)


if __name__ == "__main__":
    main()
