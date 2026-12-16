"""Scoring: how close, and how much tension.

Two questions are asked of every prediction, and they are kept apart.

closeness   How much of the information in the measurement does the prediction
            reproduce, beyond what a random guess would?  Per datum, relative
            to an ignorance prior of width W declared by the eval:

                available = log2(W / sigma)            bits the measurement carries
                matched   = clip(log2(W / |residual|), 0, available)
                floor     = expected 'matched' of a value drawn from the prior

            gained = matched - floor, and
            closeness = sum(gained) / sum(available - floor).
            Noise scores about 0, the data themselves score 1, and a confident
            miss scores below 0.  It is graded: a theory that is right to 1% on
            a quantity measured to 1e-9 gets partial credit, and improving it
            to 0.1% shows as progress.  It is a progress bar, not a verdict.

tension     Is the prediction excluded at the precision of the data?
            chi-squared with the eval's covariance, its p-value, and the
            equivalent number of Gaussian sigmas.  This verdict is strict: it
            takes the prediction as exact.

stated      A theory may return its own 1-sigma uncertainty.  The verdict is
            then computed a second time with that uncertainty added
            ("stated"), together with the share of the measurement's bits that
            the stated uncertainty declines to predict ("vagueness").  A theory
            that is excluded strictly but consistent within a small stated
            uncertainty is an honest approximation; one that is consistent
            only with a large vagueness has said nothing.

A loguniform prior means the comparison is made in log10 space.
"""
import math

import numpy as np
from scipy import stats

ABSTAIN, ERROR = "ABSTAIN", "ERROR"
SCORED = ("PASS", "PARTIAL", "TENSION", "FAIL")      # verdicts of a theory that answered at least one case


def _vector(value):
    return np.atleast_1d(np.asarray(value, dtype=float)).ravel()


def case_covariance(case, name, target):
    """Full covariance of one output block of a case."""
    n = target.size
    if name in case.get("cov", {}):
        cov = np.array(case["cov"][name], dtype=float)
    else:
        sigma = np.broadcast_to(_vector(case["sigma"][name]), (n,))
        cov = np.diag(sigma ** 2)
    fraction = case.get("corr_frac", {}).get(name)
    if fraction is not None:
        u = np.broadcast_to(_vector(fraction), (n,)) * target
        cov = cov + np.outer(u, u)
    return cov


def validate_prediction(value, n):
    """The prediction as a float vector of length n, or raise ValueError."""
    try:
        vector = _vector(value)
    except (TypeError, ValueError) as error:
        raise ValueError(f"not numeric: {error}") from None
    if vector.size != n:
        raise ValueError(f"expected {n} value(s), got {vector.size}")
    if not np.all(np.isfinite(vector)):
        raise ValueError("non-finite value(s)")
    return vector


def score_block(target, cov, prediction, prior, theory_sigma=None, free_offset=False):
    """Score one output block.  Returns a dict of plain numbers and arrays."""
    target, prediction = _vector(target), _vector(prediction)
    n = target.size
    cov = np.array(cov, dtype=float)
    log_space = prior["kind"] == "loguniform"
    if log_space:
        if np.any(prediction <= 0) or np.any(target <= 0):
            # Wrong sign where the quantity is positive by definition: nothing matched.
            bad = prediction <= 0
            prediction = np.where(bad, prior["lo"] * 1e-30, prediction)
        jac = 1.0 / (target * math.log(10.0))
        cov = cov * np.outer(jac, jac)
        if theory_sigma is not None:
            theory_sigma = _vector(theory_sigma) / (np.abs(prediction) * math.log(10.0))
        residual = np.log10(prediction) - np.log10(target)
        width = math.log10(prior["hi"] / prior["lo"])
    else:
        residual = prediction - target
        width = float(prior["hi"] - prior["lo"])
    strict_cov = cov
    if theory_sigma is not None:
        cov = cov + np.diag(np.broadcast_to(_vector(theory_sigma), (n,)) ** 2)

    def profiled(matrix):
        if not free_offset:
            return residual, 0.0
        # Profile an additive constant: the generalized-least-squares mean of the residual.
        ones = np.ones(n)
        solved = np.linalg.solve(matrix, np.column_stack([residual, ones]))
        shift = float(ones @ solved[:, 0]) / float(ones @ solved[:, 1])
        return residual - shift, shift

    strict_residual, offset = profiled(strict_cov)
    chi2_strict = float(strict_residual @ np.linalg.solve(strict_cov, strict_residual))
    if theory_sigma is not None:
        stated_residual, _ = profiled(cov)
        chi2_stated = float(stated_residual @ np.linalg.solve(cov, stated_residual))
    else:
        chi2_stated = chi2_strict
    residual = strict_residual
    nuisance = 1 if free_offset else 0
    sigma_total = np.sqrt(np.diag(strict_cov))
    available = np.maximum(0.0, np.log2(width / sigma_total))
    with np.errstate(divide="ignore"):
        raw = np.where(residual == 0, np.inf, np.log2(width / np.abs(residual)))
    matched = np.clip(raw, 0.0, available)
    position = (np.log10(target) - math.log10(prior["lo"])) if log_space else (target - prior["lo"])
    floor = noise_floor(position, width, sigma_total)
    # Bits of the measurement that the theory's own stated uncertainty declines to predict.
    vague = float(np.sum(np.minimum(available, np.log2(np.sqrt(np.diag(cov)) / sigma_total)))) if theory_sigma is not None else 0.0
    return {"n": n, "nuisance": nuisance, "chi2": chi2_strict, "chi2_stated": chi2_stated, "offset": offset,
            "available_bits": float((available - floor).sum()), "matched_bits": float((matched - floor).sum()),
            "vague_bits": vague, "states_sigma": theory_sigma is not None,
            "z": (residual / sigma_total).tolist(), "log_space": log_space}


def noise_floor(position, width, sigma):
    """Expected matched bits of a guess drawn uniformly from the prior.

    position: distance of the target from the lower edge of the prior (same
    space as the residual).  With a = position, b = width - a:
        E = [a log2(W/a) + b log2(W/b)] / W + 1/ln 2 - 2 sigma / (W ln 2)
    where the last term is the clip at the measurement precision.
    """
    a = np.clip(position, 1e-12 * width, width * (1 - 1e-12))
    b = width - a
    expected = (a * np.log2(width / a) + b * np.log2(width / b)) / width + (1.0 - 2.0 * sigma / width) / math.log(2.0)
    return np.clip(expected, 0.0, np.maximum(0.0, np.log2(width / sigma)))


def median_interval(values, draws=400):
    """Central 68% bootstrap interval of the median over cases (fixed seed): how firmly a
    median-over-cases verdict sits on one side of its band edge."""
    if len(values) < 5:
        return None
    rng = np.random.default_rng(20261215)
    values = np.asarray(values, dtype=float)
    medians = np.median(values[rng.integers(0, values.size, (draws, values.size))], axis=1)
    return [float(np.quantile(medians, 0.16)), float(np.quantile(medians, 0.84))]


def sigma_equivalent(chi2, dof):
    """(p-value, two-sided Gaussian sigma) of a chi-squared; stable for tiny p."""
    if dof <= 0:
        return float("nan"), float("nan")
    log_p = float(stats.chi2.logsf(chi2, dof))
    if not math.isfinite(log_p):
        # logsf underflowed: leading term of the upper incomplete gamma function.
        log_p = -chi2 / 2.0 + (dof / 2.0 - 1.0) * math.log(chi2 / 2.0) - math.lgamma(dof / 2.0)
    p = math.exp(log_p) if log_p > -700 else 0.0
    if log_p > -700:
        sigma = float(stats.norm.isf(p / 2.0)) if p < 1.0 else 0.0
    else:
        # isf underflows; invert the Gaussian tail asymptotically: p/2 ~ phi(z)/z.
        z = math.sqrt(-2.0 * log_p)
        for _ in range(30):
            z = math.sqrt(max(1e-9, -2.0 * (log_p - math.log(2.0) + math.log(z * math.sqrt(2.0 * math.pi)))))
        sigma = z
    return p, sigma


def verdict_of(summary, rule):
    """PASS / TENSION / FAIL from the eval's declared rule.

    rule: {p_min: 0.0027} (default; TENSION down to the 5-sigma p-value) or
          {chi2_per_dof_max: x} for data sets whose error model is indicative
          (TENSION up to twice x).  With {statistic: median_case} the band is
          applied to the median over cases of chi2_case / n_case instead of
          the pooled ratio: the robust summary when the case-level error
          model has a heavy tail.  The pooled chi2 is reported either way.
    """
    if summary["answered"] == 0:
        return ERROR if summary["errors"] else ABSTAIN
    if summary["dof"] <= 0:
        return "UNSCORED"
    if "chi2_per_dof_max" in rule:
        limit = rule["chi2_per_dof_max"]
        ratio = summary["median_case_chi2_per_n"] if rule.get("statistic") == "median_case" else summary["chi2_per_dof"]
        return "PASS" if ratio <= limit else "TENSION" if ratio <= 2 * limit else "FAIL"
    p_min = rule.get("p_min", 0.0027)
    if summary["p_value"] >= p_min:
        return "PASS"
    return "TENSION" if summary["sigma"] < 5.0 else "FAIL"


def available_by_case(evaluation):
    """Bits above the noise floor that each case's measurements carry; depends on the eval only, so cached on it."""
    cached = getattr(evaluation, "_available_by_case", None)
    if cached is None:
        cached = {}
        for case in evaluation.cases:
            total = 0.0
            for name, target in case["targets"].items():
                target = _vector(target)
                cov = case_covariance(case, name, target)
                prior = evaluation.spec["outputs"][name]["prior"]
                if prior["kind"] == "loguniform":
                    sigma = np.sqrt(np.diag(cov)) / (np.abs(target) * math.log(10.0))
                    width = math.log10(prior["hi"] / prior["lo"])
                    position = np.log10(np.abs(target)) - math.log10(prior["lo"])
                else:
                    sigma, width = np.sqrt(np.diag(cov)), prior["hi"] - prior["lo"]
                    position = target - prior["lo"]
                total += float((np.maximum(0.0, np.log2(width / sigma)) - noise_floor(position, width, sigma)).sum())
            cached[case["id"]] = total
        try:
            evaluation._available_by_case = cached
        except AttributeError:
            pass
    return cached


def score_eval(evaluation, answers, splits=("all", "dev", "holdout")):
    """Score every case.  answers: {case_id: {"outputs": {...}} | {"abstain": reason} | {"error": text}}."""
    spec = evaluation.spec
    rule = spec["scoring"].get("pass", {})
    per_case = []
    for case in evaluation.cases:
        answer = answers.get(case["id"], {"error": "no answer"})
        row = {"id": case["id"], "split": case["split"], "status": "ok", "blocks": {}}
        if "abstain" in answer:
            row["status"], row["reason"] = "abstain", str(answer["abstain"])[:300]
        elif "error" in answer:
            row["status"], row["reason"] = "error", str(answer["error"])[:300]
        else:
            for name, target in case["targets"].items():
                target = _vector(target)
                try:
                    if name not in answer["outputs"]:
                        raise ValueError("output missing")
                    prediction = validate_prediction(answer["outputs"][name], target.size)
                    theory_sigma = answer.get("sigma", {}).get(name)
                    if theory_sigma is not None:
                        theory_sigma = np.broadcast_to(validate_prediction(theory_sigma, _vector(theory_sigma).size), (target.size,))
                        if np.any(theory_sigma < 0):
                            raise ValueError("negative theory sigma")
                except ValueError as error:
                    row["status"], row["reason"] = "error", f"{name}: {error}"
                    row["blocks"] = {}
                    break
                row["blocks"][name] = score_block(
                    target, case_covariance(case, name, target), prediction, spec["outputs"][name]["prior"],
                    theory_sigma, bool(case.get("free_offset", {}).get(name)))
        per_case.append(row)

    def summarize(rows):
        ids = {row["id"] for row in rows}
        total_available = sum(value for case_id, value in available_by_case(evaluation).items() if case_id in ids)
        ok = [row for row in rows if row["status"] == "ok"]
        blocks = [block for row in ok for block in row["blocks"].values()]
        n = sum(block["n"] for block in blocks)
        dof = n - sum(block["nuisance"] for block in blocks)
        chi2 = sum(block["chi2"] for block in blocks)
        chi2_stated = sum(block["chi2_stated"] for block in blocks)
        states_sigma = any(block["states_sigma"] for block in blocks)
        zs = np.array([z for block in blocks for z in block["z"]]) if blocks else np.array([])
        per_case = [sum(block["chi2"] for block in row["blocks"].values()) / max(1, sum(block["n"] for block in row["blocks"].values()))
                    for row in ok if row["blocks"]]
        p, sigma = sigma_equivalent(chi2, dof) if dof > 0 else (float("nan"), float("nan"))
        matched = sum(block["matched_bits"] for block in blocks)
        summary = {
            "cases": len(rows), "answered": len(ok),
            "abstained": sum(row["status"] == "abstain" for row in rows),
            "errors": sum(row["status"] == "error" for row in rows),
            "n": n, "dof": dof, "chi2": chi2,
            "chi2_per_dof": chi2 / dof if dof > 0 else float("nan"),
            "p_value": p, "sigma": sigma,
            "median_case_chi2_per_n": float(np.median(per_case)) if per_case else float("nan"),
            "median_case_interval": median_interval(per_case),
            "rms_z": float(np.sqrt(np.mean(zs ** 2))) if zs.size else float("nan"),
            "max_abs_z": float(np.max(np.abs(zs))) if zs.size else float("nan"),
            "matched_bits": matched, "available_bits": total_available,
            "closeness": matched / total_available if total_available > 0 else float("nan"),
        }
        summary["verdict"] = verdict_of(summary, rule)
        if states_sigma and dof > 0:
            # The same rule applied with the theory's own stated uncertainty added.
            p_stated, sigma_stated = sigma_equivalent(chi2_stated, dof)
            stated = dict(summary, chi2=chi2_stated, chi2_per_dof=chi2_stated / dof, p_value=p_stated, sigma=sigma_stated)
            vague = sum(block["vague_bits"] for block in blocks)
            summary["stated"] = {"chi2": chi2_stated, "chi2_per_dof": chi2_stated / dof, "sigma": sigma_stated,
                                 "verdict": verdict_of(stated, rule), "vague_bits": vague,
                                 "vagueness": vague / total_available if total_available > 0 else float("nan")}
        if summary["verdict"] in ("PASS", "TENSION", "FAIL") and summary["answered"] < summary["cases"]:
            # A verdict on some of the cases is not a verdict on the eval: a theory could answer the
            # one case it knows.  PASS on a subset is reported as PARTIAL and is never counted as a pass.
            summary["partial"] = True
            summary["verdict_answered"] = summary["verdict"]
            if summary["verdict"] == "PASS":
                summary["verdict"] = "PARTIAL"
        return summary

    result = {"per_case": per_case}
    for split in splits:
        rows = per_case if split == "all" else [row for row in per_case if row["split"] == split]
        if rows:
            result[split] = summarize(rows)
    # A verdict is marginal when it does not sit firmly on one side of its threshold:
    #   (a) it changes if every error of the eval is taken 10% smaller or larger (any rule);
    #   (b) a median-over-cases statistic has a bootstrap interval that straddles a band edge;
    #   (c) the held-out cases, where there are enough of them, give a different verdict.
    overall, reasons = result["all"], []
    if overall["verdict"] in ("PASS", "TENSION", "FAIL") and overall["dof"] > 0:
        for label, factor in (("10% smaller", 1.0 / 0.81), ("10% larger", 1.0 / 1.21)):
            scaled = dict(overall)
            scaled["chi2"] = overall["chi2"] * factor
            scaled["chi2_per_dof"] = overall["chi2_per_dof"] * factor
            scaled["median_case_chi2_per_n"] = overall["median_case_chi2_per_n"] * factor
            scaled["p_value"], scaled["sigma"] = sigma_equivalent(scaled["chi2"], overall["dof"])
            other = verdict_of(scaled, rule)
            if other != overall["verdict"]:
                reasons.append(f"{other} if errors were {label}")
        interval = overall.get("median_case_interval")
        if rule.get("statistic") == "median_case" and interval:
            limit = rule["chi2_per_dof_max"]
            for edge in (limit, 2 * limit):
                if interval[0] <= edge <= interval[1]:
                    reasons.append(f"median {overall['median_case_chi2_per_n']:.2f} in [{interval[0]:.2f}, {interval[1]:.2f}] straddles {edge:g}")
        holdout = result.get("holdout")
        if holdout and holdout["answered"] >= 20 and holdout["verdict"] in ("PASS", "TENSION", "FAIL") and holdout["verdict"] != overall["verdict"]:
            reasons.append(f"holdout: {holdout['verdict']}")
        if reasons:
            overall["marginal"] = reasons
    return result


# ---------------------------------------------------------------------------------------------
# Scope: what a theory claims to cover.
#
# A manifest may declare  scope: all  or  scope: [gravity, lorentz/gw-polarization, galaxy.rotation_curve]
# (pack names, eval ids with shell wildcards, observable names).  Without a declaration the scope is
# the set of packs in which the theory answers at least one eval.  An abstention on an eval outside
# the scope is recorded as OUT_OF_SCOPE: not an answer, zero in closeness like an abstention, but a
# different statement ("I do not claim this" rather than "I cannot say").  An abstention inside the
# scope stays ABSTAIN.  An answer outside the scope is scored as any answer.

OUT_OF_SCOPE = "OUT_OF_SCOPE"


def pack_of(eval_id):
    return eval_id.split("/")[0]


def declared_scope(manifest):
    """The manifest's scope as a list of strings, "all", or None when not declared."""
    scope = manifest.get("scope")
    if scope is None:
        return None
    if isinstance(scope, str):
        return "all" if scope.strip().lower() == "all" else [scope.strip()]
    return [str(item).strip() for item in scope]


def effective_scope(manifest, answered_eval_ids):
    """The scope used for the board: the declared one, or the packs of the evals the theory answered."""
    declared = declared_scope(manifest)
    if declared is not None:
        return {"declared": True, "items": declared}
    return {"declared": False, "items": sorted({pack_of(eval_id) for eval_id in answered_eval_ids})}


def in_scope(scope, eval_id, observable=None):
    """Is an eval inside a scope?  scope is the dict of effective_scope or a bare list / "all"."""
    import fnmatch
    items = scope["items"] if isinstance(scope, dict) else scope
    if items == "all":
        return True
    pack = pack_of(eval_id)
    for item in items:
        if item == "all" or item == pack or item == eval_id or (observable is not None and item == observable):
            return True
        if "/" in item and fnmatch.fnmatchcase(eval_id, item):
            return True
    return False


def scope_verdict(verdict, scope, eval_id, observable=None):
    """The verdict to record once the scope is known: OUT_OF_SCOPE replaces an abstention outside the scope."""
    if verdict == ABSTAIN and not in_scope(scope, eval_id, observable):
        return OUT_OF_SCOPE
    return verdict
