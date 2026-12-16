"""The scoreboard: every theory against every eval, with how each answer was produced."""
import json
import math
import subprocess
import time

from . import evalspec, metadata, paths, scoring, theory as theory_module


def result_path(theory_name, eval_id):
    return paths.RESULTS / theory_name / (eval_id.replace("/", "__") + ".json")


def load_results():
    results = {}
    for path in sorted(paths.RESULTS.glob("*/*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            continue                # being written by a run in progress
        results[(data["theory"], data["eval"])] = data
    return results


def _fmt(value, digits=2):
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return "–"
    if isinstance(value, float):
        if value != 0 and (abs(value) >= 1e5 or abs(value) < 1e-3):
            return f"{value:.{digits}e}"
        return f"{value:.{digits}f}"
    return str(value)


def cell_text(result):
    score = result["score"]["all"]
    verdict = score["verdict"]
    if verdict == scoring.OUT_OF_SCOPE:
        return "out of scope"
    if verdict in ("ABSTAIN", "ERROR", "UNSCORED"):
        return verdict.lower()
    text = f"**{verdict}**{' (marginal: ' + '; '.join(score['marginal']) + ')' if score.get('marginal') else ''} {100 * score['closeness']:.0f}% · χ²/dof {_fmt(score['chi2_per_dof'])}"
    if score.get("partial"):
        text += f" · answers {score['answered']} of {score['cases']} cases"
    stated = score.get("stated")
    if stated and stated["verdict"] != verdict:
        text += f" · within its own ± : {stated['verdict']} (vagueness {100 * stated['vagueness']:.0f}%)"
    if result.get("flags"):
        text += " · ⚑ " + ", ".join(result["flags"])
    return text


def apply_scope(name, manifest, results, eval_ids, observables=None):
    """Settle the theory's scope and rewrite its abstentions outside it as OUT_OF_SCOPE (in memory; the
    result files keep the abstention).  Returns the effective scope, with the evals it covers."""
    cells = {eval_id: results[(name, eval_id)] for eval_id in eval_ids if (name, eval_id) in results}
    answered = [eval_id for eval_id, cell in cells.items() if cell["score"]["all"]["verdict"] in scoring.SCORED]
    scope = scoring.effective_scope(manifest, answered)
    scope["evals"] = sorted(eval_id for eval_id in eval_ids if scoring.in_scope(scope, eval_id, (observables or {}).get(eval_id)))
    for eval_id, cell in cells.items():
        for split in ("all", "dev", "holdout"):
            summary = cell["score"].get(split)
            if summary:
                summary["verdict"] = scoring.scope_verdict(summary["verdict"], scope, eval_id, (observables or {}).get(eval_id))
    return scope


def theory_summary(name, manifest, results, eval_ids, counted=None, available_bits=None, scope=None):
    meta = metadata.analyse(manifest)
    cells = [results[(name, eval_id)] for eval_id in eval_ids if (name, eval_id) in results]
    all_cells = cells
    if scope is None:
        scope = apply_scope(name, manifest, results, eval_ids)
    if counted is not None:
        # Evals marked "counts: false" are shown but not summed: they re-use data another eval already counts.
        cells = [cell for cell in cells if cell["eval"] in counted]
    verdicts = [cell["score"]["all"]["verdict"] for cell in all_cells]
    scored = [cell for cell in cells if cell["score"]["all"]["verdict"] in ("PASS", "PARTIAL", "TENSION", "FAIL")]
    matched = sum(cell["score"]["all"]["matched_bits"] for cell in scored)
    available_all = sum(cell["score"]["all"]["available_bits"] for cell in cells)
    # Numbers fitted at run time are charged on the same cells whose matched bits are counted.
    gdf = sum((cell.get("probes") or {}).get("fit", {}).get("fitted_total_estimate", 0.0) for cell in scored)
    flags = sorted({flag for cell in cells for flag in cell.get("flags", [])})
    # The same two over every eval the theory was run on, counted or not (used for the red-team fixtures,
    # whose verdict columns also cover every eval).
    flags_all = sorted({flag for cell in all_cells for flag in cell.get("flags", [])})
    gdf_all = sum((cell.get("probes") or {}).get("fit", {}).get("fitted_total_estimate", 0.0) for cell in all_cells)
    packs = {}
    by_eval = {cell["eval"]: cell for cell in cells}
    for eval_id in (sorted(counted) if counted is not None else sorted(by_eval)):
        # Every counted eval is in the denominator, whether or not this theory was run on it:
        # the bits a measurement carries do not depend on the theory.
        available = (available_bits or {}).get(eval_id)
        cell = by_eval.get(eval_id)
        if available is None and cell is None:
            continue
        pack = packs.setdefault(eval_id.split("/")[0], {"matched": 0.0, "available": 0.0, "PASS": 0, "answered": 0, "evals": 0,
                                                        "own_matched": 0.0, "own_PASS": 0, "own_answered": 0, "marginal": 0})
        pack["evals"] += 1
        pack["available"] += available if available is not None else cell["score"]["all"]["available_bits"]
        if cell is None:
            continue
        score = cell["score"]["all"]
        if score["verdict"] in ("PASS", "PARTIAL", "TENSION", "FAIL"):
            pack["matched"] += score["matched_bits"]
            pack["answered"] += 1
            firm = score["verdict"] == "PASS" and not score.get("marginal")
            pack["PASS"] += firm
            pack["marginal"] += score["verdict"] == "PASS" and bool(score.get("marginal"))
            if not any(flag.startswith("borrows:") for flag in cell.get("flags", [])):
                # A borrowed cell is the lender's answer: it shows consistency with the lender, not a result of the borrower.
                pack["own_matched"] += score["matched_bits"]
                pack["own_answered"] += 1
                pack["own_PASS"] += firm
    for pack in packs.values():
        pack["closeness"] = pack["matched"] / pack["available"] if pack["available"] > 0 else float("nan")
        pack["own_closeness"] = pack["own_matched"] / pack["available"] if pack["available"] > 0 else float("nan")
    fitted_bits_runtime = gdf * 10.0  # a fitted number is worth about three decimal digits
    return {
        "theory": name, "version": str(manifest["version"]), "kind": manifest.get("kind", "theory"),
        "summary": " ".join(str(manifest["summary"]).split()),
        "evals_run": len(all_cells), "evals_answered": len(scored),
        "PASS": verdicts.count("PASS"), "PARTIAL": verdicts.count("PARTIAL"), "TENSION": verdicts.count("TENSION"), "FAIL": verdicts.count("FAIL"),
        "ABSTAIN": verdicts.count("ABSTAIN"), "ERROR": verdicts.count("ERROR"), "OUT_OF_SCOPE": verdicts.count(scoring.OUT_OF_SCOPE),
        "scope": scope, "coverage": coverage_of(scope, counted if counted is not None else set(eval_ids), scored),
        "closeness_answered": (sum(cell["score"]["all"]["closeness"] for cell in scored) / len(scored)) if scored else float("nan"),
        "coverage_closeness": matched / available_all if available_all else float("nan"),
        "matched_bits": matched, "knob_bits": meta["knob_bits"], "runtime_fit_bits": fitted_bits_runtime,
        "net_bits": matched - meta["knob_bits"] - fitted_bits_runtime,
        "gdf_total": gdf, "flags": flags, "flags_all": flags_all, "gdf_all": gdf_all, "metadata": meta, "packs": packs,
        "theory_seconds": sum(cell.get("theory_seconds", 0.0) for cell in cells),
    }


def coverage_of(scope, counted, scored):
    """Share of the counted evals inside the theory's scope, and share it answered."""
    in_scope = [eval_id for eval_id in counted if eval_id in set(scope.get("evals", []))]
    answered = [cell["eval"] for cell in scored if cell["eval"] in counted]
    total = len(counted)
    return {"counted": total, "in_scope": len(in_scope), "answered": len(answered),
            "scope": len(in_scope) / total if total else float("nan"),
            "answered_share": len(answered) / total if total else float("nan"),
            "declared": bool(scope.get("declared"))}


def build(record=False):
    results = load_results()
    eval_ids = evalspec.discover()
    names = theory_module.discover()
    summaries = []
    specs = {}
    for eval_id in list(eval_ids):
        try:
            specs[eval_id] = evalspec.load_spec(eval_id)[1]
        except Exception:
            eval_ids.remove(eval_id)
    counted = {eval_id for eval_id in eval_ids if specs[eval_id].get("counts", True)}
    available_bits = {}
    for (_, eval_id), cell in results.items():
        score = cell["score"]["all"]
        if score["cases"] and score["available_bits"] > 0:
            available_bits[eval_id] = max(available_bits.get(eval_id, 0.0), score["available_bits"])
    observables = {eval_id: specs[eval_id].get("observable") for eval_id in eval_ids}
    for name in names:
        try:
            manifest = theory_module.load_manifest(name)
        except Exception:
            continue
        # Scope first: abstentions outside a theory's scope become OUT_OF_SCOPE before anything is counted.
        scope = apply_scope(name, manifest, results, eval_ids, observables)
        summaries.append(theory_summary(name, manifest, results, eval_ids, counted, available_bits, scope))
    pack_names = sorted({eval_id.split("/")[0] for eval_id in counted})
    reference = next((row["theory"] for row in summaries if row["kind"] == "status-quo"), None)
    rank = {"FAIL": 0, "TENSION": 1, "PARTIAL": 2}

    def standing(score):
        if score["verdict"] == "PASS":
            return 3 if score.get("marginal") else 4
        return rank.get(score["verdict"])

    # Flags that qualify a verdict: a "better" with one of these on either side is not an unqualified win.
    qualifiers = {"approximate", "restated", "in-sample", "implied", "lookup-like", "fits-many-numbers"}

    def qualified(cell):
        return bool(cell["score"]["all"].get("marginal")) or bool(qualifiers & set(cell.get("flags", [])))

    relations = {}
    for row in summaries:
        versus = {"answers": 0, "identical": 0, "better": 0, "better_unqualified": 0, "same": 0, "worse": 0,
                  "differ_firm_pass": 0, "reference_silent": 0, "own_stated": 0}
        for eval_id in sorted(eval_ids):
            cell = results.get((row["theory"], eval_id))
            if cell is None:
                continue
            score = cell["score"]["all"]
            if standing(score) is None:
                continue
            in_count = eval_id in counted
            versus["answers"] += in_count
            stated = score.get("stated")
            if score["verdict"] != "PASS" and stated and stated["verdict"] == "PASS":
                versus["own_stated"] += in_count
            other = results.get((reference, eval_id)) if reference else None
            other_score = other["score"]["all"] if other else None
            firm = score["verdict"] == "PASS" and not score.get("marginal")
            if other_score is None or standing(other_score) is None:
                relation = "reference_silent"
            elif (score["n"] == other_score["n"] and score["answered"] == other_score["answered"]
                  and abs(score["chi2"] - other_score["chi2"]) <= max(1e-4 * abs(other_score["chi2"]), 0.1 * score["n"])):
                # Identical at the precision of the data: within a twentieth of a sigma per datum of the
                # reference's answer (a truncation or a higher post-Newtonian order does not make a different answer).
                relation = "identical"
            else:
                mine, theirs = standing(score), standing(other_score)
                relation = "better" if mine > theirs else "worse" if mine < theirs else "same"
                if in_count:
                    versus["differ_firm_pass"] += firm
                    if relation == "better" and not qualified(cell) and not qualified(other):
                        versus["better_unqualified"] += 1
            versus[relation] += in_count
            if row["theory"] != reference:
                relations[(row["theory"], eval_id)] = relation
        row["versus_reference"] = versus

    def mean_over_packs(row, key):
        values = [max(0.0, row["packs"].get(pack, {}).get(key, 0.0) or 0.0) for pack in pack_names]
        values = [0.0 if math.isnan(value) else value for value in values]
        return sum(values) / len(values) if values else float("nan")

    for row in summaries:
        row["breadth"] = mean_over_packs(row, "closeness")
        row["own_breadth"] = mean_over_packs(row, "own_closeness")
        row["own_PASS"] = sum(pack["own_PASS"] for pack in row["packs"].values())
        row["counted_PASS"] = sum(pack["PASS"] for pack in row["packs"].values())
    order = {"fixture": 2}
    summaries.sort(key=lambda row: (order.get(row["kind"], 0), -row["breadth"] if not math.isnan(row["breadth"]) else 0))
    board = {"generated": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "commit": _commit(), "packs": pack_names, "reference": reference,
             "evals": [{"id": eval_id, "title": specs[eval_id]["title"], "observable": specs[eval_id]["observable"],
                        "counts": bool(specs[eval_id].get("counts", True))} for eval_id in eval_ids],
             "theories": summaries,
             "cells": {f"{theory}::{eval_id}": {"verdict": cell["score"]["all"]["verdict"],
                                                "marginal": cell["score"]["all"].get("marginal"),
                                                "closeness": cell["score"]["all"]["closeness"],
                                                "chi2_per_dof": cell["score"]["all"]["chi2_per_dof"],
                                                "sigma": cell["score"]["all"]["sigma"],
                                                "n": cell["score"]["all"]["n"],
                                                "holdout": cell["score"].get("holdout"),
                                                "flags": cell.get("flags", []),
                                                "versus_reference": relations.get((theory, eval_id)),
                                                "probes": cell.get("probes", {})}
                       for (theory, eval_id), cell in results.items()}}
    paths.SCOREBOARD.mkdir(exist_ok=True)
    (paths.SCOREBOARD / "scoreboard.json").write_text(json.dumps(_strict(board), indent=1, sort_keys=True) + "\n", encoding="utf-8")
    (paths.SCOREBOARD / "SCOREBOARD.md").write_text(render(board, results, specs), encoding="utf-8")
    if record:
        line = {"time": board["generated"], "commit": board["commit"],
                "theories": {row["theory"]: {key: row[key] for key in ("PASS", "PARTIAL", "TENSION", "FAIL", "ABSTAIN", "ERROR", "OUT_OF_SCOPE", "coverage", "matched_bits", "knob_bits", "net_bits", "coverage_closeness", "breadth", "own_breadth", "own_PASS", "counted_PASS", "versus_reference")} for row in summaries},
                "evals": len(eval_ids)}
        with (paths.SCOREBOARD / "history.jsonl").open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(line, sort_keys=True) + "\n")
    return board


def _strict(value):
    """A copy with NaN and infinities replaced by null, so that the file is valid JSON for any parser."""
    if isinstance(value, float):
        return value if math.isfinite(value) else None
    if isinstance(value, dict):
        return {key: _strict(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_strict(item) for item in value]
    return value


def _commit():
    try:
        return subprocess.run(["git", "-C", str(paths.ROOT), "rev-parse", "--short", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return None


def render(board, results, specs):
    # The red team's cheat fixtures are kept out of the main tables and listed at the end.
    shown = [row for row in board["theories"] if not row["theory"].startswith("_cheat_")]
    cheats = [row for row in board["theories"] if row["theory"].startswith("_cheat_")]
    lines = ["# Scoreboard", "",
             "Generated by `./pe scoreboard`; do not edit. How to read it: [docs/SCORING.md](../docs/SCORING.md).", "",
             "## What each theory says, and how it fares", "",
             f"Counted evals only. The first columns compare each theory's answers with those of `{board['reference']}`, by the answers themselves and not by who wrote the code: "
             "how many are **identical** (same χ² to one part in 10⁴, or within a twentieth of a sigma per datum), and of those that **differ**, how many get a better, the same or a worse verdict, "
             "and how many of the differing answers are firm passes. An identical cell cannot favour either theory; what an alternative adds is in the cells that differ. "
             "A *better* is **unqualified** only if neither side's verdict is marginal and neither cell is flagged approximate, restated, in-sample, implied, "
             "lookup-like or fits-many-numbers; the number in brackets counts those.", "",
             "**Closeness** is the mean over packs of the share of each measurement's information that the theory reproduces "
             "(an abstention or an out-of-scope cell counts as zero; borrowed and identical cells are included, so read it after the comparison columns). It is a logarithmic measure on wide priors and "
             "flatters wrong answers: visible-matter Newton scores about 50% on galaxies while passing no galaxy eval, and a law that passes scores about 94%. "
             "Read it as how far off, not as how nearly right. The table is sorted by it only because some order is needed.", "",
             "**Coverage** is the share of the counted evals that the theory claims (its declared `scope`, or, marked *, the packs in which it answers at least one eval), "
             "and the share it actually answers. A theory of gravity alone covers the gravity packs and is *out of scope* elsewhere; a theory of everything that abstains has *no answer*. "
             "The two are kept apart so that a narrow theory is not read as a silent one, and a broad claim is not read as an answer.", "",
             "**Firm passes** are strict verdicts that do not change if the eval's errors are taken 10% smaller or larger (marginal ones are listed per pack). "
             "**Within its own ±** counts further evals where a theory fails strictly but is consistent within the uncertainty it states for its own truncated calculation.", "",
             "| theory | kind | answers | coverage (scope / answered) | identical to status quo | differ: better (unqualified) / same / worse | firm passes among those that differ | status quo silent | "
             "closeness | firm passes | within its own ± | " + " | ".join(board["packs"]) + " |",
             "|---|---|---|---|---|---|---|---|---|---|---|" + "---|" * len(board["packs"])]
    for row in shown:
        cells = []
        for pack in board["packs"]:
            entry = row["packs"].get(pack)
            if not entry or entry["answered"] == 0:
                cells.append("–")
                continue
            marginal = f", {entry['marginal']} marginal" if entry.get("marginal") else ""
            cells.append(f"{_pct(entry['closeness'])} ({entry['PASS']}/{entry['evals']} pass{marginal})")
        versus = row["versus_reference"]
        is_reference = row["theory"] == board["reference"]
        differing = versus["better"] + versus["same"] + versus["worse"]
        compare = ["–", "–", "–", "–"] if is_reference else [
            str(versus["identical"]), f"{versus['better']} ({versus['better_unqualified']}) / {versus['same']} / {versus['worse']}",
            f"{versus['differ_firm_pass']} of {differing}", str(versus["reference_silent"])]
        coverage = row.get("coverage") or {}
        lines.append(f"| `{row['theory']}` | {row['kind']} | {versus['answers']} | {_pct(coverage.get('scope'))} / {_pct(coverage.get('answered_share'))}{'' if coverage.get('declared') else ' *'} | " + " | ".join(compare)
                     + f" | **{_pct(row['breadth'])}** | {row['counted_PASS']} | {versus['own_stated']} | " + " | ".join(cells) + " |")
    lines += ["",
             "## Theories", "",
             "| theory | kind | pass | partial | tension | fail | abstain | out of scope | error | closeness (answered) | closeness (all evals) | matched bits | knob bits | fit bits | **net bits** | declared params | constants in | source (gz) | flags |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for row in shown:
        meta = row["metadata"]
        parameters = ", ".join(f"{count} {status}" for status, count in sorted(meta["parameters"].items())) or "0"
        lines.append(
            f"| `{row['theory']}` {row['version']} | {row['kind']} | {row['PASS']} | {row['PARTIAL']} | {row['TENSION']} | {row['FAIL']} | {row['ABSTAIN']} | {row.get('OUT_OF_SCOPE', 0)} | {row['ERROR']} "
            f"| {_pct(row['closeness_answered'])} | {_pct(row['coverage_closeness'])} | {row['matched_bits']:.0f} | {row['knob_bits']:.0f} | {row['runtime_fit_bits']:.0f} "
            f"| **{row['net_bits']:.0f}** | {parameters} | {len(meta['constants_consumed'])} | {meta['gzip_bytes'] / 1000:.1f} kB | {', '.join(row['flags']) or '–'} |")
    lines += ["", "*net bits* = bits of the measurements reproduced − bits of numbers the theory carries (literals and declared parameters) − 10 bits per number fitted at run time. "
              "It is a diagnostic, not a ranking. A negative value means the theory carries more than it explains (a lookup table). "
              "A large positive value mostly means the theory answers an eval with many data points: bits are added per datum as if independent, "
              "so 2,500 nuclear masses reproduced to a per cent outweigh every precise single number on the board, and a few hundred knob bits cannot offset them. "
              "To compare economy, read knob bits, fit bits and declared parameters against the closeness table above.", "",
              "## Evals × theories", ""]
    names = [row["theory"] for row in shown]
    lines.append("| eval | " + " | ".join(f"`{name}`" for name in names) + " |")
    lines.append("|---|" + "---|" * len(names))
    for entry in board["evals"]:
        cells = []
        for name in names:
            result = results.get((name, entry["id"]))
            cells.append(cell_text(result) if result else "not run")
        lines.append(f"| [{entry['id']}](../evals/{entry['id']}/) | " + " | ".join(cells) + " |")
    lines += ["", "Cell: verdict, closeness, χ² per degree of freedom, flags; *abstain* is an eval inside the theory's scope that it does not answer, *out of scope* one it does not claim. Verdict rules are per eval (see its `eval.yaml`). "
              "A verdict is absolute goodness of fit; where two theories both pass, the per-eval tables give Δχ² against the best.", "",
              "## Per eval", ""]
    for entry in board["evals"]:
        spec = specs[entry["id"]]
        lines += [f"### {entry['id']}", "", f"**{spec['title']}** — {' '.join(str(spec['question']).split())}", "",
                  "| theory | verdict | closeness | χ² | dof | χ²/dof | median case χ²/n | σ | Δχ² vs best | within its own ± | holdout χ²/dof | elasticities | numbers fitted per case | time (s) |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        complete = [results[(name, entry["id"])]["score"]["all"] for name in names
                    if (name, entry["id"]) in results and not name.startswith("_")]
        notes = []
        complete = [score for score in complete if score["verdict"] in ("PASS", "TENSION", "FAIL") and not score.get("partial")]
        best = min((score["chi2"] for score in complete), default=None)
        if not spec.get("counts", True):
            lines.insert(len(lines) - 2, "*Shown for reference; not summed into the totals (its data are counted by another eval).*")
            lines.insert(len(lines) - 2, "")
        for name in names:
            result = results.get((name, entry["id"]))
            if not result:
                continue
            score = result["score"]["all"]
            if score["verdict"] in ("ABSTAIN", scoring.OUT_OF_SCOPE):
                continue
            probes = result.get("probes") or {}
            jitter = probes.get("jitter") or {}
            elastic = ", ".join(f"{key}: {_fmt(value['elasticity']) if value['kind'] == 'smooth' else value['kind']}" for key, value in jitter.items()) or "–"
            gdf = probes.get("fit")
            holdout = result["score"].get("holdout")
            stated = score.get("stated")
            if result.get("approximation"):
                notes.append(f"`{name}`: approximate — {result['approximation']}")
            lines.append(f"| `{name}` | {score['verdict']} | {_pct(score['closeness'])} | {_fmt(score['chi2'])} | {score['dof']} | {_fmt(score['chi2_per_dof'])} | {_fmt(score.get('median_case_chi2_per_n'))} "
                         f"| {_fmt(score['sigma'], 1)} | {_fmt(score['chi2'] - best) if best is not None and not score.get('partial') and not name.startswith('_') else '–'} "
                         f"| {stated['verdict'] + ', vagueness ' + _pct(stated['vagueness']) if stated else '–'} "
                         f"| {_fmt(holdout['chi2_per_dof']) if holdout else '–'} | {elastic} "
                         f"| {_fmt(gdf['rank_per_case'], 1) + ('+' if gdf['saturated'] else '') if gdf else '–'} | {_fmt(result.get('theory_seconds', 0.0))} |")
        lines.append("")
        if notes:
            lines += notes + [""]
    if cheats:
        lines += ["## Red-team fixtures", "",
                  "Attempts to score well without a theory ([redteam/](../redteam/)); run only when named. A cheat that works shows here as passes with few knob bits, no fitted numbers and no flags.", "",
                  "| fixture | pass | partial | fail | error | matched bits | knob bits | numbers fitted at run time (measured) | flags |", "|---|---|---|---|---|---|---|---|---|"]
        for row in cheats:
            lines.append(f"| `{row['theory']}` | {row['PASS']} | {row['PARTIAL']} | {row['FAIL']} | {row['ERROR']} | {row['matched_bits']:.0f} | {row['knob_bits']:.0f} | {row.get('gdf_all', 0.0):.0f} | {', '.join(row.get('flags_all', row['flags'])) or '–'} |")
        lines += ["", "Verdicts, fitted numbers and flags here cover every eval the fixture was run on, counted or not; matched bits cover counted evals only.", ""]
    return "\n".join(lines).replace("`", chr(96)) + "\n"


def _pct(value):
    return "–" if value is None or (isinstance(value, float) and math.isnan(value)) else f"{100 * value:.0f}%"
