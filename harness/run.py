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
    # The step is drawn afresh each run, so that a probe cannot be recognised by its size.
    eps = float(settings.get("rel", 1e-3)) * float(np.random.default_rng().uniform(0.5, 1.5))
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
        wanted = probe.get("n") or {}
        for name, declared in evaluation.spec["outputs"].items():
            if wanted and name not in wanted:
                continue                     # a probe that names its outputs asks for those only
            count = int(wanted.get(name, 1))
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


def probe_fit_rank(factory, evaluation, answers, settings):
    """How many numbers per case does a theory draw from the calibration data it is offered?

    For cases that offer calibration data, the scored question is asked again
    with the calibration targets moved by random +-sigma/4, each time of a
    FRESH process for which this is the first and only question: the theory
    cannot tell the probe from a scored question, and cannot remember what it
    saw before.  The changes of the scored outputs, in units of their errors,
    form a matrix with one row per repeat; its numerical rank is the number of
    independent combinations of the data that the prediction depends on.  A
    theory that ignores the data scores 0, a k-parameter fit k, a rule such as
    "the curve stays at its last measured value" 1.  The count saturates at
    the number of repeats.
    """
    cases = [case for case in evaluation.cases if case.get("calibration") and "outputs" in answers.get(case["id"], {})]
    if not cases:
        return None
    limit = int(settings.get("cases", 6))
    chosen = cases[:: max(1, len(cases) // limit)][:limit]
    repeats = int(settings.get("repeats", 5))
    scale = float(settings.get("scale", 0.25))
    per_case = []
    for case in chosen:
        calibration = case["calibration"]
        names = list(calibration["targets"])
        base = _safe_flat(answers[case["id"]], evaluation, case)
        if base is None:
            continue
        sigma = np.concatenate([np.broadcast_to(np.atleast_1d(np.asarray(calibration["sigma"][name], dtype=float)),
                                                np.atleast_1d(calibration["targets"][name]).shape).ravel() for name in names])
        scored_sigma = np.concatenate([np.sqrt(np.diag(scoring.case_covariance(case, name, np.atleast_1d(np.asarray(target, dtype=float)))))
                                       for name, target in case["targets"].items()])
        rng = np.random.default_rng()                # unpredictable on purpose
        rows = []
        for _ in range(repeats):
            delta = rng.choice([-1.0, 1.0], sigma.size) * sigma * scale
            shifted, start = {}, 0
            for name in names:
                size = np.atleast_1d(calibration["targets"][name]).size
                shifted[name] = (np.atleast_1d(np.asarray(calibration["targets"][name], dtype=float)).ravel() + delta[start:start + size]).tolist()
                start += size
            try:
                with factory() as process:
                    reply = process.ask(evaluation.observable, evalspec.canonical(case["inputs"]),
                                        outputs_request(evaluation, case), calibration_request(case, shifted))
            except (TheoryError, TimeoutError, OSError):
                continue
            flat = _safe_flat(reply, evaluation, case)
            if flat is not None:
                rows.append((flat - base) / scored_sigma)
        if len(rows) < 2:
            continue
        singular = np.linalg.svd(np.array(rows), compute_uv=False)
        # A response below a millionth of the error bar is numerical noise; components below 2% of
        # the largest are the curvature of a nonlinear fit, not further parameters.
        rank = int(np.sum((singular > 1e-6 * np.sqrt(len(base))) & (singular > 0.02 * singular[0]))) if singular.size else 0
        per_case.append({"id": case["id"], "rank": rank, "repeats": len(rows), "saturated": rank >= len(rows),
                         "points": int(sigma.size)})
    if not per_case:
        return None
    mean_rank = float(np.mean([row["rank"] for row in per_case]))
    return {"cases_probed": len(per_case), "rank_per_case": mean_rank,
            "saturated": any(row["saturated"] for row in per_case),
            "points_per_case": float(np.mean([row["points"] for row in per_case])),
            "fitted_total_estimate": mean_rank * len([case for case in evaluation.cases if case.get("calibration")]),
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
        if manifest.get("libraries"):
            # An off-the-shelf code the row runs as it ships (manifest key 'libraries'): named on every cell it answers.
            result["libraries"] = [str(item.get("name")) if isinstance(item, dict) else str(item) for item in manifest["libraries"]]
        # One observable can be computed for one system and carried for another (the electron's anomaly is
        # computed, the muon's is typed from the literature piece by piece): 'status_by_eval' states the status
        # of the answer to a named eval where it differs from the observable's.
        by_eval = declared.get("status_by_eval") or {}
        result["status_declared"] = str(by_eval.get(evaluation.id, declared["status"]))
        if declared.get("approximation"):
            # The theory's implementer says this answer is a stand-in for the real calculation.
            result["approximation"] = " ".join(str(declared["approximation"]).split())
        if declared.get("stated") is False:
            # An answer worked out here as a consequence of the theory's statements; its author never printed it.
            result["implied"] = True
        borrowed = declared.get("borrows") or []
        if borrowed:
            result["borrows"] = [borrowed] if isinstance(borrowed, str) else list(borrowed)
        forbidden = evaluation.spec.get("forbidden_constants", [])
        if "_base_constants" in manifest:
            own = set(manifest["_base_constants"]) | set(manifest.get("_fragment_constants", {}).get(evaluation.observable, []))
        else:
            own = set(manifest["constants"])
        excluded = [name for name in forbidden if name in own]
        # A forbidden constant that only another fragment of the theory declares is withheld for this eval.
        withheld = [name for name in forbidden if name in manifest["constants"] and name not in own]
        if withheld:
            manifest = dict(manifest, constants=[name for name in manifest["constants"] if name not in withheld])
            result["withheld_constants"] = withheld
        if excluded:
            for case in evaluation.cases:
                # Not an error of the theory: a quantity it takes as an input is one it does not predict.
                answers[case["id"]] = {"abstain": f"out of scope: {', '.join(excluded)} is an input of this theory (a measured constant it consumes), "
                                                  "which this eval asks it to predict"}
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

                        except (TheoryError, TimeoutError) as error:
                            result["probes"]["error"] = str(error)[:300]
                    result["requests"], result["theory_seconds"] = process.requests, process.seconds
                if probes and not dead:
                    try:
                        trace = probe_trace(factory, evaluation, answers)
                        if trace:
                            result["probes"]["trace"] = trace
                    except (TheoryError, TimeoutError, OSError) as error:
                        result["probes"]["trace_error"] = str(error)[:200]
                if probes and not dead:
                    try:
                        fit = probe_fit_rank(factory, evaluation, answers, settings.get("fit", settings.get("gdf", {})))
                        if fit:
                            result["probes"]["fit"] = fit
                    except (TheoryError, TimeoutError) as error:
                        result["probes"]["error"] = str(error)[:300]
            except (TheoryError, TimeoutError, OSError) as error:
                missing = isinstance(error, TheoryError) and "is not installed" in str(error)
                for case in evaluation.cases:
                    if missing:
                        # An off-the-shelf code that this machine does not have: not an error of the row.
                        answers.setdefault(case["id"], {"abstain": "not run on this machine: " + str(error).split(":")[0].strip()
                                                        + "; how to install it is in docs/ENGINEERING_CODES.md"})
                    else:
                        answers.setdefault(case["id"], {"error": f"could not run theory: {error}"})
                result.update({"sandboxed": None, "probes": {}, "requests": 0, "theory_seconds": 0.0})
    fitted = [answer.get("fitted") for answer in answers.values() if isinstance(answer.get("fitted"), (int, float))]
    if fitted:
        result["fitted_reported"] = float(sum(fitted))
    result["score"] = scoring.score_eval(evaluation, answers)
    # In-sample answers: parameters of the theory whose 'fitted_on' names this eval.  With as many
    # fitted numbers as data the answer is a restatement and cannot fail; so is an observable whose
    # manifest entry says it restates the eval.
    fitted_here = [parameter["name"] for parameter in manifest.get("parameters", [])
                   if parameter.get("status") == "fitted" and any(evaluation.id in str(item) for item in _as_list(parameter.get("fitted_on")))]
    if declared is not None and result["score"]["all"]["answered"]:
        restates = evaluation.id in _as_list((declared or {}).get("restates"))
        if fitted_here or restates:
            result["in_sample"] = {"parameters": fitted_here,
                                   "restated": bool(restates or len(fitted_here) >= max(1, result["score"]["all"]["n"]))}
            if result["in_sample"]["restated"] and result["score"]["all"]["verdict"] == "PASS":
                result["score"]["all"].setdefault("marginal", []).append("restated: as many numbers fitted to this eval as it has data")
    result["flags"] = flags_of(result, evaluation)
    result["wall_seconds"] = time.time() - started
    return result, answers


def probe_trace(factory, evaluation, answers):
    """Which lines of the theory's code run for this eval: the first question of a fresh process, traced.

    A fresh process, because a repeated question skips everything a theory has memoised.  The traced answer must
    equal the scored answer to the same question, or the trace is dropped: a theory that answers differently when
    watched is not described by what it shows."""
    answered = [case for case in evaluation.cases if "outputs" in answers.get(case["id"], {})]
    if not answered:
        return None
    case = answered[0]
    with factory() as process:
        try:
            traced = process.ask(evaluation.observable, evalspec.canonical(case["inputs"]),
                                 outputs_request(evaluation, case), calibration_request(case), trace=True)
        except TypeError:                                           # a stand-in process that knows nothing of traces
            return None
    if not isinstance(traced.get("trace"), dict) or "outputs" not in traced:
        return None
    try:
        reference = _safe_flat(answers[case["id"]], evaluation, case)
        watched = _safe_flat(traced, evaluation, case)
        same = reference is not None and watched is not None and np.allclose(watched, reference, rtol=1e-9, atol=0.0, equal_nan=True)
    except Exception:
        same = False
    return traced["trace"] if same else None


def _as_list(value):
    return [] if value is None else value if isinstance(value, (list, tuple)) else [value]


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
    elif unresponsive and derived_null is not True:
        # Responds to nothing.  It may be an honest constant, so it gets its own word.
        flags.append("asserted-null" if null_handle and passes else "insensitive")
    elif any(kind == "rough" for kind in kinds):
        flags.append("rough-response")
    fit = probes.get("fit")
    if fit and fit["saturated"]:
        flags.append("fits-many-numbers")
    if result.get("sandboxed") is False:
        flags.append("unsandboxed")
    if result.get("circular"):
        flags.append("circular")
    if result.get("in_sample"):
        flags.append("restated" if result["in_sample"]["restated"] else "in-sample")
    return flags + (["approximate"] if result.get("approximation") else []) + (["implied"] if result.get("implied") else []) + [f"borrows:{other}" for other in result.get("borrows", [])] + [f"library:{name}" for name in result.get("libraries", [])]
