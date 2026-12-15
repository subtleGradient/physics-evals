"""Turn results/latest.json into LEADERBOARD.md and a skill-matrix image."""
from __future__ import annotations

import json
import math
from pathlib import Path

from .run import RESULTS, ROOT, skill

KIND_ORDER = {"reference": 0, "candidate": 1, "baseline": 2, "control": 3}
MARK = {"pass": "PASS", "partial": "PART", "fail": "FAIL", "declined": "–", "error": "ERR"}
SCORED = ("pass", "partial", "fail")


def summarise(results):
    """Per-theory aggregates used by the leaderboard and the tests."""
    noise = results.get("noise", {})
    evals = results["evals"]
    rows = []
    for label, t in results["theories"].items():
        cells, skills, bits = {}, [], 0.0
        counts = {"pass": 0, "partial": 0, "fail": 0, "declined": 0, "error": 0}
        null_passes = dagger_passes = slack_passes = 0
        k_local = 0
        no_holdout = []
        for eval_id in evals:
            r = t.get("results", {}).get(eval_id, {"status": "declined"})
            counts[r["status"]] += 1
            if r["status"] == "pass":
                null_passes += bool(noise.get(eval_id, {}).get("null_test"))
                dagger_passes += bool(r.get("no_holdout"))
                slack_passes += bool(r.get("via_slack"))
            d_noise = (noise.get(eval_id, {}).get("anchor") or noise.get(eval_id, {}).get("median"))
            s = skill(r.get("distance"), d_noise) if r["status"] in SCORED else 0.0
            if r["status"] in SCORED and s is None:
                s = 1.0 if r["status"] == "pass" else 0.0
            coverage = r.get("coverage", 1.0) if r["status"] in SCORED else 0.0
            s = (s or 0.0) * coverage
            cells[eval_id] = {"status": r["status"], "skill": s, "distance": r.get("distance"), "p": r.get("p"),
                              "coverage": coverage, "no_holdout": bool(r.get("no_holdout")),
                              "via_slack": bool(r.get("via_slack"))}
            skills.append(s or 0.0)
            if r["status"] == "pass" and d_noise and math.isfinite(d_noise) and d_noise > 1 and r.get("distance") is not None:
                # points used up by parameters fitted on this very eval explain nothing
                free_here = len(r.get("fitted_here", [])) + (r.get("k_local", 0) or 0)
                bits += max(r["n"] - free_here, 0) * math.log2(d_noise / max(r["distance"], 1.0))
            k_local += r.get("k_local", 0) or 0
            if r.get("no_holdout"):
                no_holdout.append(eval_id)
        static = t.get("static", {})
        params = t.get("parameters", {})
        # counted from what the fit observed (which evals respond), never from the theory's own report
        k_free = sum(1 for name, p in params.items() if p.get("free") and p.get("responds"))
        typed_digits = static.get("literal_digits", 0) + static.get("manifest_digits", 0)
        description_bits = (8 * static.get("gzip_bytes", 0) + 32 * (k_free + k_local)
                            + 3.32 * static.get("manifest_digits", 0))
        attempted = counts["pass"] + counts["partial"] + counts["fail"]
        probes = t.get("probes") or {}
        rows.append({
            "label": label, "kind": t.get("kind", "?"), "name": t.get("name", label), "counts": counts,
            "null_passes": null_passes, "dagger_passes": dagger_passes, "slack_passes": slack_passes,
            "attempted": attempted, "overall_skill": sum(skills) / max(len(skills), 1),
            "attempted_skill": (sum(s for s, e in zip(skills, evals) if cells[e]["status"] in SCORED)
                                / attempted) if attempted else None,
            "k_free": k_free, "k_local": k_local, "constants": t.get("constants_used", []),
            "static": static, "typed_digits": typed_digits, "bits_explained": bits,
            "description_bits": description_bits,
            "compression": bits / description_bits if description_bits else None,
            "probes": {k: (probes.get(k, {}).get("ok") if probes.get(k, {}).get("total") else None)
                       for k in ("determinism", "unit_covariance", "continuity")},
            "probe_detail": probes, "seconds": t.get("theory_seconds"), "cells": cells,
            "no_holdout": no_holdout, "fitted_on_test": t.get("fitted_on_test", []),
            "sandboxed": t.get("sandboxed"), "sandbox": t.get("sandbox"), "sandbox_leaks": t.get("sandbox_leaks") or [],
            "fatal": t.get("fatal"),
        })
    rows.sort(key=lambda r: (KIND_ORDER.get(r["kind"], 9), -r["overall_skill"], r["label"]))
    return rows


def _qualify(r):
    parts = [f"{r[key]} {name}" for key, name in (("null_passes", "null"), ("dagger_passes", "†"), ("slack_passes", "‡"))
             if r[key]]
    return f" ({', '.join(parts)})" if parts else ""


def _flag(value):
    return {True: "ok", False: "**FAIL**", None: "n/a"}[value]


def markdown(results):
    rows = summarise(results)
    evals = results["evals"]
    out = ["# Leaderboard", "",
           f"Generated {results['generated']} from commit {results.get('commit') or '(uncommitted)'} by "
           "`python3 -m pe run && python3 -m pe report`. Do not edit by hand.", "",
           f"{len(evals)} evals, {len(rows)} theory variants.", "",
           "## Theories", "",
           "| theory | kind | pass | partial | fail | no prediction | skill (all evals) | skill (attempted) | free params | per-object params | fixed inputs | measured constants used | code lines | typed digits | gzip bytes | bits explained / bit of theory | probes: repeat / units / continuity |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        c = r["counts"]
        comp = f"{r['compression']:.2f}" if r["compression"] is not None else "n/a"
        att = f"{r['attempted_skill']:.2f}" if r["attempted_skill"] is not None else "n/a"
        st = r["static"]
        out.append(f"| `{r['label']}` | {r['kind']} | {c['pass']}{_qualify(r)} | {c['partial']} | {c['fail'] + c['error']} | {c['declined']} | "
                   f"{r['overall_skill']:.2f} | {att} | {r['k_free']} | {r['k_local']} | {st.get('fixed_parameters', 0)} | "
                   f"{len(r['constants'])} ({', '.join(r['constants']) or 'none'}) | {st.get('loc', 0)} | "
                   f"{r['typed_digits']} | {st.get('gzip_bytes', 0)} | {comp} | "
                   f"{_flag(r['probes']['determinism'])} / {_flag(r['probes']['unit_covariance'])} / "
                   f"{_flag(r['probes']['continuity'])} |")
    out += ["", "Reading the columns:", "",
            "- **pass** counts verdicts. In brackets, how many of them carry less weight than they seem to: "
            "*null* tests, where answering zero to every question passes; † passes, where a parameter was "
            "fitted on the eval's own data; ‡ passes, which depend on or are no sharper than the uncertainty "
            "of the theory's own fitted parameters.",
            "- **partial** means the theory answered only some of an eval's points and is consistent with "
            "those; it is not a pass, and skill is scaled by the fraction covered.",
            "- **skill** is the fraction of the distance from knowing nothing (0) to the data's own precision (1) "
            "that a theory covers, measured in decades of root-mean-square misfit. A missing prediction counts as 0 "
            "in *all evals* and is left out of *attempted*. FAIL with high skill means close, but not at the "
            "precision of the measurement.",
            "- **free params** are fitted by the harness on train evals only; **per-object params** are fitted "
            "inside an eval (one set per galaxy, for example).",
            "- **fixed inputs** are numbers the theory declares and does not fit (measured masses, chosen "
            "integers). They are visible in its manifest and their digits are counted.",
            "- **measured constants used** is observed by perturbing each constant and watching the answers.",
            "- **typed digits** counts the significant digits of numeric literals in everything the theory can "
            "read of its own files, plus the numbers in its manifest. A memorised table needs about as many as "
            "the data it reproduces, unless it encodes them; the next two columns catch that.",
            "- **bits explained / bit of theory** divides the information in the data a theory reproduces "
            "(passed evals only) by the compressed size of its source plus 32 bits per fitted parameter. It is "
            "several times lower for a table than for the reference, and grows with every eval a theory "
            "passes without new code.",
            "- **probes** are described in docs/INTEGRITY.md.", ""]
    domains = sorted({e["domain"] for e in evals.values()})
    out += ["## Results by eval", "",
            "Each cell: verdict and skill. `–` means the theory makes no prediction. (open) marks a declared "
            "open problem that the reference does not pass; (weak) marks an eval that random numbers pass "
            "about one time in twenty. † means a parameter of "
            "the theory was fitted on this eval's own data because no train eval constrains it: the verdict "
            "then tests less than it appears to. ‡ means the verdict depends on the uncertainty of "
            "the theory's own fitted parameters: either it fails as a point prediction and passes only when "
            "that uncertainty is allowed for (at most three times the data's uncertainty is honoured), or its "
            "prediction is more than three times vaguer than the data. Skill is charged for the width.", ""]
    labels = [r["label"] for r in rows]
    by_label = {r["label"]: r for r in rows}
    for domain in domains:
        out += [f"### {domain}", "", "| eval | split | points | " + " | ".join(f"`{l}`" for l in labels) + " |",
                "|---|---|---|" + "---|" * len(labels)]
        for eval_id, e in evals.items():
            if e["domain"] != domain:
                continue
            cells = []
            for l in labels:
                cell = by_label[l]["cells"][eval_id]
                if cell["status"] in SCORED:
                    part = f" ({cell['coverage']:.0%} of points)" if cell.get("coverage", 1.0) < 1.0 else ""
                    dagger = ("†" if cell.get("no_holdout") else "") + ("‡" if cell.get("via_slack") else "")
                    cells.append(f"{MARK[cell['status']]}{dagger} {cell['skill']:.2f}{part}")
                else:
                    cells.append(MARK[cell["status"]])
            null = " (null test)" if results.get("noise", {}).get(eval_id, {}).get("null_test") else ""
            null += " (weak)" if e.get("weak") else ""
            null += " (open)" if not e.get("reference") else ""
            out.append(f"| `{eval_id}`{null} | {e['split']} | {e['n']} | " + " | ".join(cells) + " |")
        out.append("")
    notes = []
    for r in rows:
        if r["fatal"]:
            notes.append(f"- `{r['label']}` could not be run: {r['fatal'].splitlines()[0]}")
        if r["no_holdout"]:
            notes.append(f"- `{r['label']}`: no train eval constrains some parameter, so it was fitted on the "
                         f"test data that score {', '.join(r['no_holdout'])} (no holdout there).")
        if r["sandboxed"] is False:
            notes.append(f"- `{r['label']}` ran without the sandbox.")
        elif r["sandbox"] not in (None, "bubblewrap") or r["sandbox_leaks"]:
            notes.append(f"- `{r['label']}` ran under the weaker sandbox ({r['sandbox']}): files are confined, "
                         f"but the network, other processes and system tables of constants are not hidden"
                         + (f"; canary: {', '.join(r['sandbox_leaks'])}" if r["sandbox_leaks"] else "") + ".")
        libraries = r["static"].get("constant_libraries")
        if libraries:
            notes.append(f"- `{r['label']}` refers to a library of tabulated constants ({', '.join(libraries)}).")
    if notes:
        out += ["## Notes", ""] + notes + [""]
    return "\n".join(out)


def details(results):
    """One section per eval: every theory's numbers side by side, with delta chi2 against the reference."""
    rows = summarise(results)
    out = ["# Results in detail", "",
           f"Generated {results['generated']}. One section per eval. D is the root-mean-square pull "
           "(1 = as good as the data), including the theory's own predictive width where parameters fitted "
           "elsewhere are uncertain. † a parameter was fitted on this eval's own data. ‡ fails as a point "
           "prediction, passes within the uncertainty of its fitted parameters. The last column is "
           "chi-squared minus the reference theory's.", ""]
    for eval_id, e in results["evals"].items():
        noise = results.get("noise", {}).get(eval_id, {})
        out += [f"## {e['domain']}/{eval_id}", "", e["title"] + ".  " + " ".join(str(e.get("question", "")).split()), "",
                f"{e['n']} points; split: {e['split']}; reference: {e['reference'] or 'none (open problem)'}; "
                f"passes at p >= {e['pass_p']:g}; noise D (median over seeds) = {noise.get('median', float('nan')):.3g}; "
                f"zero-prediction D = {noise.get('null') if noise.get('null') is None else format(noise['null'], '.3g')}.", "",
                "| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |",
                "|---|---|---|---|---|---|---|---|---|---|---|"]
        reference = results["theories"].get(e["reference"] or "", {}).get("results", {}).get(eval_id, {})
        for r in rows:
            t = results["theories"][r["label"]]
            x = t.get("results", {}).get(eval_id, {"status": "declined"})
            if x["status"] == "declined":
                continue
            if x["status"] == "error":
                out.append(f"| `{r['label']}` | ERROR | | | | | | | | {x.get('reason', '')[:80]} | |")
                continue
            route = "; ".join(sorted({v.split(":")[0] if v == "direct" else v for v in x.get("routes", {}).values()}))
            delta = ""
            if reference.get("chi2") is not None and x.get("n") == reference.get("n") and math.isfinite(x["chi2"]):
                delta = f"{x['chi2'] - reference['chi2']:+.4g}"
            flags = ", ".join(x.get("fitted_here", [])) + (" (no holdout)" if x.get("no_holdout") else "")
            if x.get("k_local"):
                flags += f" +{x['k_local']} per-object"
            cov = f" ({x['coverage']:.0%} of points)" if x.get("coverage", 1.0) < 1.0 else ""
            chi2 = f"{x['chi2']:.5g}" if math.isfinite(x["chi2"]) else "inf"
            marks = ("†" if x.get("no_holdout") else "") + ("‡" if x.get("via_slack") else "")
            raw = f"{x['p_raw']:.3g}" if x.get("p_raw") is not None and x.get("via_slack") else ""
            out.append(f"| `{r['label']}` | {MARK[x['status']]}{marks}{cov} | {chi2} | {x['n']} | {x['p']:.3g} | {raw} | "
                       f"{x['distance']:.3g} | {r['cells'][eval_id]['skill']:.2f} | {route} | {flags} | {delta} |")
        silent = [r["label"] for r in rows
                  if results["theories"][r["label"]].get("results", {}).get(eval_id, {"status": "declined"})["status"] == "declined"]
        declared = []
        for r in rows:
            t = results["theories"][r["label"]]
            x = t.get("results", {}).get(eval_id, {})
            if x.get("status") not in SCORED:
                continue
            for capability, statements in (t.get("assumptions") or {}).items():
                if capability in e["capabilities"] or any(capability in str(v) for v in x.get("routes", {}).values()):
                    declared += [f"- `{r['label']}`, {capability}: {s}" for s in statements]
        if declared:
            out += ["", "Assumptions declared by theories (answers that rest on something their code does not derive):", ""] + declared
        if silent:
            out += ["", "No prediction: " + ", ".join(f"`{s}`" for s in silent) + "."]
        out.append("")
    return "\n".join(out)


def figure(results, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    rows = summarise(results)
    evals = list(results["evals"])
    noise = results.get("noise", {})
    grid = np.full((len(evals), len(rows)), np.nan)
    for j, r in enumerate(rows):
        for i, e in enumerate(evals):
            cell = r["cells"][e]
            if cell["status"] in SCORED:
                grid[i, j] = cell["skill"]
    fig, ax = plt.subplots(figsize=(2.6 + 0.42 * len(rows), 1.8 + 0.2 * len(evals)), dpi=130)
    cmap = plt.get_cmap("RdYlGn").copy()
    cmap.set_bad("#e9e9e9")
    image = ax.imshow(grid, cmap=cmap, vmin=0, vmax=1, aspect="auto")
    ax.set_xticks(range(len(rows)), [r["label"] for r in rows], rotation=60, ha="right", fontsize=7)
    labels = []
    for e in evals:
        meta = results["evals"][e]
        tag = " (open)" if not meta.get("reference") else ""
        tag += " (null)" if noise.get(e, {}).get("null_test") else ""
        labels.append(e + tag)
    ax.set_yticks(range(len(evals)), labels, fontsize=6.5)
    for j, r in enumerate(rows):
        for i, e in enumerate(evals):
            cell = r["cells"][e]
            if cell["status"] == "pass":
                mark = "✓" + ("†" if cell.get("no_holdout") else "") + ("‡" if cell.get("via_slack") else "")
                ax.text(j, i, mark, ha="center", va="center", fontsize=6, color="black")
            elif cell["status"] == "error":
                ax.text(j, i, "!", ha="center", va="center", fontsize=6, color="black")
    # domain blocks on the left, theory kinds on top
    domains = [results["evals"][e]["domain"] for e in evals]
    start = 0
    for i in range(1, len(evals) + 1):
        if i == len(evals) or domains[i] != domains[start]:
            if i < len(evals):
                ax.axhline(i - 0.5, color="white", linewidth=2.0)
            ax.text(len(rows) - 0.3, (start + i - 1) / 2.0, domains[start], fontsize=8, va="center", ha="left",
                    rotation=270, color="#333333")
            start = i
    kinds = [r["kind"] for r in rows]
    start = 0
    for j in range(1, len(rows) + 1):
        if j == len(rows) or kinds[j] != kinds[start]:
            if j < len(rows):
                ax.axvline(j - 0.5, color="white", linewidth=2.0)
            ax.text((start + j - 1) / 2.0, -0.9, kinds[start], fontsize=8, ha="center", va="bottom", color="#333333")
            start = j
    ax.set_title("skill: 0 = knows nothing, 1 = as good as the data.  ✓ passes († parameter fitted here, "
                 "‡ within own parameter uncertainty).  grey = no prediction", fontsize=8, pad=16)
    fig.colorbar(image, ax=ax, fraction=0.02, pad=0.05)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def write(results=None):
    if results is None:
        results = json.loads((RESULTS / "latest.json").read_text(encoding="utf-8"))
    (ROOT / "LEADERBOARD.md").write_text(markdown(results) + "\n", encoding="utf-8")
    (RESULTS / "DETAILS.md").write_text(details(results) + "\n", encoding="utf-8")
    try:
        figure(results, RESULTS / "skill-matrix.png")
    except Exception as error:    # a missing plotting backend must not block the table
        print(f"(figure skipped: {error})")
    return ROOT / "LEADERBOARD.md"
