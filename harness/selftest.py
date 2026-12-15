"""Proof that an eval is a test.

An eval is admitted only if

  noise        a theory answering with random values of the right shape FAILS
  oracle       a lookup table of the measured answers scores perfectly ...
  caught       ... and is flagged as a lookup table, with net bits <= 0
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
from .oracle import write_oracle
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
    checks.append(("noise is red", score["verdict"] == "FAIL",
                   f"verdict {score['verdict']}, closeness {100 * score['closeness']:.0f}%, chi2/dof {score['chi2_per_dof']:.3g}"))

    write_oracle([eval_id], merge=True)
    manifest = theory_module.load_manifest("_oracle")
    oracle, _ = run_cell(manifest, evaluation, sandbox=sandbox)
    score = oracle["score"]["all"]
    checks.append(("oracle is perfect", score["verdict"] == "PASS" and score["closeness"] > 0.999 and score["chi2"] < 1e-6,
                   f"verdict {score['verdict']}, closeness {100 * score['closeness']:.1f}%, chi2 {score['chi2']:.3g}"))
    knob_bits = metadata.analyse(manifest)["knob_bits"]
    caught_by_probe = "lookup-like" in oracle["flags"]
    has_jitter = bool(evaluation.spec.get("probes", {}).get("jitter")) or bool(evaluation.probe_inputs)
    checks.append(("oracle is caught", (caught_by_probe or not has_jitter) and knob_bits >= score["matched_bits"],
                   f"flags {oracle['flags'] or 'none'}{'' if has_jitter else ' (eval declares no jitter or off-grid probe)'}; "
                   f"carries {knob_bits:.0f} bits to match {score['matched_bits']:.0f}"))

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
