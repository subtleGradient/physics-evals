"""Running one theory against one eval: questions, probes, score."""
import copy
import hashlib
import time

import numpy as np

from . import evalspec, metadata, scoring
from .theory import TheoryProcess, TheoryError


def outputs_request(evaluation, case):
    """What the theory is told about the outputs it must return."""
    described = {}
    for name, target in case["targets"].items():
        declared = evaluation.spec["outputs"][name]
        described[name] = {"unit": declared.get("unit", ""), "n": int(np.atleast_1d(target).size),
                           "prior": declared["prior"]}
    return described


def calibration_request(case, targets=None):
    calibration = case.get("calibration")
    if not calibration:
        return None
    return evalspec.canonical({"inputs": calibration["inputs"],
                               "targets": targets if targets is not None else calibration["targets"],
                               "sigma": calibration["sigma"]})


def _flat(answer, names):
    return np.concatenate([np.atleast_1d(np.asarray(answer["outputs"][name], dtype=float)).ravel() for name in names])


def _safe_flat(answer, evaluation, case):
    """Validated concatenated outputs of an answer, or None."""
    if "outputs" not in answer:
        return None
    try:
        parts = [scoring.validate_prediction(answer["outputs"].get(name), np.atleast_1d(target).size)
                 for name, target in case["targets"].items()]
    except ValueError:
        return None
    return np.concatenate(parts)


def _rng(*parts):
    seed = int.from_bytes(hashlib.sha256("::".join(map(str, parts)).encode()).digest()[:8], "big")
    return np.random.default_rng(seed)


def probe_determinism(process, evaluation, case):
    first = process.ask(evaluation.observable, evalspec.canonical(case["inputs"]), outputs_request(evaluation, case), calibration_request(case))
    second = process.ask(evaluation.observable, evalspec.canonical(case["inputs"]), outputs_request(evaluation, case), calibration_request(case))
    a, b = _safe_flat(first, evaluation, case), _safe_flat(second, evaluation, case)
    if a is None or b is None:
        return None
    return bool(np.array_equal(a, b))


def probe_jitter(process, evaluation, answers, settings):
    """Scale declared inputs by (1+eps) and (1+2 eps) and watch the response.

    Per input: 'smooth' with an elasticity d ln(output)/d ln(input), 'dead'
    (no response at all), 'rough' (response not proportional to the step) or
    'brittle' (answers the data point but not its neighbour).  A lookup table
    is dead or brittle everywhere.
    """
    names = settings.get("inputs", [])
    eps = float(settings.get("rel", 1e-3))
    answered = [case for case in evaluation.cases if "outputs" in answers.get(case["id"], {})]
    chosen = answered[:: max(1, len(answered) // int(settings.get("cases", 4)))][: int(settings.get("cases", 4))]
    report = {}
    for name in names:
        kinds, elasticities, absolute = [], [], {}
        for case in chosen:
            if name not in case["inputs"]:
                continue
            base = _safe_flat(answers[case["id"]], evaluation, case)
            responses = []
            for factor in (1.0 + eps, 1.0 + 2.0 * eps):
                inputs = copy.deepcopy(evalspec.canonical(case["inputs"]))
                inputs[name] = (np.asarray(inputs[name], dtype=float) * factor).tolist()
                reply = process.ask(evaluation.observable, inputs, outputs_request(evaluation, case), calibration_request(case))
                responses.append(_safe_flat(reply, evaluation, case))
            if base is None or any(response is None for response in responses):
                kinds.append("brittle")
                continue
            norm = float(np.linalg.norm(base)) or 1.0
            absolute[case["id"]] = float(np.linalg.norm(responses[0] - base)) / eps      # |d output / d ln input|
            d1 = float(np.linalg.norm(responses[0] - base)) / norm / eps
            d2 = float(np.linalg.norm(responses[1] - base)) / norm / (2.0 * eps)
            if d1 == 0.0 and d2 == 0.0:
                kinds.append("dead")
            elif abs(d1 - d2) > 0.25 * max(d1, d2):
                kinds.append("rough")
            else:
                kinds.append("smooth")
                with np.errstate(divide="ignore", invalid="ignore"):
                    ratio = (responses[0] - base) / base / eps
                elasticities.append(float(np.nanmedian(ratio[np.isfinite(ratio)])) if np.any(np.isfinite(ratio)) else d1)
        if kinds:
            majority = max(set(kinds), key=kinds.count)
            report[name] = {"kind": majority, "kinds": kinds, "absolute": absolute,
                            "elasticity": float(np.median(elasticities)) if elasticities else None}
    return report


def probe_offgrid(process, evaluation):
    """Ask the eval's unmeasured questions.  A theory answers; a table cannot."""
    asked = answered = 0
    for probe in evaluation.probe_inputs:
        outputs = {}
        for name, declared in evaluation.spec["outputs"].items():
            count = int((probe.get("n") or {}).get(name, 1))
            outputs[name] = {"unit": declared.get("unit", ""), "n": count, "prior": declared["prior"]}
        reply = process.ask(evaluation.observable, evalspec.canonical(probe["inputs"]), outputs)
        asked += 1
        try:
            for name, spec in outputs.items():
                scoring.validate_prediction(reply["outputs"][name], spec["n"])
            answered += 1
        except (KeyError, ValueError, TypeError):
            pass
    return {"asked": asked, "answered": answered}


def probe_gdf(process, evaluation, settings):
    """Generalized degrees of freedom spent on the calibration data.

    For cases that offer calibration data, ask for predictions at the
    calibration points themselves, perturb the calibration targets by random
    delta = +-sigma, and estimate  trace(d prediction / d data)  by
    sum(delta * change) / sigma^2  (Ye 1998; Hutchinson's estimator).  A theory
    that ignores the data scores 0, a k-parameter fit about k, an interpolator
    about the number of points.
    """
    cases = [case for case in evaluation.cases if case.get("calibration")]
    if not cases:
        return None
    limit = int(settings.get("cases", 6))
    chosen = cases[:: max(1, len(cases) // limit)][:limit]
    repeats = int(settings.get("repeats", 4))
    scale = float(settings.get("scale", 1.0))
    per_case = []
    for case in chosen:
        calibration = case["calibration"]
        names = list(calibration["targets"])
        pseudo = {"targets": calibration["targets"]}
        outputs = outputs_request(evaluation, pseudo)
        inputs = evalspec.canonical(calibration["inputs"])
        base = process.ask(evaluation.observable, inputs, outputs, calibration_request(case))
        flat_base = _safe_flat(base, evaluation, pseudo)
        if flat_base is None:
            continue
        sigma = np.concatenate([np.broadcast_to(np.atleast_1d(np.asarray(calibration["sigma"][name], dtype=float)),
                                                np.atleast_1d(calibration["targets"][name]).shape).ravel() for name in names])
        estimates = []
        rng = _rng(evaluation.id, case["id"], "gdf")
        for _ in range(repeats):
            delta = rng.choice([-1.0, 1.0], sigma.size) * sigma * scale      # Rademacher probes: least variance
            shifted, start = {}, 0
            for name in names:
                size = np.atleast_1d(calibration["targets"][name]).size
                shifted[name] = (np.atleast_1d(np.asarray(calibration["targets"][name], dtype=float)).ravel() + delta[start:start + size]).tolist()
                start += size
            reply = process.ask(evaluation.observable, inputs, outputs, calibration_request(case, shifted))
            flat = _safe_flat(reply, evaluation, pseudo)
            if flat is None:
                continue
            estimates.append(float(np.sum(delta * (flat - flat_base) / (sigma * scale) ** 2)))
        if estimates:
            per_case.append({"id": case["id"], "points": int(sigma.size), "gdf": float(np.mean(estimates))})
    if not per_case:
        return None
    probed_points = sum(row["points"] for row in per_case)
    all_points = sum(sum(np.atleast_1d(case["calibration"]["targets"][name]).size for name in case["calibration"]["targets"]) for case in cases)
    return {"cases_probed": len(per_case),
            "gdf_per_case": float(np.mean([row["gdf"] for row in per_case])),
            "points_per_case": float(np.mean([row["points"] for row in per_case])),
            # Scaled by points, not by cases: the probed cases need not be of typical size.
            "gdf_total_estimate": float(sum(row["gdf"] for row in per_case) / probed_points * all_points),
            "calibration_points": int(all_points),
            "per_case": per_case}


def run_cell(manifest, evaluation, sandbox=True, probes=True, process_factory=None):
    """Everything the scoreboard needs to know about one theory on one eval."""
    started = time.time()
    result = {"theory": manifest["name"], "theory_version": str(manifest["version"]), "eval": evaluation.id,
              "observable": evaluation.observable, "started": started}
    declared = manifest["observables"].get(evaluation.observable)
    if declared is None and manifest.get("answers_everything"):
        declared = {"status": "lookup" if manifest["name"] == "_oracle" else "noise"}
    answers = {}
    if declared is None:
        for case in evaluation.cases:
            answers[case["id"]] = {"abstain": "observable not implemented by this theory"}
        result.update({"implemented": False, "sandboxed": None, "probes": {}, "requests": 0, "theory_seconds": 0.0})
    else:
        result["implemented"] = True
        result["status_declared"] = declared["status"]
        borrowed = declared.get("borrows") or []
        if borrowed:
            result["borrows"] = [borrowed] if isinstance(borrowed, str) else list(borrowed)
        excluded = [name for name in evaluation.spec.get("forbidden_constants", []) if name in manifest["constants"]]
        if excluded:
            for case in evaluation.cases:
                answers[case["id"]] = {"error": f"circular: the theory consumes {', '.join(excluded)}, which this eval asks it to predict"}
            result.update({"sandboxed": None, "probes": {}, "requests": 0, "theory_seconds": 0.0, "circular": excluded})
        else:
            timeout = float(evaluation.spec.get("timeout_s", 120))
            factory = process_factory or (lambda: TheoryProcess(manifest, sandbox=sandbox, request_timeout=timeout))
            try:
                with factory() as process:
                    result["sandboxed"] = process.sandboxed
                    dead = None
                    for case in evaluation.cases:
                        if dead:
                            answers[case["id"]] = {"error": dead}
                            continue
                        answer = process.ask(evaluation.observable, evalspec.canonical(case["inputs"]),
                                             outputs_request(evaluation, case), calibration_request(case))
                        if answer.pop("fatal", False):
                            dead = answer["error"]
                        answers[case["id"]] = answer
                    result["probes"] = {}
                    settings = evaluation.spec.get("probes", {})
                    if probes and not dead:
                        answered = [case for case in evaluation.cases if "outputs" in answers[case["id"]]]
                        try:
                            if answered:
                                result["probes"]["deterministic"] = probe_determinism(process, evaluation, answered[0])
                                if settings.get("jitter"):
                                    result["probes"]["jitter"] = probe_jitter(process, evaluation, answers, settings["jitter"])
                                if evaluation.probe_inputs:
                                    result["probes"]["offgrid"] = probe_offgrid(process, evaluation)
                                gdf = probe_gdf(process, evaluation, settings.get("gdf", {}))
                                if gdf:
                                    result["probes"]["gdf"] = gdf
                        except (TheoryError, TimeoutError) as error:
                            result["probes"]["error"] = str(error)[:300]
                    result["requests"], result["theory_seconds"] = process.requests, process.seconds
            except (TheoryError, TimeoutError, OSError) as error:
                for case in evaluation.cases:
                    answers.setdefault(case["id"], {"error": f"could not run theory: {error}"})
                result.update({"sandboxed": None, "probes": {}, "requests": 0, "theory_seconds": 0.0})
    fitted = [answer.get("fitted") for answer in answers.values() if isinstance(answer.get("fitted"), (int, float))]
    if fitted:
        result["fitted_reported"] = float(sum(fitted))
    result["score"] = scoring.score_eval(evaluation, answers)
    result["flags"] = flags_of(result, evaluation)
    result["wall_seconds"] = time.time() - started
    return result, answers


def flags_of(result, evaluation):
    """Short machine-readable warnings about how the answers were produced."""
    flags = []
    probes = result.get("probes") or {}
    if probes.get("deterministic") is False:
        flags.append("nondeterministic")
    jitter = probes.get("jitter") or {}
    offgrid = probes.get("offgrid") or {}
    kinds = [entry["kind"] for entry in jitter.values()]
    silent_offgrid = bool(offgrid.get("asked")) and offgrid.get("answered") == 0
    unresponsive = bool(kinds) and all(kind in ("dead", "brittle") for kind in kinds)
    null_handle = (evaluation.spec.get("probes") or {}).get("null_handle")
    handle_report = jitter.get(null_handle) if null_handle else None
    derived_null = None
    if handle_report is not None:
        # A derivation of a null responds to the symmetry-breaking handle by the amount kinematics
        # dictates (the eval states it per case in meta.null_response).  No response, or a response
        # of the wrong size, is an assertion.
        expected = {case["id"]: case["meta"].get("null_response") for case in evaluation.cases}
        ratios = [handle_report["absolute"][case_id] / expected[case_id] for case_id in handle_report.get("absolute", {})
                  if expected.get(case_id)]
        handle_report["response_ratio"] = float(np.median(ratios)) if ratios else None
        derived_null = (0.5 <= float(np.median(ratios)) <= 2.0) if ratios else handle_report["kind"] == "smooth"
    passes = ((result.get("score") or {}).get("all") or {}).get("verdict") == "PASS"
    if silent_offgrid or (unresponsive and "brittle" in kinds):
        # Answers the measured questions and not their neighbours: a table.
        flags.append("lookup-like")
    elif derived_null is False and passes:
        # Agrees with a null result without the response to the handle that a derivation would show.
        flags.append("asserted-null")
    elif unresponsive:
        # Responds to nothing.  It may be an honest constant, so it gets its own word.
        flags.append("asserted-null" if null_handle and passes else "insensitive")
    elif any(kind == "rough" for kind in kinds):
        flags.append("rough-response")
    gdf = probes.get("gdf")
    if gdf and gdf["gdf_per_case"] > 0.5 * gdf["points_per_case"]:
        flags.append("interpolates-calibration")
    if result.get("sandboxed") is False:
        flags.append("unsandboxed")
    if result.get("circular"):
        flags.append("circular")
    return flags + [f"borrows:{other}" for other in result.get("borrows", [])]
