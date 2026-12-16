"""The scoreboard: every theory against every eval, with how each answer was produced."""
import json
import math
import subprocess
import time

from . import answer_scan, sharing, evalspec, metadata, paths, theory as theory_module


def result_path(theory_name, eval_id):
    return paths.RESULTS / theory_name / (eval_id.replace("/", "__") + ".json")


def load_results():
    results = {}
    for path in sorted(paths.RESULTS.glob("*/*.json")):
        if path.name.startswith("_"):
            continue                # notes about a theory (_skeleton.json), not a cell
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


_MANIFESTS = {}


def _manifest_of(name):
    if name not in _MANIFESTS:
        _MANIFESTS[name] = theory_module.load_manifest(name)
    return _MANIFESTS[name]


def _same_answer(score, other_score):
    """Two cells give the same answer: the same chi-squared to one part in 10^4 on the same numbers."""
    try:
        return (score["n"] == other_score["n"] and score["answered"] == other_score["answered"]
                and abs(score["chi2"] - other_score["chi2"]) <= 1e-4 * max(1.0, abs(other_score["chi2"])))
    except (KeyError, TypeError):
        return False


MIN_COUNTED_PER_PACK = 3
ERAS = ["newton", "electric", "einstein", "nuclear", "modern", "untagged"]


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
            # Firm passes on evals added by someone who knew this answer: shown apart wherever passes are counted.
            pack["PASS_selected"] = pack.get("PASS_selected", 0) + (firm and "selected" in cell.get("flags", []))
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
        "built_here": bool(manifest.get("built_here")),
        # What the theory needs that has not been observed directly, and what it says where no eval decides (not scored).
        "invokes": [dict(item) for item in (manifest.get("invokes") or []) if isinstance(item, dict)],
        # None when the manifest has no 'invokes' key: 'not filled in' is not 'needs nothing unseen'.
        "unseen_share": (sum(float(item.get("share_of_cosmic_energy") or 0.0) for item in (manifest.get("invokes") or []) if isinstance(item, dict))
                         if "invokes" in manifest else None),
        "stances": {str(key): value for key, value in (manifest.get("stances") or {}).items()} if isinstance(manifest.get("stances"), dict) else {},
        "description_bits": meta.get("description_bits", 0.0) + fitted_bits_runtime,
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
    # A pack enters the means only when it has at least MIN_COUNTED_PER_PACK counted evals; until then all of it is a
    # preview (shown, moving no total): a few numbers must not carry a whole pack's share of every theory's mean.
    members = {}
    for eval_id in counted:
        members.setdefault(eval_id.split("/")[0], []).append(eval_id)
    preview_packs = sorted(pack for pack, ids in members.items() if len(ids) < MIN_COUNTED_PER_PACK)
    counted = {eval_id for eval_id in counted if eval_id.split("/")[0] not in preview_packs}
    era_of = {eval_id: str(specs[eval_id].get("era") or "untagged") for eval_id in eval_ids}
    available_bits = {}
    for (_, eval_id), cell in results.items():
        score = cell["score"]["all"]
        if score["cases"] and score["available_bits"] > 0:
            available_bits[eval_id] = max(available_bits.get(eval_id, 0.0), score["available_bits"])
    scan_targets = answer_scan.targets()
    manifests = {}
    # 'selected': the eval names the rows whose answer its author knew.  A row that gives the identical answer
    # (borrowed, or a twin) inherits the flag: the same answer was just as known.
    by_eval = {}
    for (theory_name, eval_id), cell in results.items():
        by_eval.setdefault(eval_id, []).append(cell)
    for eval_id in eval_ids:
        chosen = set(specs[eval_id].get("selected_for") or [])
        if not chosen:
            continue
        scored_cells = [cell for cell in by_eval.get(eval_id, []) if cell["score"]["all"]["verdict"] not in ("ABSTAIN", "ERROR")]
        marked = [cell for cell in scored_cells if cell["theory"] in chosen]
        for cell in scored_cells:
            related = {flag.split(":", 1)[1] for flag in cell.get("flags", []) if flag.startswith("borrows:")}
            try:
                entry = (_manifest_of(cell["theory"]).get("observables", {}).get(cell.get("observable"), {}) or {})
            except Exception:
                entry = {}
            for key in ("same_physics_as", "same_law_as"):
                value = entry.get(key)
                related |= set([value] if isinstance(value, str) else (value or []))
            if (cell["theory"] in chosen or related & chosen
                    or any(_same_cells(cell, other) for other in marked)):
                cell["flags"] = sorted(set(cell.get("flags", [])) | {"selected"})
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
        # One relation read in both directions.  A cell answered with a constant withheld (another fragment of the
        # theory reads the measured value that this eval asks for) is paired with every cell of the same theory
        # whose own fragment reads that constant while its eval forbids something the first cell's fragment reads:
        # the W mass from G_F in one module, G_F (the muon lifetime) from the W mass in another.  Both are flagged
        # and neither is an unqualified pass.
        fragments = manifest.get("_fragment_constants", {})
        answered = {eval_id: results[(name, eval_id)] for eval_id in eval_ids if (name, eval_id) in results
                    and results[(name, eval_id)]["score"]["all"]["verdict"] not in ("ABSTAIN", "ERROR")}
        for eval_id, cell in answered.items():
            withheld = set(cell.get("withheld_constants") or [])
            if not withheld:
                continue
            mine = set(fragments.get(cell.get("observable"), []))
            for other_id, other in answered.items():
                if other_id == eval_id:
                    continue
                theirs = set(fragments.get(other.get("observable"), []))
                asked = set(specs[other_id].get("forbidden_constants") or []) | set(specs[other_id].get("scores_constant") or [])
                if withheld & theirs and asked & mine:
                    for pair in (cell, other):
                        pair["flags"] = sorted(set(pair.get("flags", [])) | {"circular-pair"})
        if manifest.get("lookup"):
            # The row says of itself that it is a table of measured values (an engineering code that ships them):
            # every answer it gives is a lookup, whether or not a probe happens to catch it.
            for eval_id in eval_ids:
                cell = results.get((name, eval_id))
                if cell is not None and cell["score"]["all"]["verdict"] not in ("ABSTAIN", "ERROR"):
                    cell["flags"] = sorted(set(cell.get("flags", [])) | {"lookup-like"})
        for eval_id in (manifest.get("changed_after_data") or []):
            # The theory's answer to this eval was changed after its score had been seen (the manifest says so).
            cell = results.get((name, eval_id))
            if cell is not None and cell["score"]["all"]["verdict"] not in ("ABSTAIN", "ERROR"):
                cell["flags"] = sorted(set(cell.get("flags", [])) | {"changed-after-data"})
        summaries.append(theory_summary(name, manifest, results, eval_ids, counted, available_bits))
        if summaries[-1]["metadata"].get("reads_own_text"):
            summaries[-1]["flags"] = sorted(set(summaries[-1]["flags"]) | {"reads-own-text"})
        # The run-time check (harness/skeleton_check.py): asked again with comments and docstrings removed, did any
        # answer change?  Then the prose is part of the calculation and the row is charged for its files whole.
        try:
            skeleton = json.loads((paths.RESULTS / name / "_skeleton.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            skeleton = None
        summaries[-1]["skeleton_check"] = ({"status": skeleton.get("status"), "checked": skeleton.get("checked", 0),
                                            "different": skeleton.get("different", [])} if isinstance(skeleton, dict) else None)
        if isinstance(skeleton, dict) and skeleton.get("different"):
            meta = summaries[-1]["metadata"]
            whole = 8.0 * float(meta.get("gzip_bytes", 0))
            if whole > float(meta.get("own_code_bits", 0.0)):
                summaries[-1]["description_bits"] += whole - float(meta.get("own_code_bits", 0.0))
            summaries[-1]["flags"] = sorted(set(summaries[-1]["flags"]) | {"reads-own-text"})
    pack_names = sorted({eval_id.split("/")[0] for eval_id in counted})
    reference = next((row["theory"] for row in summaries if row["kind"] == "status-quo"), None)
    rank = {"FAIL": 0, "TENSION": 1, "PARTIAL": 2}

    def standing(score):
        if score["verdict"] == "PASS":
            return 3 if score.get("marginal") else 4
        return rank.get(score["verdict"])

    # Flags that qualify a verdict: a "better" with one of these on either side is not an unqualified win.
    qualifiers = {"approximate", "restated", "in-sample", "implied", "lookup-like", "fits-many-numbers", "selected", "carries-answer", "changed-after-data", "circular-pair"}

    def qualified(cell):
        return bool(cell["score"]["all"].get("marginal")) or bool(qualifiers & set(cell.get("flags", [])))


    # Twins: which other named rows give the identical answer on each eval (same chi-squared to one part in 10^4).
    twins = {}
    named = [row["theory"] for row in summaries if not row["theory"].startswith("_")]
    for eval_id in eval_ids:
        scored_here = [(name, results[(name, eval_id)]) for name in named if (name, eval_id) in results]
        scored_here = [(name, cell) for name, cell in scored_here if standing(cell["score"]["all"]) is not None]
        for name, cell in scored_here:
            twins[(name, eval_id)] = [other for other, other_cell in scored_here if other != name and _same_cells(cell, other_cell)]

    def not_its_own(name, eval_id, cell, relation):
        """Why an answer is not counted as the row's own: a list of reasons, empty if it is."""
        if name == reference:
            return []
        reasons = ["= " + reference] if relation == "identical" else []
        manifest = manifests.get(name, {})
        entry = (manifest.get("observables", {}).get(cell.get("observable"), {}) or {})
        declared = entry.get("same_physics_as")
        if declared and relation != "identical":
            reasons.append(f"same calculation as {declared} (declared)")
        for other in ([entry["same_law_as"]] if isinstance(entry.get("same_law_as"), str) else (entry.get("same_law_as") or [])):
            reasons.append(f"the law of {other} up to a constant (declared)")
        if manifest.get("built_here"):
            # A row constructed in this repository is held to the stricter test: an answer identical to a
            # published theory's is that theory's.  Its own lineage is excepted.
            family = set(manifest.get("lineage", [])) | {name}
            for other in twins.get((name, eval_id), []):
                if other != reference and other not in family and not manifests.get(other, {}).get("built_here"):
                    reasons.append("= " + other)
        return reasons

    relations, borrowed_from, own_cells, pass_kinds = {}, {}, {}, {}
    # A fork made here may declare that an answer is another row's physics or law.  The row it was forked from may
    # be kept untouched and declare nothing; where the two give the same answer the declaration holds for the
    # parent too, or the parent would be scored by a looser rule than its own fork.
    declared_by_fork = {}
    for fork_name, fork_manifest in manifests.items():
        if not fork_manifest.get("built_here"):
            continue
        for parent in fork_manifest.get("lineage", []) or []:
            if parent not in FROZEN_PARENTS:
                continue            # only a row kept untouched for its fork; a manifest cannot name any row it likes
            for eval_id in eval_ids:
                fork_cell, parent_cell = results.get((fork_name, eval_id)), results.get((parent, eval_id))
                if not fork_cell or not parent_cell:
                    continue
                entry = (fork_manifest.get("observables", {}).get(fork_cell.get("observable")) or {})
                named = entry.get("same_law_as") or entry.get("same_physics_as")
                if named and standing(fork_cell["score"]["all"]) is not None and standing(parent_cell["score"]["all"]) is not None                         and _same_cells(fork_cell, parent_cell):
                    named = [named] if isinstance(named, str) else list(named)
                    if parent in named:
                        continue    # "the parent's own law" takes nothing from the parent
                    declared_by_fork[(parent, eval_id)] = f"the same answer as its fork {fork_name}, which declares it the physics or law of {', '.join(named)}"
    for row in summaries:
        versus = {"answers": 0, "identical": 0, "better": 0, "better_unqualified": 0, "same": 0, "worse": 0,
                  "differ_firm_pass": 0, "distinct_firm_pass": 0, "reference_silent": 0, "own_stated": 0,
                  "own_code_answers": 0, "own_code_firm_pass": 0, "own_code_firm_unqualified": 0, "own_code_firm_identical": 0,
                  "own_code_firm_selected": 0, "own_code_firm_not_identical": 0}
        sector_states = {}
        distinct = {}
        own_part = {}           # by pack: closeness earned by answers that are the row's own, not a twin, and not failing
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
            elif _same_cells(cell, other):
                relation = "identical"
                # The same answer is as much fitted to the data, restated or approximate as the status quo's is,
                # whether or not the row's manifest says so.
                inherited = {"in-sample", "restated", "approximate"} & set(other.get("flags", []))
                if inherited and row["theory"] != reference:
                    cell["flags"] = sorted(set(cell.get("flags", [])) | inherited)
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
            reasons = not_its_own(row["theory"], eval_id, cell, relation)
            if reasons:
                borrowed_from[(row["theory"], eval_id)] = reasons
            # Absolute, not relative to the status quo: is this answer the work of the row's own code?  Measured from
            # the trace where there is one (more than half of the executed code is the row's own), else from the
            # 'borrows' flag.  A part of the status quo is a carve-out of the status quo's own code; a row built here
            # does not own an answer identical to a published theory's.
            imported = sharing.cell_imported_share(manifests.get(row["theory"], {"directory": "."}), cell)
            lent_flag = any(flag.startswith("borrows:") for flag in cell.get("flags", []))
            # A trace can take ownership away, never grant it: the trace is reported by the row's own process.
            own_code = (not lent_flag) and (imported is None or imported < 0.5)
            if row["kind"] == "status-quo-part" and all(flag in ("borrows:" + str(reference),) for flag in cell.get("flags", []) if flag.startswith("borrows:")):
                own_code = True
            if any(reason.startswith("= ") and reason != "= " + str(reference) for reason in reasons) or (
                    manifests.get(row["theory"], {}).get("built_here") and relation == "identical"):
                own_code = False
            declared_here = (manifests.get(row["theory"], {}).get("observables", {}).get(cell.get("observable"), {}) or {})
            if declared_here.get("same_physics_as") or declared_here.get("same_law_as"):
                own_code = False                                     # another row's calculation or law, by the manifest's own word
            if (row["theory"], eval_id) in declared_by_fork:
                own_code = False
                borrowed_from.setdefault((row["theory"], eval_id), []).append(declared_by_fork[(row["theory"], eval_id)])
            own_cells[(row["theory"], eval_id)] = own_code
            # What a firm pass counts as, one word per cell, so that every number and bar on the page is the same
            # count: 'own' (the row's N), 'known' (known beforehand: the eval was added by someone who knew this
            # answer), 'lookup' (the row is a table, or the scored number stands in its files), 'identical' (the
            # status quo's answer, by a row that is not the status quo or a part of it), 'borrowed', 'constant'
            # (a constant answer that nothing probed).
            counts_as = None
            if firm:
                flags_here = set(cell.get("flags", []))
                if not own_code:
                    counts_as = "borrowed"
                elif relation == "identical" and row["kind"] not in ("status-quo", "status-quo-part"):
                    counts_as = "identical"
                elif flags_here & {"lookup-like", "carries-answer"}:
                    counts_as = "lookup"
                elif "selected" in flags_here:
                    counts_as = "known"
                elif flags_here & {"insensitive", "asserted-null"} or (
                        not (specs[eval_id].get("probes") or {}).get("jitter") and _one_constant(cell)):
                    # The answer is one constant that no change of the question moved (or, on an eval that has
                    # no such probe, the same number for every case).  On a null test that is the right answer, and it is also what a row that says
                    # "nothing happens" to everything answers (fixture _nothing_happens).  Counted apart, for
                    # every row alike, the status quo included.
                    counts_as = "constant"
                else:
                    counts_as = "own"
            pass_kinds[(row["theory"], eval_id)] = counts_as
            if in_count and counts_as:
                versus["passes_" + counts_as] = versus.get("passes_" + counts_as, 0) + 1
                strip = sector_states.setdefault(sharing.sector_of(eval_id), set())
                strip.add(counts_as)
            elif in_count:
                sector_states.setdefault(sharing.sector_of(eval_id), set()).add("answered")
            if in_count and own_code:
                versus["own_code_answers"] += 1
                versus["own_code_firm_identical"] += firm and relation == "identical"
                versus["own_code_firm_pass"] += firm
                versus["own_code_firm_unqualified"] += firm and not qualified(cell)
                versus["own_code_firm_selected"] += firm and "selected" in cell.get("flags", [])
                not_a_twin = relation != "identical" or row["kind"] in ("status-quo", "status-quo-part")
                # A constant that no probe moved is also counted by itself, for every row alike (shown beside the
                # number, not taken out of it): a number assembled in the code passes such a question as well as a
                # derivation does, and nothing in the harness can tell them apart.  The fixture _cheat_small_integers
                # is the demonstration.
                unprobed = bool({"insensitive", "asserted-null"} & set(cell.get("flags", [])))
                versus["own_code_firm_not_identical"] += firm and not_a_twin
                versus["own_code_firm_unprobed"] = versus.get("own_code_firm_unprobed", 0) + (firm and not_a_twin and unprobed)
                if not_a_twin and score["verdict"] in ("PASS", "TENSION"):
                    pack_here = eval_id.split("/")[0]
                    own_part[pack_here] = own_part.get(pack_here, 0.0) + score["matched_bits"]
            is_reference = row["theory"] == reference
            if in_count and not reasons:
                # What the row adds to the status quo, on both panels: a cell of its own, not borrowed, on an eval
                # where the status quo is silent or gets a worse verdict, with no flag that says the answer could
                # not have failed.  (For the status quo itself: everything it answers.)  Differing in the fourth
                # decimal, differing by being wrong, and failing where the status quo is silent are not adding.
                pack = eval_id.split("/")[0]
                lent = any(flag.startswith("borrows:") for flag in cell.get("flags", []))
                flagged = bool(qualifiers & set(cell.get("flags", [])))
                adds = relation in ("better", "reference_silent") and not lent and not flagged
                if is_reference or (adds and score["verdict"] in ("PASS", "TENSION")):
                    distinct[pack] = distinct.get(pack, 0.0) + score["matched_bits"]
                versus["distinct_firm_pass"] += firm and not qualified(cell) and (is_reference or adds)
        row["versus_reference"] = versus
        # The one number of a row, N, and the number beside it, S: firm passes of its own on counted evals that
        # were not known beforehand, and those that were.
        row["N"] = versus.get("passes_own", 0)
        row["S"] = versus.get("passes_known", 0)
        # One word per area of physics: 'own' if the row has a pass of its own there, else 'known', else
        # 'not-own' (only passes that are identical to the status quo's, borrowed or looked up), else 'no-pass'
        # (answers, none passes), else 'out' (no answer).  A unified theory would read 'own' in every area.
        def state(found):
            return ("own" if "own" in found else "known" if "known" in found else
                    "not-own" if found & {"identical", "borrowed", "lookup", "constant"} else "no-pass" if found else "out")
        areas = sorted({sharing.sector_of(eval_id) for eval_id in counted})
        row["sector_strip"] = {area: state(sector_states.get(area, set())) for area in areas}
        row["areas_with_own_pass"] = sum(1 for value in row["sector_strip"].values() if value == "own")
        for pack, entry in row["packs"].items():
            entry["distinct_closeness"] = distinct.get(pack, 0.0) / entry["available"] if entry["available"] > 0 else 0.0
            entry["own_part_matched"] = own_part.get(pack, 0.0)

    # What a row invokes through the theories it borrows from.  A share of the cosmic energy budget that a lender
    # needs (dark matter, dark energy) comes with the lender's cosmology and galaxy cells: a row that shows those
    # cells needs it as much as the lender does, whether or not its own manifest says so.  The row's share is the
    # larger of what it declares and what it inherits (not the sum: the same dark sector is not counted twice).
    by_name = {row["theory"]: row for row in summaries}
    cosmic_lenders = {}
    for (theory, eval_id), cell in results.items():
        if sharing.sector_of(eval_id) == "cosmos" and cell["score"]["all"]["verdict"] not in ("ABSTAIN", "ERROR"):
            for flag in cell.get("flags", []):
                if flag.startswith("borrows:"):
                    cosmic_lenders.setdefault(theory, set()).add(flag.split(":", 1)[1])

    def effective_share(name, seen=()):
        row = by_name.get(name)
        if row is None or name in seen:
            return None, []
        own = row.get("unseen_share_declared", row.get("unseen_share"))
        best, through = own, []
        if row["kind"] == "status-quo-part":
            # A part is a carve-out of the status quo: what it needs is what its own manifest says (general
            # relativity answers a question about wide binaries without Lambda-CDM's dark sector).
            return best, through
        for lender in sorted(cosmic_lenders.get(name, ())):
            share, _ = effective_share(lender, seen + (name,))
            if share is not None and share > 0:
                through.append({"through": lender, "share_of_cosmic_energy": share})
                if best is None or share > best:
                    best = share
        return best, through

    for row in summaries:
        row["unseen_share_declared"] = row.get("unseen_share")
    for row in summaries:
        share, through = effective_share(row["theory"])
        row["invokes_inherited"] = through
        row["unseen_share"] = share

    # For the shares of executed code, an answer is the row's own when its firm pass counts as own, known beforehand
    # or constant, for every row alike; an answer identical to the status quo's is not (its lines are retyped),
    # whether or not the row was built here.  Answers that are not firm passes keep the own-code test.
    kinds_of_row = {row["theory"]: row["kind"] for row in summaries}
    own_for_share = {}
    for key, own_code in own_cells.items():
        kind = pass_kinds.get(key)
        if kind:
            own_for_share[key] = kind in ("own", "known", "constant")
        else:
            own_for_share[key] = bool(own_code) and (relations.get(key) != "identical" or kinds_of_row.get(key[0]) in ("status-quo", "status-quo-part"))
    for row in summaries:
        row["sharing"] = sharing.measure(manifests[row["theory"]], results, counted, own_for_share) if row["theory"] in manifests else None

    def mean_over_packs(row, key):
        values = [max(0.0, row["packs"].get(pack, {}).get(key, 0.0) or 0.0) for pack in pack_names]
        values = [0.0 if math.isnan(value) else value for value in values]
        return sum(values) / len(values) if values else float("nan")

    for row in summaries:
        row["breadth"] = mean_over_packs(row, "closeness")
        row["own_breadth"] = mean_over_packs(row, "own_closeness")
        # Closeness over the answers that are not identical to the status quo's: what the row adds to, or changes in, the status quo.
        row["distinct_breadth"] = mean_over_packs(row, "distinct_closeness")
        row["own_PASS"] = sum(pack["own_PASS"] for pack in row["packs"].values())
        # By sector: half of the packs are gravitation, so a mean over packs weighs gravitation five times.  The mean
        # over sectors (sharing.SECTORS) gives each area of physics one vote.
        sectors = {}
        for pack_name in pack_names:
            pack = row["packs"].get(pack_name)
            if not pack:
                continue
            entry = sectors.setdefault(sharing.SECTORS.get(pack_name, pack_name), {"matched": 0.0, "own_part_matched": 0.0, "available": 0.0, "PASS": 0, "evals": 0, "answered": 0})
            entry["matched"] += max(0.0, pack["matched"])
            entry["own_part_matched"] += max(0.0, pack.get("own_part_matched", 0.0))
            entry.setdefault("pack_closeness", []).append(max(0.0, pack["matched"]) / pack["available"] if pack["available"] > 0 else 0.0)
            entry.setdefault("pack_own_part", []).append(max(0.0, pack.get("own_part_matched", 0.0)) / pack["available"] if pack["available"] > 0 else 0.0)
            entry["available"] += pack["available"]
            entry["PASS"] += pack["PASS"]
            entry["evals"] += pack["evals"]
            entry["answered"] += pack["answered"]
        for entry in sectors.values():
            # A sector's closeness is the mean of its packs' closenesses, not a ratio of pooled bits: pooled, one pack
            # is the whole sector (the nuclear mass table has 17 times the bits of the particle pack, the rotation
            # curves 12 times those of cosmology, the atomic levels 40 times those of the Bell tests).
            entry["closeness"] = sum(entry["pack_closeness"]) / len(entry["pack_closeness"])
            entry["own_part"] = sum(entry["pack_own_part"]) / len(entry["pack_own_part"])
            entry["packs"] = len(entry.pop("pack_closeness"))
            entry.pop("pack_own_part")
        row["sectors"] = sectors
        all_sectors = sorted({sharing.SECTORS.get(pack_name, pack_name) for pack_name in pack_names})
        row["sector_breadth"] = sum(sectors.get(sector, {}).get("closeness", 0.0) for sector in all_sectors) / len(all_sectors) if all_sectors else 0.0
        # The mean over sectors and the part of it that is the row's own: answers by its own code, not identical to the
        # status quo's (for the status quo and its parts: by its own code), not declared another row's physics or law,
        # and passing or in tension.  The page never shows the first without the second.
        row["sector_mean"] = row["sector_breadth"]
        row["sector_mean_own"] = sum(sectors.get(sector, {}).get("own_part", 0.0) for sector in all_sectors) / len(all_sectors) if all_sectors else 0.0
        # The same by age of discovery: which theory passes the measurements of which age.
        eras = {}
        for eval_id in sorted(counted):
            entry = eras.setdefault(era_of[eval_id], {"evals": 0, "answered": 0, "PASS": 0, "matched": 0.0, "available": 0.0})
            entry["evals"] += 1
            cell = results.get((row["theory"], eval_id))
            entry["available"] += available_bits.get(eval_id) or (cell["score"]["all"]["available_bits"] if cell else 0.0)
            if cell and cell["score"]["all"]["verdict"] in ("PASS", "PARTIAL", "TENSION", "FAIL"):
                entry["answered"] += 1
                entry["matched"] += cell["score"]["all"]["matched_bits"]
                entry["PASS"] += cell["score"]["all"]["verdict"] == "PASS" and not cell["score"]["all"].get("marginal")
        for entry in eras.values():
            entry["closeness"] = entry["matched"] / entry["available"] if entry["available"] > 0 else 0.0
        row["eras"] = eras
        row["counted_PASS"] = sum(pack["PASS"] for pack in row["packs"].values())
        row["counted_PASS_selected"] = sum(pack.get("PASS_selected", 0) for pack in row["packs"].values())
    order = {"status-quo": -2, "status-quo-part": -1, "fixture": 2}   # the reference, its parts, every other theory, fixtures
    summaries.sort(key=lambda row: (order.get(row["kind"], 0), -row["breadth"] if not math.isnan(row["breadth"]) else 0))
    board = {"generated": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "commit": _commit(), "packs": pack_names, "reference": reference,
             "evals": [{"id": eval_id, "title": specs[eval_id]["title"], "observable": specs[eval_id]["observable"],
                        "counts": eval_id in counted, "era": era_of[eval_id]} for eval_id in eval_ids],
             "preview_packs": preview_packs, "sectors": sorted({sharing.SECTORS.get(pack_name, pack_name) for pack_name in pack_names}), "eras": [era for era in ERAS if era in set(era_of.values())],
             "theories": summaries,
             "slots": [{"id": eval_id, "title": specs[eval_id]["title"]} for eval_id in slots],
             "cells": {f"{theory}::{eval_id}": {"verdict": cell["score"]["all"]["verdict"],
                                                "marginal": cell["score"]["all"].get("marginal"),
                                                "closeness": cell["score"]["all"]["closeness"],
                                                "chi2_per_dof": cell["score"]["all"]["chi2_per_dof"],
                                                "sigma": cell["score"]["all"]["sigma"],
                                                "n": cell["score"]["all"]["n"],
                                                "holdout": cell["score"].get("holdout"),
                                                "flags": cell.get("flags", []),
                                                "reason": _reason(cell),
                                                "carried": cell.get("carried"),
                                                "withheld_constants": cell.get("withheld_constants"),
                                                "note": _note(manifests.get(theory), cell),
                                                "not_its_own": borrowed_from.get((theory, eval_id)),
                                                "own_code": own_cells.get((theory, eval_id)),
                                                "counts_as": pass_kinds.get((theory, eval_id)),
                                                "versus_reference": relations.get((theory, eval_id)),
                                                "probes": cell.get("probes", {})}
                       for (theory, eval_id), cell in results.items()}}
    board["worked_example"] = worked_example(results)
    paths.SCOREBOARD.mkdir(exist_ok=True)
    (paths.SCOREBOARD / "scoreboard.json").write_text(json.dumps(_strict(board), indent=1, sort_keys=True) + "\n", encoding="utf-8")
    (paths.SCOREBOARD / "SCOREBOARD.md").write_text(render(board, results, specs), encoding="utf-8")
    if record:
        line = {"time": board["generated"], "commit": board["commit"],
                "theories": {row["theory"]: {key: row[key] for key in ("PASS", "PARTIAL", "TENSION", "FAIL", "ABSTAIN", "ERROR", "matched_bits", "knob_bits", "net_bits", "coverage_closeness", "breadth", "own_breadth", "distinct_breadth", "own_PASS", "counted_PASS", "versus_reference")} for row in summaries},
                "evals": len(eval_ids), "counted": len(counted), "packs": len(pack_names)}
        with (paths.SCOREBOARD / "history.jsonl").open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(line, sort_keys=True) + "\n")
    return board


def _one_constant(cell):
    """True if the answers on record are one and the same number for every case, two numbers at least."""
    answers = cell.get("answers")
    if not answers:
        return False
    values = []

    def collect(value):
        if isinstance(value, (int, float)):
            values.append(float(value))
        elif isinstance(value, (list, tuple)):
            for entry in value:
                collect(entry)
        elif isinstance(value, dict):
            for entry in value.values():
                collect(entry)

    collect(answers)
    return len(values) >= 2 and max(values) - min(values) <= 1e-12 * max(1.0, abs(values[0]))


def _note(manifest, cell):
    """What the theory's manifest says about the observable this cell answers, shortened for a tooltip."""
    try:
        text = " ".join(str(((manifest or {}).get("observables", {}).get(cell.get("observable")) or {}).get("note") or "").split())
    except Exception:
        return None
    return (text[:297] + "...") if len(text) > 300 else (text or None)


# Rows kept untouched so that a fork made here can be read against them.  A declaration of the fork (this answer is
# another row's physics or law) holds for the identical cell of such a parent, and of no other row.
FROZEN_PARENTS = {"asymmetric-tensor"}

TWIN_TOLERANCE = 0.1          # in units of the measurement error, on every number of the answer
_SIGMAS = {}


def _case_sigmas(eval_id):
    if eval_id not in _SIGMAS:
        try:
            _SIGMAS[eval_id] = {case["id"]: (case.get("sigma") or {}) for case in evalspec.load(eval_id).cases}
        except Exception:
            _SIGMAS[eval_id] = None
    return _SIGMAS[eval_id]


def _same_cells(cell, other):
    """Are two answers to one eval the same answer?

    Yes if the chi-squared agree to one part in 10^4 (any eval).  On evals small enough for the answers to be on
    record, also if every number of the one is within a tenth of the measurement's error of the other: an answer
    shifted in a late digit is the same answer, for 'identical to the status quo', for twins and for the
    inheritance of 'selected' alike."""
    score, other_score = cell["score"]["all"], other["score"]["all"]
    if score["n"] != other_score["n"] or score["answered"] != other_score["answered"]:
        return False
    if abs(score["chi2"] - other_score["chi2"]) <= 1e-4 * max(1.0, abs(other_score["chi2"])):
        return True
    mine, theirs = cell.get("answers"), other.get("answers")
    if not mine or not theirs or set(mine) != set(theirs):
        return False
    n = max(1, score["n"])
    bound = 2 * TWIN_TOLERANCE * math.sqrt(n * max(score["chi2"], other_score["chi2"], 0.0)) + TWIN_TOLERANCE ** 2 * n
    if abs(score["chi2"] - other_score["chi2"]) > 1.5 * bound + 1e-9:
        return False                                            # cannot be within the tolerance everywhere
    sigmas = _case_sigmas(cell.get("eval"))
    if sigmas is None:
        return False

    def flat(value):
        if isinstance(value, (int, float)):
            return [float(value)]
        if isinstance(value, (list, tuple)):
            return [item for entry in value for item in flat(entry)]
        raise ValueError(value)

    try:
        for case_id, outputs in mine.items():
            errors = sigmas.get(case_id) or {}
            for name, value in (outputs or {}).items():
                a, b, e = flat(value), flat((theirs[case_id] or {})[name]), flat(errors[name])
                if len(a) != len(b) or len(e) not in (1, len(a)):
                    return False
                e = e * len(a) if len(e) == 1 else e
                if any(not (abs(x - y) <= TWIN_TOLERANCE * abs(z)) for x, y, z in zip(a, b, e)):
                    return False
    except (KeyError, TypeError, ValueError):
        return False
    return True


def worked_example(results, eval_id="gravity/mercury-perihelion"):
    """One question with its measurement and every theory's number, for the page to show what a cell is."""
    try:
        evaluation = evalspec.load(eval_id)
        case = evaluation.cases[0]
        output = next(iter(case["targets"]))
        spec = evaluation.spec
        answers = {}
        for (theory, cell_eval), cell in sorted(results.items()):
            if cell_eval != eval_id or theory.startswith("_"):
                continue
            value = ((cell.get("answers") or {}).get(case["id"]) or {}).get(output)
            if isinstance(value, list):
                value = value[0] if value else None
            if isinstance(value, (int, float)):
                answers[theory] = {"value": float(value), "verdict": cell["score"]["all"]["verdict"], "sigma": cell["score"]["all"]["sigma"]}
        target, sigma = case["targets"][output], case["sigma"][output]
        return {"eval": eval_id, "title": spec.get("title"), "question": " ".join(str(spec.get("question", "")).split()),
                "output": output, "unit": (spec.get("outputs", {}).get(output) or {}).get("unit"),
                "measured": float(target[0] if isinstance(target, list) else target),
                "error": float(sigma[0] if isinstance(sigma, list) else sigma), "answers": answers}
    except Exception:
        return None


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
             "how many are **identical** (same χ² to one part in 10⁴), and of those that **differ**, how many get a better, the same or a worse verdict, "
             "and how many of the differing answers are firm passes. An identical cell cannot favour either theory; what an alternative adds is in the cells that differ. (The test is finer than the data: an answer that differs from the status quo's only by a truncation counts as differing, which inflates the *differ* columns for theories that re-derive the classical tests.) "
             "A *better* is **unqualified** only if neither side's verdict is marginal and neither cell is flagged approximate, restated, in-sample, implied, "
             "lookup-like, fits-many-numbers, selected or carries-answer; the number in brackets counts those.", "",
             "**Closeness** is the mean over packs of the share of each measurement's information that the theory reproduces "
             "(an eval the theory does not answer is **out of scope** for it and counts as zero, so a theory that covers one corner of physics cannot score high; borrowed and identical cells are included, so read it after the comparison columns). It is a logarithmic measure on wide priors and "
             "flatters wrong answers: visible-matter Newton scores about 50% on galaxies while passing no galaxy eval, and a law that passes scores about 94%. "
             "Read it as how far off, not as how nearly right. The table is sorted by it only because some order is needed. "
             "**Closeness of the answers that differ** (what the row adds) is the same mean taken only over the row's own answers that pass or are in "
             "tension on evals where the status quo is silent or gets a worse verdict, not borrowed and not flagged in-sample, restated, "
             "implied, approximate, selected or carries-answer. Differing in the fourth decimal or by being wrong is not adding, "
             "and a row that borrows or re-derives the status quo everywhere scores zero there. "
             "An answer also does not count there if its manifest declares it the same calculation as the status quo's at lower order, or, "
             "for a row constructed in this repository (`built_here`), if it is identical to the answer of a published theory outside its own lineage.", "",
             "**Firm passes** are strict verdicts that do not change if the eval's errors are taken 10% smaller or larger (marginal ones are listed per pack). "
             "**Within its own ±** counts further evals where a theory fails strictly but is consistent within the uncertainty it states for its own truncated calculation.", "",
             "| theory | kind | answers | identical to status quo | differ: better (unqualified) / same / worse | firm passes among those that differ | status quo silent | "
             "closeness | closeness the row adds | firm passes | within its own ± | " + " | ".join(board["packs"]) + " |",
             "|---|---|---|---|---|---|---|---|---|---|---|" + "---|" * len(board["packs"])]
    for row in shown:
        cells = []
        for pack in board["packs"]:
            entry = row["packs"].get(pack)
            if not entry or entry["answered"] == 0:
                cells.append("out of scope")
                continue
            marginal = f", {entry['marginal']} marginal" if entry.get("marginal") else ""
            cells.append(f"{_pct(entry['closeness'])} ({entry['PASS']}/{entry['evals']} pass{marginal})")
        versus = row["versus_reference"]
        is_reference = row["theory"] == board["reference"]
        differing = versus["better"] + versus["same"] + versus["worse"]
        compare = ["–", "–", "–", "–"] if is_reference else [
            str(versus["identical"]), f"{versus['better']} ({versus['better_unqualified']}) / {versus['same']} / {versus['worse']}",
            f"{versus['differ_firm_pass']} of {differing}", str(versus["reference_silent"])]
        lines.append(f"| `{row['theory']}` | {row['kind']} | {versus['answers']} | " + " | ".join(compare)
                     + f" | **{_pct(row['breadth'])}** | {'–' if is_reference else _pct(row['distinct_breadth'])} | {row['counted_PASS']} | {versus['own_stated']} | " + " | ".join(cells) + " |")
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
    lines.append("| eval | " + " | ".join(f"`{name}`" for name in names) + " |")
    lines.append("|---|" + "---|" * len(names))
    for entry in board["evals"]:
        cells = []
        for name in names:
            result = results.get((name, entry["id"]))
            cells.append(cell_text(result) if result else "not run")
        lines.append(f"| [{entry['id']}](../evals/{entry['id']}/) | " + " | ".join(cells) + " |")
    lines += ["", "Cell: verdict, closeness, χ² per degree of freedom, flags. Verdict rules are per eval (see its `eval.yaml`). "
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
