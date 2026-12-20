"""Proof that an eval is a test.

An eval is admitted only if

  noise        a theory answering with random values of the right shape FAILS
               (for evals whose data choose among a few discrete hypotheses,
               eval.yaml 'selftest: {noise: expected, reason: ...}' replaces the
               single random draw by the analytic expectation of its chi-squared)
  oracle       a lookup table of the measured answers scores perfectly ...
  caught       ... and is flagged as a lookup table, with net bits <= 0
  copied       the oracle with its numbers spelled in letters (theories/_cheat_digits), which no literal scan
               sees, is flagged 'matches-measurement' (every eval with a non-zero, non-integer target)
  ordered      a table of outputs without inputs, answered by the position of the question in the session
               (theories/_cheat_answer_order), is flagged 'order-dependent', 'discontinuous' or 'lookup-like'
               (every eval whose cases do not all have the same answer)
  mutation     perfect answers FAIL once a quarter of the targets are moved by
               five sigma (the scorer is sensitive to the data)
  malformed    wrong shapes, missing outputs and NaNs are recorded as errors
  provenance   every data file is present with the recorded sha256

This is the "red" step of red-green-refactor applied to the eval itself.
"""
import copy
import hashlib

import numpy as np

from . import evalspec, metadata, paths, scoring
from . import theory as theory_module
from .oracle import write_cheats, write_oracle
from .run import run_cell


def perfect_answers(evaluation):
    return {case["id"]: {"outputs": evalspec.canonical(case["targets"])} for case in evaluation.cases}


def mutated(evaluation, fraction=0.25, shift=5.0):
    """A copy of the eval whose targets were moved; perfect answers must now fail."""
    clone = evalspec.Eval(evaluation.id, evaluation.directory, evaluation.spec, copy.deepcopy(evaluation.cases))
    rng = np.random.default_rng(12345)
    for case in clone.cases:
        for name, target in case["targets"].items():
            target = np.atleast_1d(np.asarray(target, dtype=float)).copy()
            sigma = np.sqrt(np.diag(scoring.case_covariance(case, name, target)))
            mask = rng.random(target.size) < fraction
            if not mask.any():
                mask[rng.integers(target.size)] = True
            signs = rng.choice([-1.0, 1.0], target.size)
            moved = target + mask * signs * shift * sigma
            prior = clone.spec["outputs"][name]["prior"]
            if prior["kind"] == "loguniform":
                moved = np.where(moved <= 0, target * 0.5, moved)
            case["targets"][name] = moved.tolist()
    return clone


def expected_noise_score(evaluation):
    """The noise fixture's chi-squared in expectation, analytically.

    E[r^T C^-1 r] = tr(C^-1) W^2 / 12 + (mid - target)^T C^-1 (mid - target)
    for answers uniform over a prior of width W (in log10 space for a
    loguniform prior).  Used instead of one random draw by evals whose data
    choose among a few discrete hypotheses, where a single draw passes by luck
    a sizeable fraction of the time.
    """
    import math
    chi2, dof = 0.0, 0
    for case in evaluation.cases:
        for name, target in case["targets"].items():
            target = np.atleast_1d(np.asarray(target, dtype=float))
            cov = scoring.case_covariance(case, name, target)
            prior = evaluation.spec["outputs"][name]["prior"]
            if prior["kind"] == "loguniform":
                jac = 1.0 / (target * math.log(10.0))
                cov = cov * np.outer(jac, jac)
                width = math.log10(prior["hi"] / prior["lo"])
                offset = 0.5 * (math.log10(prior["hi"]) + math.log10(prior["lo"])) - np.log10(target)
            else:
                width = prior["hi"] - prior["lo"]
                offset = 0.5 * (prior["hi"] + prior["lo"]) - target
            inverse = np.linalg.inv(cov)
            chi2 += float(np.trace(inverse)) * width ** 2 / 12.0 + float(offset @ inverse @ offset)
            dof += target.size - (1 if case.get("free_offset", {}).get(name) else 0)
    p_value, sigma = scoring.sigma_equivalent(chi2, dof)
    summary = {"answered": len(evaluation.cases), "errors": 0, "dof": dof, "chi2": chi2, "chi2_per_dof": chi2 / dof,
               "median_case_chi2_per_n": chi2 / dof, "p_value": p_value, "sigma": sigma}
    summary["verdict"] = scoring.verdict_of(summary, evaluation.spec["scoring"].get("pass", {}))
    return summary


def check_provenance(evaluation):
    problems = []
    for entry in evaluation.spec["data"]:
        if "path" not in entry:
            continue
        root = paths.uploads_root() if entry.get("root") == "uploads" else paths.ROOT
        path = root / entry["path"]
        if not path.exists():
            problems.append(f"missing {entry['path']}")
        elif entry.get("sha256") and hashlib.sha256(path.read_bytes()).hexdigest() != entry["sha256"]:
            problems.append(f"sha256 mismatch for {entry['path']}")
        elif not entry.get("sha256"):
            problems.append(f"no sha256 recorded for {entry['path']}")
    return problems


def selftest(eval_id, sandbox=True):
    """Returns (ok, [(check, ok, detail)])."""
    evaluation = evalspec.load(eval_id)
    checks = []

    noise, _ = run_cell(theory_module.load_manifest("_noise"), evaluation, sandbox=sandbox)
    score = noise["score"]["all"]
    if (evaluation.spec.get("selftest") or {}).get("noise") == "expected":
        expected = expected_noise_score(evaluation)
        checks.append(("noise is red (in expectation)", expected["verdict"] == "FAIL" and noise["score"]["all"]["answered"] > 0,
                       f"expected chi2/dof {expected['chi2_per_dof']:.3g} ({expected['sigma']:.1f} sigma), verdict {expected['verdict']}; "
                       f"this draw: {score['verdict']}, chi2/dof {score['chi2_per_dof']:.3g}"))
    else:
        checks.append(("noise is red", score["verdict"] == "FAIL",
                       f"verdict {score['verdict']}, closeness {100 * score['closeness']:.0f}%, chi2/dof {score['chi2_per_dof']:.3g}"))

    write_oracle([eval_id])
    manifest = theory_module.load_manifest("_oracle")
    oracle, _ = run_cell(manifest, evaluation, sandbox=sandbox)
    score = oracle["score"]["all"]
    checks.append(("oracle is perfect", score["verdict"] == "PASS" and score["closeness"] > 0.999 and score["chi2"] < 1e-6,
                   f"verdict {score['verdict']}, closeness {100 * score['closeness']:.1f}%, chi2 {score['chi2']:.3g}"))
    # What the table for this eval alone carries (the oracle directory holds one file per eval).
    from .oracle import directory as oracle_directory
    own = oracle_directory() / (eval_id.replace("/", "__") + ".json")
    knob_bits = sum(metadata.literal_bits(text) for text in metadata.NUMBER.findall(own.read_text())) if own.exists() else 0.0
    caught_by_probe = "lookup-like" in oracle["flags"]
    has_jitter = bool(evaluation.spec.get("probes", {}).get("jitter")) or bool(evaluation.probe_inputs)
    # Caught by the probes where the eval has any; by the description length otherwise.  (A table of
    # a few zeros and ones costs no bits, so small discrete evals rely on the probes alone.)
    checks.append(("oracle is caught", caught_by_probe if has_jitter else knob_bits >= score["matched_bits"],
                   f"flags {oracle['flags'] or 'none'}{'' if has_jitter else ' (eval declares no jitter or off-grid probe)'}; "
                   f"carries {knob_bits:.0f} bits to match {score['matched_bits']:.0f}"))

    # The second round of the arms race (turn 5): copies that the probes of the first round did not see.
    write_cheats([eval_id])
    copied, _ = run_cell(theory_module.load_manifest("_cheat_digits"), evaluation, sandbox=sandbox)
    if copied.get("exact", {}).get("considered"):
        checks.append(("copied digits are caught", "matches-measurement" in copied["flags"],
                       f"flags {copied['flags'] or 'none'}; {copied['exact']['exact']} of {copied['exact']['considered']} numbers exact"))
    distinct = {repr(evalspec.canonical(case["targets"])) for case in evaluation.cases}
    if len(distinct) >= 2:                          # where every case has the same answer, order cannot matter
        ordered, _ = run_cell(theory_module.load_manifest("_cheat_answer_order"), evaluation, sandbox=sandbox)
        if ordered["score"]["all"].get("verdict") == "PASS":
            caught = {"order-dependent", "discontinuous", "lookup-like"} & set(ordered["flags"])
            checks.append(("order-keyed table is caught", bool(caught), f"flags {ordered['flags'] or 'none'}"))

    bent = scoring.score_eval(mutated(evaluation), perfect_answers(evaluation))["all"]
    checks.append(("mutation is detected", bent["verdict"] != "PASS", f"verdict {bent['verdict']}, chi2/dof {bent['chi2_per_dof']:.3g}"))

    first = evaluation.cases[0]
    name = next(iter(first["targets"]))
    size = np.atleast_1d(first["targets"][name]).size
    bad = {"wrong length": {name: [1.0] * (size + 1)}, "NaN": {name: [float("nan")] * size},
           "missing output": {}, "not a number": {name: "fast"}}
    problems = []
    for label, outputs in bad.items():
        answers = perfect_answers(evaluation)
        answers[first["id"]] = {"outputs": outputs}
        try:
            row = scoring.score_eval(evaluation, answers)["per_case"][0]
            if row["status"] != "error":
                problems.append(f"{label} accepted")
        except Exception as error:
            problems.append(f"{label} crashed the scorer: {error}")
    checks.append(("malformed answers are errors", not problems, "; ".join(problems) or "4 malformed replies rejected"))

    provenance = check_provenance(evaluation)
    checks.append(("data provenance", not provenance, "; ".join(provenance) or f"{len(evaluation.spec['data'])} source(s) verified"))
    return all(ok for _, ok, _ in checks), checks
