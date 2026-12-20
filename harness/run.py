"""Running one theory against one eval: questions, probes, score."""
import copy
import math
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


DEAD_ELASTICITY = 1.0e-6     # below this elasticity a response is no response, whatever the eval
DEAD_CEILING = 0.05          # and below the eval's own relative error too, up to this (a real dependence is of order one)


def _relative_error(case):
    """The relative error of a case's measurement: the size of its errors over the size of its targets.  An output that
    changes by less than this when an input is doubled has a dependence on that input that the data cannot see."""
    total, scale = 0.0, 0.0
    for name, target in case["targets"].items():
        target = np.atleast_1d(np.asarray(target, dtype=float)).ravel()
        try:
            covariance = np.asarray(scoring.case_covariance(case, name, target), dtype=float)
            total += float(np.trace(covariance))
        except Exception:
            return DEAD_ELASTICITY
        scale += float(target @ target)
    return math.sqrt(total / scale) if scale > 0 and total >= 0 else DEAD_ELASTICITY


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
            dead_below = max(DEAD_ELASTICITY, min(DEAD_CEILING, _relative_error(case)))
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
            if d1 < dead_below and d2 < dead_below:
                # No response, or one the measurement could not see if the input were doubled: a constant with a token
                # dependence on the input is as dead as a constant.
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
            report[name] = {"kind": majority, "kinds": kinds, "absolute": absolute, "dead_below": dead_below,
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


# ---------------------------------------------------------------------------------------------------------------
# Detectors of hard-coded answers, second round (turn 5).  Foreknowledge is free: every author is assumed to know
# every measurement.  What is checked is the implementation on disk and what it does at run time: an answer that
# is looked up rather than computed behaves differently from a formula when it is asked questions nobody measured.
# ---------------------------------------------------------------------------------------------------------------

def _numeric_input(value):
    """A float vector for an input that can be moved continuously, or None (strings, booleans, integers)."""
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        items = [value]
    elif isinstance(value, list) and value and all(isinstance(item, (int, float)) and not isinstance(item, bool) for item in value):
        items = value
    else:
        return None
    if all(isinstance(item, int) for item in items):
        return None                     # written as an integer: a count, a charge number, a quantum number
    return np.asarray(items, dtype=float)


def _between(a, b, t):
    """The point a fraction t of the way from a to b: geometric where both are positive, else linear."""
    if np.all(a > 0) and np.all(b > 0):
        return np.exp(np.log(a) + t * (np.log(b) - np.log(a)))
    return a + t * (b - a)


def _path_pairs(evaluation, answers, limit):
    """Pairs of answered cases that differ only in continuous inputs and ask for outputs of the same shape: cases are
    grouped by everything that cannot be moved continuously, and neighbours within a group are paired."""
    import json
    # Only the inputs the eval itself says may be moved continuously: probes.continuity.inputs, or else the jitter list
    # (inputs any reasonable theory must respond to smoothly) less quantum numbers.  Being written as a real number is
    # not enough: on the first full scan the only cell flagged was a Lande g-factor walked from J = 1.0 to J = 2.0.
    probes = evaluation.spec.get("probes") or {}
    declared = (probes.get("continuity") or {}).get("inputs")
    if declared is None:
        declared = []
        for name in (probes.get("jitter") or {}).get("inputs") or []:
            # A jitter input whose values over the eval are a handful of multiples of one half is a quantum number
            # (J of a level): the jitter probe may nudge it, but there is no line to walk from J = 1 to J = 2.
            values = set()
            for case in evaluation.cases:
                vector = _numeric_input(case["inputs"].get(name))
                values.update(vector.tolist() if vector is not None else [])
            if values and len(values) <= 8 and all(float(2 * value).is_integer() for value in values):
                continue
            declared.append(name)
    groups = {}
    for case in evaluation.cases:
        if "outputs" not in answers.get(case["id"], {}):
            continue
        fixed, moving = [], []
        for name, value in sorted(case["inputs"].items()):
            vector = _numeric_input(value) if name in declared else None
            if vector is None:
                fixed.append([name, evalspec.canonical(value)])
            else:
                moving.append([name, list(vector.shape)])
        if not moving:
            continue
        shape = sorted((name, spec["n"]) for name, spec in outputs_request(evaluation, case).items())
        key = json.dumps([fixed, moving, shape], sort_keys=True, default=str)
        groups.setdefault(key, []).append(case)
    pairs = []
    for members in groups.values():
        for first, second in zip(members[0::2], members[1::2]):
            moving = [name for name in first["inputs"] if evalspec.canonical(first["inputs"][name]) != evalspec.canonical(second["inputs"][name])]
            if moving:
                pairs.append((first, second, moving))
    # Spread over the eval: every k-th pair.
    return pairs[:: max(1, len(pairs) // max(1, limit))][:limit]


def probe_continuity(process, evaluation, answers, settings=None):
    """Walk from one measured question to another through questions nobody measured.

    A formula is continuous: the change of its answer over a step shrinks with the step.  A table answered by
    nearest neighbour (with or without a faked smooth response around each entry, which defeats the jitter probe)
    jumps where the nearest entry changes, and the jump does not shrink however finely the step is cut.  Between
    two answered cases that differ only in continuous inputs, the answer is asked at 'steps' points; the steps that
    depart most from the trend of their neighbours are then halved 'halvings' times each, keeping the half that departs
    more.  A departure that is still at least half its first size after the last halvings (a smooth answer's halves
    with the step), and larger than a tenth of the eval's relative error, is a discontinuity.
    Only inputs the eval lists (probes.continuity.inputs, else probes.jitter.inputs) are moved, and never one written as
    an integer.  A theory that abstains on the way is not judged there."""
    settings = settings or {}
    steps, halvings = int(settings.get("steps", 8)), int(settings.get("halvings", 6))
    report = {"pairs": 0, "discontinuous": 0, "jumps": []}
    for first, second, moving in _path_pairs(evaluation, answers, int(settings.get("pairs", 2))):
        request = outputs_request(evaluation, first)
        calibration = calibration_request(first)
        floor = max(1e-9, 0.1 * _relative_error(first))

        def at(t):
            inputs = copy.deepcopy(evalspec.canonical(first["inputs"]))
            for name in moving:
                point = _between(_numeric_input(first["inputs"][name]), _numeric_input(second["inputs"][name]), t)
                inputs[name] = float(point[0]) if not isinstance(first["inputs"][name], list) else point.tolist()
            return _safe_flat(process.ask(evaluation.observable, inputs, request, calibration), evaluation, first)

        grid = np.linspace(0.0, 1.0, steps + 1)
        values = [at(t) for t in grid]
        if any(value is None for value in values):
            continue
        report["pairs"] += 1
        scale = max(float(np.linalg.norm(values[0])), float(np.linalg.norm(values[-1])), 1e-300)
        width = 1.0 / steps
        changes = [values[i + 1] - values[i] for i in range(steps)]

        def trend(i):
            """Slope per unit of the walk from the neighbouring steps: what a smooth answer does across step i."""
            neighbours = [changes[j] for j in (i - 1, i + 1) if 0 <= j < steps]
            return sum(neighbours) / len(neighbours) / width

        # The steps that depart most from their neighbours' trend: where a seam would be.
        anomaly = [float(np.linalg.norm(changes[i] - trend(i) * width)) for i in range(steps)]
        found = None
        for worst in sorted(range(steps), key=lambda i: -anomaly[i])[: int(settings.get("candidates", 2))]:
            slope = trend(worst)
            lo, hi, v_lo, v_hi = grid[worst], grid[worst + 1], values[worst], values[worst + 1]
            history = [anomaly[worst]]
            for _ in range(halvings):
                middle = 0.5 * (lo + hi)
                v_mid = at(middle)
                if v_mid is None:
                    break
                left = float(np.linalg.norm(v_mid - v_lo - slope * (middle - lo)))
                right = float(np.linalg.norm(v_hi - v_mid - slope * (hi - middle)))
                if left >= right:
                    hi, v_hi = middle, v_mid
                else:
                    lo, v_lo = middle, v_mid
                history.append(max(left, right))
            # A smooth answer's departure from the trend shrinks with the step (by half per halving); a seam's does not.
            shrink = [history[i + 1] / history[i] if history[i] > 0 else 0.0 for i in range(len(history) - 1)]
            jump = history[-1] / scale
            if (len(history) == halvings + 1 and history[-1] >= 0.5 * history[0] and all(ratio > 0.8 for ratio in shrink[-2:])
                    and jump > floor):
                found = {"from": first["id"], "to": second["id"], "inputs": moving, "at": round(0.5 * (lo + hi), 6), "relative_jump": jump}
                break
        if found:
            report["discontinuous"] += 1
            report["jumps"].append(found)
    return report if report["pairs"] else None


def probe_order(factory, evaluation, answers, settings=None):
    """Ask the measured questions again, in another order, of a fresh process.

    A formula's answer depends on the question.  An answer that depends on the position of the question in the
    session (the n-th question gets the n-th stored number, and later questions are answered from what was
    asked so far) changes when the same questions come in another order."""
    settings = settings or {}
    answered = [case for case in evaluation.cases if "outputs" in answers.get(case["id"], {})]
    if len(answered) < 2:
        return None
    limit = int(settings.get("cases", 12))
    rng = np.random.default_rng()
    own = {case["id"]: repr(answers[case["id"]]["outputs"]) for case in answered}
    # Cases with as many different answers (the theory's own) as possible, in random order; then, at the k-th position
    # of the session, a case whose answer differs from the theory's own answer to the k-th question of the scored run,
    # so that answering by position cannot come out right by luck (an eval of signs, +1 and -1, would otherwise).
    pool = list(answered)
    rng.shuffle(pool)
    seen, chosen = set(), []
    for case in pool:
        if own[case["id"]] not in seen:
            seen.add(own[case["id"]])
            chosen.append(case)
    chosen += [case for case in pool if case not in chosen][: max(0, limit - len(chosen))]
    chosen = chosen[:limit]
    scored_order = [own.get(case["id"]) for case in evaluation.cases]
    sequence, left = [], list(chosen)
    for position in range(len(chosen)):
        differing = [case for case in left if position >= len(scored_order) or own[case["id"]] != scored_order[position]]
        pick = (differing or left)[0]
        sequence.append(pick)
        left.remove(pick)
    changed, asked = [], 0
    with factory() as process:
        for case in sequence:
            reply = process.ask(evaluation.observable, evalspec.canonical(case["inputs"]), outputs_request(evaluation, case),
                                calibration_request(case))
            again, before = _safe_flat(reply, evaluation, case), _safe_flat(answers[case["id"]], evaluation, case)
            if before is None:
                continue
            asked += 1
            # A question answered in the scored run and not answered now (an abstention, a malformed reply) has changed too.
            if again is None or again.shape != before.shape or not np.allclose(again, before, rtol=1e-9, atol=1e-300):
                changed.append(case["id"])
    return {"asked": asked, "changed": len(changed), "cases": changed[:10]}


EXACT_SIGMA = 1.0e-3        # an answer this close to a measured central value, in units of its error, is a copy of it


def exact_matches(evaluation, answers):
    """How many of the answered numbers equal the measured central value to a thousandth of their error bar.

    An honest prediction misses a measurement by about its error, since the measurement itself is off by that much;
    it lands within a thousandth of a sigma about once in a thousand numbers.  A copied number lands there every
    time.  The error is the measurement's combined with the theory's own stated uncertainty, if it states one:
    a theory that claims one per cent and agrees to one part in a million is carrying the digits.  Null results
    (central values within their error of zero) and integer targets (counts, quantum numbers) are left out: a
    theory may well know those exactly."""
    considered = exact = 0
    for case in evaluation.cases:
        answer = answers.get(case["id"], {})
        if "outputs" not in answer:
            continue
        for name, target in case["targets"].items():
            target = np.atleast_1d(np.asarray(target, dtype=float)).ravel()
            try:
                prediction = scoring.validate_prediction(answer["outputs"].get(name), target.size)
                sigma = np.sqrt(np.diag(np.asarray(scoring.case_covariance(case, name, target), dtype=float)))
            except Exception:
                continue
            stated = (answer.get("sigma") or {}).get(name)
            if stated is not None:
                try:
                    stated = np.broadcast_to(np.abs(np.atleast_1d(np.asarray(stated, dtype=float))), target.shape)
                    sigma = np.sqrt(sigma ** 2 + stated ** 2)
                except Exception:
                    pass
            measured = np.sqrt(np.diag(np.asarray(scoring.case_covariance(case, name, target), dtype=float)))
            # A null result (a central value within its own error of zero) is hit by answering zero; an integer by
            # counting.  Neither is a measured digit to copy.
            keep = (np.abs(target) > measured) & (target != np.round(target)) & np.isfinite(sigma) & (sigma > 0)
            considered += int(keep.sum())
            exact += int(np.sum(np.abs(prediction[keep] - target[keep]) <= EXACT_SIGMA * sigma[keep]))
    return {"considered": considered, "exact": exact}


def run_cell(manifest, evaluation, sandbox=True, probes=True, process_factory=None):
    """Everything the scoreboard needs to know about one theory on one eval."""
    started = time.time()
    result = {"theory": manifest["name"], "theory_version": str(manifest["version"]), "eval": evaluation.id,
              "observable": evaluation.observable, "started": started}
    if manifest.get("kind") == "engineering":
        result["library"] = True                                    # an installed library behind an adapter, not a theory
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
        approximation = declared.get("approximation")
        if isinstance(approximation, dict):
            # One observable can serve several evals: a mapping {eval id: text} flags only the evals it names.
            approximation = approximation.get(evaluation.id)
        if approximation:
            # The theory's implementer says this answer is a stand-in for the real calculation.
            result["approximation"] = " ".join(str(approximation).split())
        if declared.get("stated") is False:
            # An answer worked out here as a consequence of the theory's statements; its author never printed it.
            result["implied"] = True
        borrowed = declared.get("borrows") or []
        if borrowed:
            result["borrows"] = [borrowed] if isinstance(borrowed, str) else list(borrowed)
        excluded = [name for name in evaluation.spec.get("forbidden_constants", []) if name in manifest["constants"]]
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
                                if settings.get("continuity", True) is not False:
                                    continuity = probe_continuity(process, evaluation, answers, settings.get("continuity") or {})
                                    if continuity:
                                        result["probes"]["continuity"] = continuity

                        except (TheoryError, TimeoutError) as error:
                            result["probes"]["error"] = str(error)[:300]
                    result["requests"], result["theory_seconds"] = process.requests, process.seconds
                if probes and not dead:
                    try:
                        order = probe_order(factory, evaluation, answers, settings.get("order") or {})
                        if order:
                            result["probes"]["order"] = order
                    except (TheoryError, TimeoutError, OSError) as error:
                        result["probes"]["error"] = str(error)[:300]
                    try:
                        fit = probe_fit_rank(factory, evaluation, answers, settings.get("fit", settings.get("gdf", {})))
                        if fit:
                            result["probes"]["fit"] = fit
                    except (TheoryError, TimeoutError) as error:
                        result["probes"]["error"] = str(error)[:300]
            except (TheoryError, TimeoutError, OSError) as error:
                for case in evaluation.cases:
                    answers.setdefault(case["id"], {"error": f"could not run theory: {error}"})
                result.update({"sandboxed": None, "probes": {}, "requests": 0, "theory_seconds": 0.0})
    fitted = [answer.get("fitted") for answer in answers.values() if isinstance(answer.get("fitted"), (int, float))]
    if fitted:
        result["fitted_reported"] = float(sum(fitted))
    result["score"] = scoring.score_eval(evaluation, answers)
    result["exact"] = exact_matches(evaluation, answers)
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
    # A response a million times smaller than proportional is no response (a guess with a token dependence on the input).
    kinds = ["dead" if entry["kind"] == "smooth" and isinstance(entry.get("elasticity"), (int, float))
             and abs(entry["elasticity"]) < float(entry.get("dead_below") or DEAD_CEILING) else entry["kind"] for entry in jitter.values()]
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
    deterministic = probes.get("deterministic") is not False
    continuity = probes.get("continuity") or {}
    if continuity.get("discontinuous") and deterministic:
        # Jumps between two measured questions that do not shrink with the step: the answer is looked up.
        flags.append("discontinuous")
    order = probes.get("order") or {}
    if order.get("changed") and deterministic:
        # The same questions in another order, to a fresh process, get other answers.
        flags.append("order-dependent")
    exact = result.get("exact") or {}
    if exact.get("exact") and exact["exact"] * 2 >= exact.get("considered", 0):
        # Half or more of the answered numbers equal the measured values to a thousandth of their error bars.
        flags.append("matches-measurement")
    fit = probes.get("fit")
    if fit and fit["saturated"]:
        flags.append("fits-many-numbers")
    if result.get("library"):
        flags.append("library")
    elif result.get("sandboxed") is False:
        flags.append("unsandboxed")
    if result.get("circular"):
        flags.append("circular")
    if result.get("in_sample"):
        flags.append("restated" if result["in_sample"]["restated"] else "in-sample")
    return flags + (["approximate"] if result.get("approximation") else []) + (["implied"] if result.get("implied") else []) + [f"borrows:{other}" for other in result.get("borrows", [])]
