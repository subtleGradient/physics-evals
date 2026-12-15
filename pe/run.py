"""Run theories against evals and write results/latest.json."""
from __future__ import annotations

import datetime
import json
import math
import os
import platform
import subprocess
import time
from pathlib import Path

import numpy as np

from . import evals as evals_module
from . import fit as fit_module
from . import metrics, probes, spec
from .theory import Manifest, Theory, TheoryDeclined, TheoryError, discover

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
NOISE = "noise"


def _score_one(theory, ev, fit_report):
    needs = ev.capabilities()
    lacking = [c for c in needs if not theory.can(c)]
    if lacking:
        return {"status": "declined", "reason": "no " + ", ".join(lacking)}
    which = "holdout" if ev.fit_mask is not None else "all"
    started = time.perf_counter()
    ev.last_model = None
    try:
        score = ev.evaluate_theory(theory, which)
    except TheoryDeclined as reason:
        return {"status": "declined", "reason": " ".join(str(reason).split()).replace("|", "/")[:300]}
    except TheoryError as error:
        return {"status": "error", "reason": " ".join(str(error).split()).replace("|", "/")[:300]}
    fitted_here = [name for name, ids in fit_report["fitted_on"].items() if ev.id in ids]
    propagated, slack, widened = [], 0.0, None
    try:
        widened, propagated, slack = _propagate(theory, ev, which, score, fit_report, fitted_here)
    except (TheoryDeclined, TheoryError, ValueError, np.linalg.LinAlgError):
        pass
    seconds = time.perf_counter() - started
    k = len(fitted_here) if ev.fit_mask is None else 0
    p_raw = score.p_value(k)
    p = p_raw
    # Parameters fitted elsewhere are known only so well.  A theory is not failed for that
    # alone: if it fails as a point prediction but is consistent once the uncertainty of its
    # own parameters is added, it passes "within slack".  The slack honoured is limited to
    # three times the data's own uncertainty, and it always costs skill (see distance below).
    via_slack = False
    if widened is not None and p_raw < ev.pass_p and slack <= SLACK_LIMIT and ev.meta.get("slack", True):
        p = widened.p_value(k)
        via_slack = p >= ev.pass_p
    # A pass whose predictive width exceeds the slack limit is no sharper than the theory's own
    # parameter uncertainty: it is marked like a pass within slack.
    if p >= ev.pass_p and slack > SLACK_LIMIT:
        via_slack = True
    # Distance, for skill: a prediction is charged its misfit and its own width.
    distance = math.sqrt(score.distance ** 2 + slack ** 2) if math.isfinite(score.distance) else score.distance
    routes = {c: theory.stats["routes"].get(c, "?") for c in needs}
    coverage = score.info.get("coverage", 1.0)
    status = "pass" if p >= ev.pass_p else "fail"
    if status == "pass" and coverage < 1.0:
        status = "partial"          # consistent on the points it covers; not a pass
    return {"status": status, "chi2": score.chi2, "n": score.n,
            "dof": max(score.n - score.k_nuisance - score.k_local - k, 1), "p": p, "p_raw": p_raw,
            "slack": slack, "via_slack": via_slack,
            "distance": distance, "coverage": score.info.get("coverage", 1.0),
            "fitted_here": fitted_here, "k_local": score.k_local,
            "no_holdout": bool(set(fitted_here) and ev.fit_mask is None and ev.split != "train"),
            "propagated": propagated, "routes": routes, "seconds": round(seconds, 4), "info": score.info}


SLACK_LIMIT = 3.0


def _propagate(theory, ev, which, score, fit_report, fitted_here):
    """The uncertainty of parameters fitted elsewhere, carried to this eval's predictions
    (linear propagation: J Sigma J^T).  Returns (score with that covariance added, names of the
    parameters involved, slack) where slack is the rms predictive width in units of the data's
    uncertainty.  Only for evals that use the standard scoring path, and only for parameter
    blocks whose own training fit passed: failing the training data earns no slack."""
    from .evals import Eval
    standard_path = type(ev).evaluate_theory is Eval.evaluate_theory and type(ev).evaluate is Eval.evaluate
    if not standard_path or ev.last_model is None or not math.isfinite(score.chi2):
        return None, [], 0.0
    base = np.array(ev.last_model, dtype=float)
    extra = np.zeros((ev.y.size, ev.y.size))
    used = []
    for block in fit_report.get("covariances", []):
        if not block.get("train_passed"):
            continue
        names = [n for n in block["names"]]
        active = [i for i, n in enumerate(names)
                  if n not in fitted_here and ev.id in fit_report["parameters"][n].get("responds", [])]
        if not active:
            continue
        cov = np.array(block["cov"])
        jac = np.zeros((ev.y.size, len(names)))
        saved = {n: theory.params[n] for n in names}
        for i in active:
            h = 0.5 * math.sqrt(cov[i, i])
            if not (h > 0 and math.isfinite(h)):
                continue
            sides = []
            for sign in (+1.0, -1.0):
                x = block["x"][i] + sign * h
                theory.params[names[i]] = math.exp(x) if block["log"][i] else x
                ev.evaluate_theory(theory, which)
                sides.append(np.array(ev.last_model, dtype=float))
            theory.params[names[i]] = saved[names[i]]
            jac[:, i] = (sides[0] - sides[1]) / (2.0 * h)
            used.append(names[i])
        if not np.all(np.isfinite(jac)):
            continue
        extra += jac @ cov @ jac.T
    ev.last_model = base
    if not used:
        return None, [], 0.0
    sigma2 = np.diag(ev.cov) if ev.cov is not None else ev.sigma ** 2
    idx = ev.last_index if getattr(ev, "last_index", None) is not None else np.arange(ev.y.size)
    slack = float(np.sqrt(np.mean(np.diag(extra)[idx] / sigma2[idx])))
    return ev.chi2(base, which, extra_cov=extra), used, slack


def run_theory(directory, variant, evs, sandbox=True, do_probes=True, log=print):
    with Theory(directory, variant, sandbox=sandbox) as theory:
        log(f"  {theory.label}")
        covered = [ev for ev in evs if all(theory.can(c) for c in ev.capabilities())]
        started = time.perf_counter()
        fit_report = fit_module.fit(theory, covered, log=log)
        fit_seconds = time.perf_counter() - started
        theory.stats["routes"].clear()
        results = {}
        for ev in evs:
            results[ev.id] = _score_one(theory, ev, fit_report)
        score_stats = {"calls": theory.stats["calls"], "seconds": theory.stats["seconds"]}
        # Which questions get probed must not be knowable in advance; the seed is recorded so
        # that a run can be repeated (PE_PROBE_SEED).
        probe_seed = int(os.environ.get("PE_PROBE_SEED") or int.from_bytes(os.urandom(4), "little"))
        probe_report = probes.probe(theory, covered, seed=probe_seed) if do_probes else None
        manifest = theory.manifest
        return {
            "label": theory.label, "id": manifest.id, "variant": variant, "name": manifest.name,
            "kind": manifest.kind, "summary": manifest.summary, "sandboxed": theory.proc.sandboxed,
            "sandbox": theory.proc.sandbox, "sandbox_leaks": theory.proc.leaks, "probe_seed": probe_seed,
            "capabilities": sorted(theory.direct), "parameters": fit_report["parameters"],
            "fitted_on": fit_report["fitted_on"], "fitted_on_test": fit_report["fitted_on_test"],
            "fit_evaluations": fit_report["evaluations"], "fit_seconds": round(fit_seconds, 3),
            "parameter_sigma": _sigmas(fit_report),
            "constants_used": sorted(set(theory.stats["const"]) | set((probe_report or {}).get("constants_observed", []))),
            "constants_reported": sorted(theory.stats["const"]),
            "parameters_used": sorted(theory.stats["params"]),
            "calls": score_stats["calls"], "theory_seconds": round(score_stats["seconds"], 4),
            "static": metrics.static(manifest.dir), "probes": probe_report, "results": results,
            "assumptions": theory.stats["assumptions"],
            "sandbox_reads": (manifest.raw.get("sandbox") or {}).get("read", []),
        }


class ZeroTheory:
    """Answers every capability with zeros of the right shape: the prediction 'no effect, no
    amount'.  Used to find out which evals are null tests (this passes them) and as the second
    contentless baseline for skill (where it is closer to the data than noise)."""

    label = "zero"

    def __init__(self, catalogue):
        self.catalogue, self.params, self.stats = catalogue, {}, {"routes": {}}

    def can(self, capability):
        return capability in self.catalogue

    def route(self, capability):
        return ("direct", None)

    def object_parameters(self, prefix=""):
        return []

    def free_parameters(self):
        return []

    def call(self, capability, inputs, extra_params=None):
        cap = self.catalogue[capability]
        out = {}
        for name, quantity in cap.outputs.items():
            like = quantity.get("shape_like")
            out[name] = np.zeros(np.shape(inputs[like])) if like else 0.0
        return out


def _null(ev, catalogue):
    """(distance of the all-zero answer, does it pass).  (None, False) when zero is not a
    meaningful answer for this eval (logarithms of amounts, say)."""
    try:
        score = ev.evaluate_theory(ZeroTheory(catalogue), "all")
    except Exception:
        return None, False
    if not math.isfinite(score.chi2):
        return None, False
    return score.distance, bool(score.p_value() >= ev.pass_p)


def _sigmas(fit_report):
    """One-sigma uncertainties of fitted parameters (relative for log-scale parameters)."""
    out = {}
    for block in fit_report.get("covariances", []):
        for i, name in enumerate(block["names"]):
            out[name] = {"sigma": math.sqrt(block["cov"][i][i]), "relative": bool(block["log"][i])}
    return out


def noise_baseline(evs, seeds=15, sandbox=True, log=print):
    """Distance of the noise theory from the data, per eval, over several seeds."""
    directory = ROOT / "theories" / NOISE
    out = {}
    if not (directory / "theory.yaml").is_file():
        return out
    with Theory(directory, sandbox=sandbox) as theory:
        for ev in evs:
            distances = []
            for seed in range(seeds):
                theory.seed = seed
                theory._cache.clear()
                try:
                    distances.append(ev.evaluate_theory(theory, "all").distance)
                except (TheoryDeclined, TheoryError):
                    pass
            if distances:
                finite = [d for d in distances if math.isfinite(d)]
                median = float(np.median(finite)) if finite else float("inf")
                # The other way to know nothing: answer zero to every question.  Where that fails
                # it is a second contentless baseline, better than noise for judging a theory
                # that undershoots; skill is anchored on whichever is closer to the data.  Where
                # it passes, the eval is a null test.
                null, null_passes = _null(ev, theory.catalogue)
                anchor = median
                if null is not None and not null_passes and null > 1.0:
                    anchor = min(anchor, null)
                out[ev.id] = {"median": median, "null": null, "anchor": anchor, "null_test": null_passes,
                              "min": float(min(distances)), "seeds": len(distances),
                              "fingerprint": ev.fingerprint()}
    return out


def _git_head():
    try:
        return subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], capture_output=True,
                              text=True).stdout.strip() or None
    except OSError:
        return None


_worker_evals = {}


def _worker(directory, variant, eval_filter, sandbox, do_probes):
    """Run one theory variant in a worker process (evals are loaded once per worker)."""
    key = tuple(eval_filter or ())
    if key not in _worker_evals:
        _worker_evals[key] = evals_module.load_all(only=eval_filter)
    lines = []
    manifest = Manifest(directory)
    label = manifest.id if variant == "default" else f"{manifest.id}@{variant}"
    try:
        row = run_theory(directory, variant, _worker_evals[key], sandbox, do_probes, lines.append)
    except TheoryError as error:
        lines.append(f"  {label}: ERROR {error}")
        row = {"label": label, "id": manifest.id, "variant": variant, "name": manifest.name,
               "kind": manifest.kind, "fatal": str(error), "results": {}}
    return label, row, lines


def run(theory_filter=None, eval_filter=None, sandbox=True, do_probes=True, noise_seeds=15, log=print, jobs=None):
    evs = evals_module.load_all(only=eval_filter)
    log(f"{len(evs)} evals")
    catalogue = spec.load()
    out = {"schema": 1, "generated": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
           "commit": _git_head(), "python": platform.python_version(),
           "evals": {}, "theories": {}, "noise": {}}
    for ev in evs:
        out["evals"][ev.id] = {"domain": ev.domain, "title": ev.title, "split": ev.split, "n": int(ev.y.size),
                               "reference": ev.reference, "pass_p": ev.pass_p,
                               "capabilities": ev.capabilities(), "question": ev.meta.get("question", ""),
                               "sources": ev.meta.get("sources", []), "holdout_mask": ev.fit_mask is not None,
                               "weak": bool(ev.meta.get("weak", False)),
                               "caveat": " ".join(str(ev.meta.get("caveat", "")).split())}
    out["capabilities"] = {name: {"doc": cap.doc.splitlines()[0] if cap.doc else ""} for name, cap in catalogue.items()}
    log("noise baseline")
    out["noise"] = noise_baseline(evs, noise_seeds, sandbox, log)
    todo = []
    for directory in discover():
        # theories/zz-*: scratch and red-team directories; run only when asked for by name
        if directory.name.startswith("zz-") and not (theory_filter and any(t in directory.name for t in theory_filter)):
            continue
        manifest = Manifest(directory)
        for variant in manifest.variants:
            label = manifest.id if variant == "default" else f"{manifest.id}@{variant}"
            if theory_filter and not any(token in label for token in theory_filter):
                continue
            todo.append((directory, variant, label))
    jobs = jobs or min(4, os.cpu_count() or 1)
    if jobs <= 1 or len(todo) <= 1:
        for directory, variant, label in todo:
            _worker_evals[tuple(eval_filter or ())] = evs
            label, row, lines = _worker(directory, variant, eval_filter, sandbox, do_probes)
            for line in lines:
                log(line)
            out["theories"][label] = row
        return out
    from concurrent.futures import ProcessPoolExecutor
    rows = {}
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        futures = [pool.submit(_worker, directory, variant, eval_filter, sandbox, do_probes)
                   for directory, variant, _ in todo]
        for future in futures:
            label, row, lines = future.result()
            for line in lines:
                log(line)
            rows[label] = row
    for _, _, label in todo:                  # keep the order of discovery
        out["theories"][label] = rows[label]
    return out


def skill(distance, noise_distance):
    """Fraction of the way from noise (0) to the data's own precision (1), in decades."""
    if distance is None or noise_distance is None or not math.isfinite(noise_distance) or noise_distance <= 1.0:
        return None
    if not math.isfinite(distance):
        return 0.0
    d = max(distance, 1.0)
    return max(0.0, min(1.0, 1.0 - math.log(d) / math.log(noise_distance)))


def save(results, path=None):
    path = Path(path) if path else RESULTS / "latest.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(results, indent=1, sort_keys=False, default=float) + "\n", encoding="utf-8")
    return path


def merge(previous, new):
    """Keep earlier rows when only some theories/evals were re-run."""
    if not previous:
        return new
    if set(new["evals"]) != set(previous.get("evals", {})):
        return new
    merged = dict(previous)
    merged.update({k: new[k] for k in ("generated", "commit", "python", "evals", "capabilities")})
    merged["noise"] = {**previous.get("noise", {}), **new["noise"]}
    merged["theories"] = {**previous.get("theories", {}), **new["theories"]}
    return merged
