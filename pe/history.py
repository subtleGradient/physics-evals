"""Progress over time: one line per full run in results/history.jsonl, and a diff between runs."""
from __future__ import annotations

import json
from pathlib import Path

from . import report
from .run import RESULTS

HISTORY = RESULTS / "history.jsonl"


def append(results):
    rows = report.summarise(results)
    line = {"generated": results["generated"], "commit": results.get("commit"), "evals": len(results["evals"]),
            "theories": {r["label"]: {"pass": r["counts"]["pass"], "partial": r["counts"]["partial"], "fail": r["counts"]["fail"] + r["counts"]["error"],
                                      "none": r["counts"]["declined"], "skill": round(r["overall_skill"], 4),
                                      "params": r["k_free"] + r["k_local"],
                                      "digits": r["typed_digits"]} for r in rows}}
    with HISTORY.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(line) + "\n")


def diff(old, new, out=print):
    """What changed between two results files: verdict flips and skill moves, per theory."""
    a = {r["label"]: r for r in report.summarise(old)}
    b = {r["label"]: r for r in report.summarise(new)}
    regressions = 0
    for label in sorted(set(a) | set(b)):
        if label not in a:
            out(f"+ {label}: new (skill {b[label]['overall_skill']:.3f})")
            continue
        if label not in b:
            out(f"- {label}: removed")
            continue
        lines = []
        for eval_id in sorted(set(a[label]["cells"]) | set(b[label]["cells"])):
            x, y = a[label]["cells"].get(eval_id), b[label]["cells"].get(eval_id)
            if x is None or y is None:
                lines.append(f"    {eval_id}: {'new eval' if x is None else 'eval removed'}"
                             + (f" -> {y['status']}" if y else ""))
                continue
            moved = abs((x["skill"] or 0) - (y["skill"] or 0)) > 0.005
            if x["status"] != y["status"] or moved:
                worse = (x["status"] == "pass" and y["status"] != "pass") or (y["skill"] or 0) < (x["skill"] or 0) - 0.005
                regressions += worse
                lines.append(f"    {'REGRESSION ' if worse else ''}{eval_id}: {x['status']} {x['skill'] or 0:.2f} "
                             f"-> {y['status']} {y['skill'] or 0:.2f}")
        delta = b[label]["overall_skill"] - a[label]["overall_skill"]
        costs = []
        for name, get in (("free parameters", lambda r: r["k_free"]), ("per-object parameters", lambda r: r["k_local"]),
                          ("fixed inputs", lambda r: r["static"].get("fixed_parameters", 0)),
                          ("typed digits", lambda r: r["typed_digits"]),
                          ("gzip bytes", lambda r: r["static"].get("gzip_bytes", 0))):
            if get(a[label]) != get(b[label]):
                costs.append(f"{name} {get(a[label])} -> {get(b[label])}")
        if lines or abs(delta) > 0.0005 or costs:
            out(f"  {label}: skill {a[label]['overall_skill']:.3f} -> {b[label]['overall_skill']:.3f} ({delta:+.3f})"
                + (";  cost: " + ", ".join(costs) if costs else ""))
            for line in lines:
                out(line)
    out(f"{regressions} regression(s)")
    return regressions
