"""Shared by the parameter fits under theories/*/derivations/: a theory's own cosmology module,
called as the harness calls it, scored with the harness's own chi2.

One rule for every theory of the pack, so that no theory fails an eval because of where its
numbers were fitted:

    the free cosmological parameters of a theory are fitted jointly to every COUNTED cosmology
    eval that the theory answers (all of each: the evals are single cases and have no in-eval
    holdout).  The uncounted evals (other compilations, unreduced forms) are then the
    out-of-sample checks, with the caveat that they share objects with the counted ones.

    Rounding: a fitted value is written with the fewest decimals for which the chi2 of the fit
    rises by less than 0.1 in total.

Not imported by any theory: theories cannot read this directory.
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "sdk" / "python")]

import pe_theory  # noqa: E402
from harness import constants, evalspec, scoring  # noqa: E402
from harness import theory as theory_module  # noqa: E402

ROUNDING_TOLERANCE = 0.1


class _Context:
    def __init__(self, known, parameters, outputs):
        self.constants, self.parameters, self.outputs, self.calibration = known, parameters, outputs, None


class TheoryUnderFit:
    """One theory's cosmology module with its declared constants and parameters (one per process)."""

    def __init__(self, name):
        manifest = theory_module.load_manifest(name)
        self.name = name
        self.constants = constants.select(manifest["constants"])
        self.parameters = {entry["name"]: entry["value"] for entry in manifest["parameters"] if "value" in entry}
        path = Path(manifest["directory"]) / "modules" / "cosmology.py"
        spec = importlib.util.spec_from_file_location(f"fit_{name.replace('-', '_')}_cosmology", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.observables = set(pe_theory._REGISTRY)

    def chi2(self, evaluation, **overrides):
        """(chi2, degrees of freedom) on the dev split, or None if the theory does not answer."""
        if evaluation.observable not in self.observables:
            return None
        values = dict(self.parameters, **{key: float(value) for key, value in overrides.items()})
        total, freedom = 0.0, 0
        for case in evaluation.cases:
            if case["split"] != "dev":
                continue
            try:
                result = pe_theory._REGISTRY[evaluation.observable](case["inputs"], _Context(self.constants, values, case["targets"]))
            except pe_theory.Abstain:
                return None
            outputs = result[0] if isinstance(result, tuple) else result
            for name, target in case["targets"].items():
                target = np.atleast_1d(np.asarray(target, dtype=float))
                block = scoring.score_block(target, scoring.case_covariance(case, name, target), outputs[name],
                                            evaluation.spec["outputs"][name]["prior"],
                                            free_offset=bool(case.get("free_offset", {}).get(name)))
                total += block["chi2"]
                freedom += block["n"] - block["nuisance"]
        return total, freedom


def cosmology_evals(skip=("cosmology/planck2018-primordial",)):
    """{eval id: Eval} for the pack, and the subset of ids that count."""
    loaded, counted = {}, []
    for eval_id in evalspec.discover():
        if not eval_id.startswith("cosmology/") or eval_id in skip:
            continue
        try:
            loaded[eval_id] = evalspec.load(eval_id)
        except evalspec.DataMissing as reason:
            print(f"skipped {eval_id}: {reason}")
            continue
        if loaded[eval_id].spec.get("counts", True):
            counted.append(eval_id)
    return loaded, counted


def fewest_decimals(value, rise, tolerance):
    """value rounded to the fewest decimals for which rise(rounded) stays below tolerance."""
    for places in range(0, 10):
        rounded = round(float(value), places)
        if rise(rounded) < tolerance:
            return rounded
    return float(value)


def depends_on(theory, evaluation, values, shifted):
    """Does the chi2 of this eval change noticeably (by 0.01 and by a thousandth of itself) when the
    fitted numbers move to 'shifted'?"""
    here, there = theory.chi2(evaluation, **values), theory.chi2(evaluation, **shifted)
    return here is not None and abs(here[0] - there[0]) > max(1e-2, 1e-3 * abs(here[0]))


def report(theory, loaded, fitted_on, shifted, **values):
    """chi2 of every eval at the declared values; 'shifted' is another parameter point, used to tell
    which evals the fitted numbers actually enter."""
    print("\nchi2 of every cosmology eval at the declared values:")
    for eval_id, evaluation in loaded.items():
        score = theory.chi2(evaluation, **values)
        if score is None:
            print(f"  {eval_id:38s} not answered")
            continue
        if not depends_on(theory, evaluation, values, shifted):
            role = "no fitted number enters" + ("" if evaluation.spec.get("counts", True) else " (uncounted)")
        elif eval_id in fitted_on:
            role = "fitted on this"
        else:
            role = "out of sample (uncounted)"
        print(f"  {eval_id:38s} chi2 = {score[0]:9.2f}  dof = {score[1]:5d}   {role}")
