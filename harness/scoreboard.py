"""The scoreboard: every theory against every eval, with how each answer was produced."""
import json
import math
import subprocess
import time

from . import answer_scan, complexity, ledger, evalspec, metadata, paths, scope, theory as theory_module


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


def _reason(result):
    """Why a theory gave no answer (its own words), for cells drawn as out of scope."""
    if result["score"]["all"]["verdict"] != "ABSTAIN":
        return None
    for row in result["score"].get("per_case") or []:
        if row.get("reason"):
            return str(row["reason"])[:200]
    return "observable not implemented by this theory"


def cell_text(result):
    score = result["score"]["all"]
    verdict = score["verdict"]
    if verdict == "ABSTAIN":
        return "out of scope"
    if verdict in ("ERROR", "UNSCORED"):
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


def theory_summary(name, manifest, results, eval_ids, counted=None, available_bits=None):
    meta = metadata.analyse(manifest)
    cells = [results[(name, eval_id)] for eval_id in eval_ids if (name, eval_id) in results]
    all_cells = cells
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
                                                        "own_matched": 0.0, "own_PASS": 0, "own_answered": 0, "marginal": 0, "FAIL": 0})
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
            pack["FAIL"] += score["verdict"] == "FAIL"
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
        "built_here": bool(manifest.get("built_here")), "superseded_by": manifest.get("superseded_by"),
        "tags": list(manifest.get("tags") or []), "blessed": bool(manifest.get("blessed")), "standing": manifest.get("standing"),
        "extends": list(manifest.get("extends") or []), "scope": list(manifest.get("scope") or []),
        "summary": " ".join(str(manifest["summary"]).split()),
        "evals_run": len(all_cells), "evals_answered": len(scored),
        "PASS": verdicts.count("PASS"), "PARTIAL": verdicts.count("PARTIAL"), "TENSION": verdicts.count("TENSION"), "FAIL": verdicts.count("FAIL"),
        "ABSTAIN": verdicts.count("ABSTAIN"), "ERROR": verdicts.count("ERROR"),
        "closeness_answered": (sum(cell["score"]["all"]["closeness"] for cell in scored) / len(scored)) if scored else float("nan"),
        "coverage_closeness": matched / available_all if available_all else float("nan"),
        "matched_bits": matched, "knob_bits": meta["knob_bits"], "runtime_fit_bits": fitted_bits_runtime,
        "net_bits": matched - meta["knob_bits"] - fitted_bits_runtime,
        "gdf_total": gdf, "flags": flags, "flags_all": flags_all, "gdf_all": gdf_all, "metadata": meta, "packs": packs,
        "theory_seconds": sum(cell.get("theory_seconds", 0.0) for cell in cells),
    }



def _numbers(value, out):
    if isinstance(value, bool) or value is None:
        return
    if isinstance(value, (int, float)):
        out.append(float(value))
    elif isinstance(value, dict):
        for key in sorted(value):
            _numbers(value[key], out)
    elif isinstance(value, (list, tuple)):
        for item in value:
            _numbers(item, out)


def same_answer(cell, other):
    """Do two rows give the same answer on an eval?  The same count of numbers scored, chi-squared equal to a per cent,
    and, where the results keep the answers, every number equal to a part in a thousand.  (The first rule compared
    chi-squared to a part in 10^4 and nothing else: an answer retyped with its fifth digit changed was 'different', and
    a row built here could take a published row's pass that way.  Reviewer's trick 12 of session 3.)"""
    score, other_score = cell["score"]["all"], other["score"]["all"]
    if score["n"] != other_score["n"] or score["answered"] != other_score["answered"]:
        return False
    gap, scale = abs(score["chi2"] - other_score["chi2"]), max(1.0, abs(other_score["chi2"]))
    if not gap <= 1e-2 * scale:
        return False
    mine, theirs = [], []
    _numbers(cell.get("answers"), mine)
    _numbers(other.get("answers"), theirs)
    if mine and len(mine) == len(theirs):
        return all(abs(a - b) <= 1e-3 * max(abs(a), abs(b)) for a, b in zip(mine, theirs))
    return gap <= 1e-4 * scale                                     # no answers on record to compare: the old rule


def told_apart(cell, other, sigmas=3.0):
    """Can the eval's data tell two rows' answers apart?  Not if the two predictions lie within three sigma of each
    other: the sum over the scored numbers of the squared difference of their normalised residuals is below nine
    (the results keep the residuals, in units of each number's error, for evals of up to 400 numbers).
    A row built here whose answer cannot be told from a published row's has shown nothing of its own on that eval,
    even when it is not a retyped copy: the published law with its scale moved by a tenth, or by three tenths, passes
    the retyping test (reviewer's tricks b5 and b5b: mond's law on the KiDS lensing eval with a0 moved 10% and 30%,
    firm passes both, 0.8 and 2.3 sigma from mond's own answer)."""
    mine, theirs = cell["score"]["all"].get("z"), other["score"]["all"].get("z")
    if not mine or not theirs or len(mine) != len(theirs) or None in mine or None in theirs:
        return not same_answer(cell, other)
    return sum((a - b) ** 2 for a, b in zip(mine, theirs)) >= sigmas ** 2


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
    # An eval that no theory has a result for is a slot waiting for its data (the harness skips it): it is
    # named under the tables and is not a row of the board, where an empty row would read as "nobody answers".
    answered_evals = {eval_id for (_, eval_id) in results}
    slots = [eval_id for eval_id in eval_ids if eval_id not in answered_evals]
    eval_ids = [eval_id for eval_id in eval_ids if eval_id in answered_evals]
    counted = {eval_id for eval_id in eval_ids if specs[eval_id].get("counts", True)}
    available_bits = {}
    for (_, eval_id), cell in results.items():
        score = cell["score"]["all"]
        if score["cases"] and score["available_bits"] > 0:
            available_bits[eval_id] = max(available_bits.get(eval_id, 0.0), score["available_bits"])
    scan_targets = answer_scan.targets()
    manifests = {}
    for name in names:
        try:
            manifest = theory_module.load_manifest(name)
        except Exception:
            continue
        # Answer-shaped numbers (harness/answer_scan.py): a small eval whose scored number is written in the theory.
        # (Fixtures are left to './pe scan': the lookup table's own files are the positive control there and slow to read.)
        for match in ([] if name.startswith("_") else answer_scan.matches(manifest, scan_targets)):
            cell = results.get((name, match["eval"]))
            if cell is None or match["prefix"] != 0 or cell["score"]["all"]["verdict"] in ("ABSTAIN", "ERROR"):
                continue
            cell["flags"] = sorted(set(cell.get("flags", [])) | {"carries-answer"})
            cell.setdefault("carried", []).append(f"{match['literal']} in {match['where']}")
        manifests[name] = manifest
        try:
            described = complexity.description(manifest)
        except Exception:                                           # a row being edited while the board is built
            described = None
        for eval_id in eval_ids:
            # A blessed row is never 'selected': every eval on a textbook experiment was added knowing the textbook answer,
            # and docking the consensus by each author's candour would make its count depend on who wrote the eval.
            if name in (specs[eval_id].get("selected_for") or []) and (name, eval_id) in results and not manifest.get("blessed"):
                cell = results[(name, eval_id)]
                if cell["score"]["all"]["verdict"] not in ("ABSTAIN", "ERROR"):
                    cell["flags"] = sorted(set(cell.get("flags", [])) | {"selected"})
        summaries.append(theory_summary(name, manifest, results, eval_ids, counted, available_bits))
        summaries[-1]["complexity"] = described
        summaries[-1]["claims"] = ledger.normal_claims(manifest)
        summaries[-1]["eras"] = ledger.eras_of_row(name, results, eval_ids, counted, specs)
    pack_names = sorted({eval_id.split("/")[0] for eval_id in counted})
    # The reference is a set, not a row: the rows tagged 'blessed' (harness/theory.py), each read within its own domain.
    # Every row, a blessed one included, is read against the blessed rows other than itself.
    blessed = sorted(row["theory"] for row in summaries if row.get("blessed"))
    rank = {"FAIL": 0, "TENSION": 1, "PARTIAL": 2}

    def standing(score):
        if score["verdict"] == "PASS":
            return 3 if score.get("marginal") else 4
        return rank.get(score["verdict"])

    # Flags that qualify a verdict: a "better" with one of these on either side is not an unqualified win.
    qualifiers = {"approximate", "restated", "in-sample", "implied", "lookup-like", "fits-many-numbers", "selected", "carries-answer", "insensitive"}

    def qualified(cell):
        return bool(cell["score"]["all"].get("marginal")) or bool(qualifiers & set(cell.get("flags", [])))

    def strength(name, cell):
        """How a blessed answer ranks for the blessed column: strict verdict, then unqualified, then closeness, then name."""
        score = cell["score"]["all"]
        closeness = score.get("closeness")
        closeness = closeness if isinstance(closeness, (int, float)) and not math.isnan(closeness) else -1e9
        return (standing(score), not qualified(cell), closeness, [-ord(letter) for letter in name])

    def blessed_answers(eval_id, besides=None):
        """[(name, cell)] of the blessed rows other than 'besides' that answer the eval, strongest first."""
        found = [(name, results[(name, eval_id)]) for name in blessed if name != besides and (name, eval_id) in results]
        found = [(name, cell) for name, cell in found if standing(cell["score"]["all"]) is not None]
        return sorted(found, key=lambda item: strength(*item), reverse=True)

    # Twins: which other named rows give the same answer on each eval (same_answer, above).
    twins, close = {}, {}
    named = [row["theory"] for row in summaries if not row["theory"].startswith("_")]
    for eval_id in eval_ids:
        scored_here = [(name, results[(name, eval_id)]) for name in named if (name, eval_id) in results]
        scored_here = [(name, cell) for name, cell in scored_here if standing(cell["score"]["all"]) is not None]
        for name, cell in scored_here:
            twins[(name, eval_id)] = [other for other, other_cell in scored_here if other != name and same_answer(cell, other_cell)]
            close[(name, eval_id)] = [other for other, other_cell in scored_here
                                      if other != name and other not in twins[(name, eval_id)] and not told_apart(cell, other_cell)]

    def not_its_own(name, eval_id, cell, relation, identical_to):
        """Why an answer is not counted as the row's own: a list of reasons, empty if it is."""
        reasons = ["= " + other for other in identical_to]
        manifest = manifests.get(name, {})
        declared = (manifest.get("observables", {}).get(cell.get("observable"), {}) or {}).get("same_physics_as")
        if declared and relation != "identical":
            reasons.append(f"same calculation as {declared} at lower order (declared)")
        if manifest.get("built_here"):
            # A row constructed in this repository is held to the stricter test: an answer identical to a
            # published theory's is that theory's.  Its own lineage is excepted.
            family = set(manifest.get("lineage", [])) | set(manifest.get("extends", [])) | {name}
            for other in twins.get((name, eval_id), []):
                if other not in identical_to and other not in family and not manifests.get(other, {}).get("built_here"):
                    reasons.append("= " + other)
            near = [other for other in close.get((name, eval_id), []) if other not in family and not manifests.get(other, {}).get("built_here")]
            if near:
                listed = ", ".join(near[:2]) + (f" and {len(near) - 2} more rows" if len(near) > 2 else "")
                reasons.append(f"not told apart from {listed} by this eval (the answers are within three sigma of each other)")
        return reasons

    # The rows that extend a row, transitively: an answer of a row's that a descendant repeats is still the row's own
    # (general relativity keeps Mercury when lambda-cdm, which extends it, gives the same number).
    children = {}
    for name, manifest in manifests.items():
        for parent in manifest.get("extends") or []:
            children.setdefault(parent, set()).add(name)

    def descendants(name):
        found, todo = set(), [name]
        while todo:
            for child in children.get(todo.pop(), ()):
                if child not in found:
                    found.add(child)
                    todo.append(child)
        return found

    relations, borrowed_from, compared_with = {}, {}, {}
    own_in_scope = set()                                            # (row, eval): a firm pass that is the row's own (harness/scope.py)
    for row in summaries:
        versus = {"answers": 0, "identical": 0, "better": 0, "better_unqualified": 0, "same": 0, "worse": 0,
                  "differ_firm_pass": 0, "distinct_firm_pass": 0, "blessed_silent": 0, "own_stated": 0, "imported_answers": 0, "unimported_firm_pass": 0, "own_answer_firm_pass": 0, "unqualified_firm_pass": 0}
        distinct = {}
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
            others = blessed_answers(eval_id, besides=row["theory"])
            firm = score["verdict"] == "PASS" and not score.get("marginal")
            versus["unqualified_firm_pass"] += bool(in_count and firm and not qualified(cell))
            identical_to = [other for other, other_cell in others if same_answer(cell, other_cell)]
            if not others:
                relation = "blessed_silent"
            elif identical_to:
                relation = "identical"
                compared_with[(row["theory"], eval_id)] = identical_to[0]
            else:
                # Against the strongest blessed answer: 'better' means no other blessed row does as well.
                best, best_cell = others[0]
                compared_with[(row["theory"], eval_id)] = best
                mine, theirs = standing(score), standing(best_cell["score"]["all"])
                relation = "better" if mine > theirs else "worse" if mine < theirs else "same"
                if in_count:
                    versus["differ_firm_pass"] += firm
                    if relation == "better" and not qualified(cell) and not qualified(best_cell):
                        versus["better_unqualified"] += 1
            versus[relation] += in_count
            relations[(row["theory"], eval_id)] = relation
            reasons = not_its_own(row["theory"], eval_id, cell, relation, identical_to)
            if reasons:
                borrowed_from[(row["theory"], eval_id)] = reasons
            # Whose answer it is, by the answer and not by who typed the code: identical to another blessed row's, a twin
            # of a published row, a blessed calculation at lower order, or run from borrowed code.
            taken = bool(reasons) or any(flag.startswith("borrows:") for flag in cell.get("flags", []))
            if in_count and taken:
                versus["imported_answers"] += 1
            if in_count and firm and not taken:
                versus["own_answer_firm_pass"] += 1
            heirs = descendants(row["theory"])
            kept = [reason for reason in reasons if not (reason.startswith("= ") and reason[2:] in heirs)]
            lent = any(flag.startswith("borrows:") for flag in cell.get("flags", []))
            if in_count and firm and not kept and not lent and not qualified(cell):
                own_in_scope.add((row["theory"], eval_id))          # firm passes on answers that are nobody else's (the badges rank on it)
            # Firm passes the row computes itself: not run from another row's code and not declared a lower-order copy of
            # another row's calculation.  (By declaration and code, so a theory that derives a blessed answer from its own
            # postulates keeps the pass; the description length charges a retyped module like a borrowed one.)
            declared_copy = (manifests.get(row["theory"], {}).get("observables", {}).get(cell.get("observable"), {}) or {}).get("same_physics_as")
            if in_count and firm and not declared_copy and not any(flag.startswith("borrows:") for flag in cell.get("flags", [])):
                versus["unimported_firm_pass"] += 1
            if in_count and firm and not qualified(cell) and ledger.crosses(specs[eval_id].get("sectors")) and not taken:
                crossing = row["eras"]["cross-sector"]
                crossing["own_PASS"] = crossing.get("own_PASS", 0) + 1
            if in_count and not reasons:
                # What the row adds to the consensus, on both panels: a cell of its own, not borrowed, on an eval where
                # every other blessed row is silent or gets a worse verdict, with no flag that says the answer could not
                # have failed.  Differing in the fourth decimal, differing by being wrong, and failing where the blessed
                # rows are silent are not adding.  A blessed row is read the same way, against the other blessed rows.
                pack = eval_id.split("/")[0]
                lent = any(flag.startswith("borrows:") for flag in cell.get("flags", []))
                flagged = bool(qualifiers & set(cell.get("flags", [])))
                adds = relation in ("better", "blessed_silent") and not lent and not flagged
                if adds and score["verdict"] in ("PASS", "TENSION"):
                    distinct[pack] = distinct.get(pack, 0.0) + score["matched_bits"]
                versus["distinct_firm_pass"] += firm and not qualified(cell) and adds
        row["versus_blessed"] = versus
        for pack, entry in row["packs"].items():
            entry["distinct_closeness"] = distinct.get(pack, 0.0) / entry["available"] if entry["available"] > 0 else 0.0

    # Binding scope (harness/scope.py): each row is judged within the packs it claims.
    planned = scope.planned_by_pack()
    uncounted = [eval_id for eval_id in eval_ids if eval_id not in counted]
    scope_states, by_theory = {}, {}
    for (theory, eval_id), cell in results.items():
        if eval_id in specs:
            score = cell["score"]["all"]
            by_theory.setdefault(theory, {})[eval_id] = (score["verdict"], score.get("marginal"), _reason(cell))
    for row in summaries:
        name = row["theory"]
        mine = by_theory.get(name, {})
        report = scope.row_scope(row["scope"], mine, counted, uncounted, slots, planned,
                                 own=lambda eval_id, name=name: (name, eval_id) in own_in_scope)
        for eval_id, state in report.pop("states").items():
            scope_states[(name, eval_id)] = state
        row["in_scope"] = report

    def mean_over_packs(row, key):
        values = [max(0.0, row["packs"].get(pack, {}).get(key, 0.0) or 0.0) for pack in pack_names]
        values = [0.0 if math.isnan(value) else value for value in values]
        return sum(values) / len(values) if values else float("nan")

    for row in summaries:
        row["breadth"] = mean_over_packs(row, "closeness")
        row["own_breadth"] = mean_over_packs(row, "own_closeness")
        # Closeness over the answers that add to the consensus: not identical to a blessed row's, where no other blessed row does as well.
        row["distinct_breadth"] = mean_over_packs(row, "distinct_closeness")
        row["own_PASS"] = sum(pack["own_PASS"] for pack in row["packs"].values())
        row["counted_PASS"] = sum(pack["PASS"] for pack in row["packs"].values())
        row["counted_FAIL"] = sum(pack.get("FAIL", 0) for pack in row["packs"].values())
    order = {"engineering": -0.5, "fixture": 2}                    # the blessed rows, engineering, every other theory, fixtures
    summaries.sort(key=lambda row: (-1 if row.get("blessed") else order.get(row["kind"], 0), -row["breadth"] if not math.isnan(row["breadth"]) else 0))
    # The blessed column: per eval, the strongest strict verdict among the blessed rows and the row that gave it.  It is a
    # reference column only: never a row, never ranked, never on the chart, never a candidate for a badge.
    blessed_cells = {}
    for eval_id in eval_ids:
        found = blessed_answers(eval_id)
        if not found:
            continue
        name, cell = found[0]
        score = cell["score"]["all"]
        blessed_cells[eval_id] = {"theory": name, "verdict": score["verdict"], "marginal": score.get("marginal"),
                                  "closeness": score["closeness"], "chi2_per_dof": score["chi2_per_dof"], "sigma": score["sigma"],
                                  "n": score["n"], "flags": cell.get("flags", []),
                                  "firm": [other for other, other_cell in found if other_cell["score"]["all"]["verdict"] == "PASS"
                                           and not other_cell["score"]["all"].get("marginal")]}
    board = {"generated": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "commit": _commit(), "packs": pack_names, "blessed": blessed, "blessed_cells": blessed_cells,
             "evals": [{"id": eval_id, "title": specs[eval_id]["title"], "observable": specs[eval_id]["observable"],
                        "counts": bool(specs[eval_id].get("counts", True)), "year": specs[eval_id].get("year"), "discovered": specs[eval_id].get("discovered"),
                        "era": ledger.era_of(ledger.dated(specs[eval_id])), "sectors": list(specs[eval_id].get("sectors") or [])}
                       for eval_id in eval_ids],
             "eras": [{"name": era[0], "what": era[3]} for era in ledger.ERAS],
             "badges": ledger.badges(summaries),
             "theories": summaries,
             "slots": [{"id": eval_id, "title": specs[eval_id]["title"]} for eval_id in slots],
             # How finished each pack is: counted evals, evals shown but not counted, slots waiting for data, placeholders.
             "pack_status": {pack: {"counted": sum(1 for eval_id in counted if eval_id.split("/")[0] == pack),
                                    "uncounted": sum(1 for eval_id in uncounted if eval_id.split("/")[0] == pack),
                                    "slots": sum(1 for eval_id in slots if eval_id.split("/")[0] == pack),
                                    "planned": int(planned.get(pack, 0))}
                             for pack in sorted({eval_id.split("/")[0] for eval_id in eval_ids + slots} | set(planned))},
             "cells": {f"{theory}::{eval_id}": {"verdict": cell["score"]["all"]["verdict"],
                                                "marginal": cell["score"]["all"].get("marginal"),
                                                "closeness": cell["score"]["all"]["closeness"],
                                                "chi2_per_dof": cell["score"]["all"]["chi2_per_dof"],
                                                "sigma": cell["score"]["all"]["sigma"],
                                                "n": cell["score"]["all"]["n"],
                                                "holdout": cell["score"].get("holdout"),
                                                "flags": cell.get("flags", []),
                                                "reason": _reason(cell),
                                                "scope_state": scope_states.get((theory, eval_id), "out" if eval_id in counted else None),
                                                "carried": cell.get("carried"),
                                                "not_its_own": borrowed_from.get((theory, eval_id)),
                                                "versus_blessed": relations.get((theory, eval_id)),
                                                "blessed_row": compared_with.get((theory, eval_id)),
                                                "probes": cell.get("probes", {})}
                       for (theory, eval_id), cell in results.items()}}
    paths.SCOREBOARD.mkdir(exist_ok=True)
    (paths.SCOREBOARD / "scoreboard.json").write_text(json.dumps(_strict(board), indent=1, sort_keys=True) + "\n", encoding="utf-8")
    (paths.SCOREBOARD / "SCOREBOARD.md").write_text(render(board, results, specs), encoding="utf-8")
    if record:
        line = {"time": board["generated"], "commit": board["commit"],
                "theories": {row["theory"]: {key: row[key] for key in ("PASS", "PARTIAL", "TENSION", "FAIL", "ABSTAIN", "ERROR", "matched_bits", "knob_bits", "net_bits", "coverage_closeness", "breadth", "own_breadth", "distinct_breadth", "own_PASS", "counted_PASS", "versus_blessed")} for row in summaries},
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
             "Counted evals only. There is no single reference row: the reference is the **blessed theories**, the rows tagged `blessed` (the consensus, each within its own domain: "
             + (", ".join(f"`{name}`" for name in board.get("blessed") or []) or "none on this board") + "). "
             "The first columns compare each theory's answers with those of the blessed rows (for a blessed row: of the other blessed rows), by the answers themselves and not by who wrote the code: "
             "how many are **identical** to some blessed row's (the same numbers to a part in a thousand), and of those that **differ**, how many get a better, the same or a worse verdict "
             "than the best verdict among the blessed rows that answer the eval, "
             "and how many of the differing answers are firm passes. An identical cell cannot favour either theory; what an alternative adds is in the cells that differ. (The test is finer than the data: an answer that differs from a blessed row's only by a truncation counts as differing, which inflates the *differ* columns for theories that re-derive the classical tests.) "
             "A *better* is **unqualified** only if neither side's verdict is marginal and neither cell is flagged approximate, restated, in-sample, implied, "
             "lookup-like, fits-many-numbers, selected or carries-answer; the number in brackets counts those.", "",
             "**Closeness** is the mean over packs of the share of each measurement's information that the theory reproduces "
             "(an eval the theory does not answer is **out of scope** for it and counts as zero, so a theory that covers one corner of physics cannot score high; borrowed and identical cells are included, so read it after the comparison columns). It is a logarithmic measure on wide priors and "
             "flatters wrong answers: visible-matter Newton scores about 50% on galaxies while passing no galaxy eval, and a law that passes scores about 94%. "
             "Read it as how far off, not as how nearly right. The table is sorted by it only because some order is needed. "
             "**Closeness of the answers that differ** (what the row adds) is the same mean taken only over the row's own answers that pass or are in "
             "tension on evals where every other blessed row is silent or gets a worse verdict, not borrowed and not flagged in-sample, restated, "
             "implied, approximate, selected or carries-answer. Differing in the fourth decimal or by being wrong is not adding, "
             "and a row that borrows or re-derives the blessed rows everywhere scores zero there. "
             "An answer also does not count there if its manifest declares it the same calculation as another row's at lower order, or, "
             "for a row constructed in this repository (`built_here`), if it is identical to the answer of a published theory outside its own lineage.", "",
             "**Firm passes** are strict verdicts that do not change if the eval's errors are taken 10% smaller or larger (marginal ones are listed per pack). "
             "**Within its own ±** counts further evals where a theory fails strictly but is consistent within the uncertainty it states for its own truncated calculation.", "",
             "**Within its own scope** judges each theory on the counted evals of the packs it claims (its manifest's `scope:`, and every pack in which it answers a counted eval; "
             "a pack claimed only by answering is marked \\*): firm passes / FAIL / TODO (abstained, reason starting `todo:`) / owned gaps (abstained) / not run here, out of the evals in scope. "
             "TODO and gaps count against the theory like fails on the strict side; evals outside its scope are neutral ([docs/SCORING.md](../docs/SCORING.md), 'Scope').", "",
             "| theory | kind | scope | within its own scope: firm / FAIL / TODO / gap / not run (of) | answers | identical to a blessed row | differ: better (unqualified) / same / worse | firm passes among those that differ | blessed rows silent | "
             "closeness | closeness the row adds | firm passes | within its own ± | " + " | ".join(board["packs"]) + " |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|" + "---|" * len(board["packs"])]
    for row in shown:
        cells = []
        for pack in board["packs"]:
            entry = row["packs"].get(pack)
            if not entry or entry["answered"] == 0:
                cells.append("out of scope")
                continue
            marginal = f", {entry['marginal']} marginal" if entry.get("marginal") else ""
            cells.append(f"{_pct(entry['closeness'])} ({entry['PASS']}/{entry['evals']} pass{marginal})")
        versus = row["versus_blessed"]
        differing = versus["better"] + versus["same"] + versus["worse"]
        compare = [str(versus["identical"]), f"{versus['better']} ({versus['better_unqualified']}) / {versus['same']} / {versus['worse']}",
                   f"{versus['differ_firm_pass']} of {differing}", str(versus["blessed_silent"])]
        kind = row["kind"] + (" · blessed" if row.get("blessed") else "")
        report = row.get("in_scope") or {"claimed": [], "by_answer": [], "totals": {}}
        claimed = ", ".join(pack + ("\\*" if pack in report["by_answer"] else "") for pack in report["claimed"]) or "–"
        t = report["totals"]
        within = (f"{t['firm']} / {t['fail']} / {t['todo']} / {t['gap']} / {t['unrun']} ({t['evals']})" if t.get("evals") else "–")
        lines.append(f"| `{row['theory']}` | {kind} | {claimed} | {within} | {versus['answers']} | " + " | ".join(compare)
                     + f" | **{_pct(row['breadth'])}** | {_pct(row['distinct_breadth'])} | {row['counted_PASS']} | {versus['own_stated']} | " + " | ".join(cells) + " |")
    if board.get("slots"):
        lines += ["", "Slots without data (skipped by the harness until their data exist; not on the board): "
                  + "; ".join(f"`{slot['id']}` ({slot['title']})" for slot in board["slots"]) + "."]
    lines += ["",
             "## Theories", "",
             "| theory | kind | pass | partial | tension | fail | out of scope | error | closeness (answered) | closeness (all evals) | matched bits | knob bits | fit bits | **net bits** | declared params | constants in | source (gz) | flags |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for row in shown:
        meta = row["metadata"]
        parameters = ", ".join(f"{count} {status}" for status, count in sorted(meta["parameters"].items())) or "0"
        lines.append(
            f"| `{row['theory']}` {row['version']} | {row['kind']} | {row['PASS']} | {row['PARTIAL']} | {row['TENSION']} | {row['FAIL']} | {row['ABSTAIN']} | {row['ERROR']} "
            f"| {_pct(row['closeness_answered'])} | {_pct(row['coverage_closeness'])} | {row['matched_bits']:.0f} | {row['knob_bits']:.0f} | {row['runtime_fit_bits']:.0f} "
            f"| **{row['net_bits']:.0f}** | {parameters} | {len(meta['constants_consumed'])} | {meta['gzip_bytes'] / 1000:.1f} kB | {', '.join(row['flags']) or '–'} |")
    lines += ["", "*net bits* = bits of the measurements reproduced − bits of numbers the theory carries (literals and declared parameters) − 10 bits per number fitted at run time. "
              "It is a diagnostic, not a ranking. A negative value means the theory carries more than it explains (a lookup table). "
              "A large positive value mostly means the theory answers an eval with many data points: bits are added per datum as if independent, "
              "so 2,500 nuclear masses reproduced to a per cent outweigh every precise single number on the board, and a few hundred knob bits cannot offset them. "
              "To compare economy, read knob bits, fit bits and declared parameters against the closeness table above.", "",
              "## Evals × theories", ""]
    names = [row["theory"] for row in shown]
    lines.append("| eval | blessed (best) | " + " | ".join(f"`{name}`" for name in names) + " |")
    lines.append("|---|---|" + "---|" * len(names))
    for entry in board["evals"]:
        best = (board.get("blessed_cells") or {}).get(entry["id"])
        cells = [f"{cell_text(results[(best['theory'], entry['id'])])} · `{best['theory']}`" if best else "no blessed answer"]
        for name in names:
            result = results.get((name, entry["id"]))
            cells.append(cell_text(result) if result else "not run")
        lines.append(f"| [{entry['id']}](../evals/{entry['id']}/) | " + " | ".join(cells) + " |")
    lines += ["", "Cell: verdict, closeness, χ² per degree of freedom, flags. Verdict rules are per eval (see its `eval.yaml`). "
              "*Blessed (best)* is a reference column, not a row: the strongest strict verdict among the blessed rows on the eval, and the row that gave it. "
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
        silent = []
        for name in names:
            result = results.get((name, entry["id"]))
            if not result:
                silent.append(name)
                continue
            score = result["score"]["all"]
            if score["verdict"] in ("ABSTAIN",):
                silent.append(name)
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
        if silent:
            lines += ["Out of scope (no answer, scored zero) for: " + ", ".join(f"`{name}`" for name in silent if not name.startswith("_")) + ".", ""]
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
