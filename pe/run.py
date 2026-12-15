"""Run theories against evals and write results/latest.json."""
from __future__ import annotations

import datetime
import json
import math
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
    try:
        score = ev.evaluate_theory(theory, which)
    except TheoryDeclined as reason:
        return {"status": "declined", "reason": str(reason)}
    except TheoryError as error:
        return {"status": "error", "reason": str(error).strip().splitlines()[0][:300]}
    seconds = time.perf_counter() - started
    fitted_here = [name for name, ids in fit_report["fitted_on"].items() if ev.id in ids]
    k = len(fitted_here) if ev.fit_mask is None else 0
    p = score.p_value(k)
    routes = {c: theory.stats["routes"].get(c, "?") for c in needs}
    return {"status": "pass" if p >= ev.pass_p else "fail", "chi2": score.chi2, "n": score.n,
            "dof": max(score.n - score.k_nuisance - score.k_local - k, 1), "p": p,
            "distance": score.distance, "coverage": score.info.get("coverage", 1.0),
            "fitted_here": fitted_here, "k_local": score.k_local,
            "no_holdout": bool(set(fitted_here) and ev.fit_mask is None and ev.split != "train"),
            "routes": routes, "seconds": round(seconds, 4), "info": score.info}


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
        probe_report = probes.probe(theory, covered) if do_probes else None
        manifest = theory.manifest
        return {
            "label": theory.label, "id": manifest.id, "variant": variant, "name": manifest.name,
            "kind": manifest.kind, "summary": manifest.summary, "sandboxed": theory.proc.sandboxed,
            "capabilities": sorted(theory.direct), "parameters": fit_report["parameters"],
            "fitted_on": fit_report["fitted_on"], "fitted_on_test": fit_report["fitted_on_test"],
            "fit_evaluations": fit_report["evaluations"], "fit_seconds": round(fit_seconds, 3),
            "constants_used": sorted(theory.stats["const"]), "parameters_used": sorted(theory.stats["params"]),
            "calls": score_stats["calls"], "theory_seconds": round(score_stats["seconds"], 4),
            "static": metrics.static(manifest.dir), "probes": probe_report, "results": results,
            "sandbox_reads": (manifest.raw.get("sandbox") or {}).get("read", []),
        }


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
                # The other way to know nothing: predict zero everywhere.  Where the data are far
                # from zero this is a better "no content" baseline than noise for a theory that
                # undershoots, so skill is anchored on whichever of the two is closer to the data.
                try:
                    null = ev.null_distance()
                except Exception:
                    null = None
                anchor = median
                if null is not None and math.isfinite(null) and null > 3.0:
                    anchor = min(anchor, null)
                out[ev.id] = {"median": median, "null": null, "anchor": anchor,
                              "min": float(min(distances)), "seeds": len(distances),
                              "fingerprint": ev.fingerprint()}
    return out


def _git_head():
    try:
        return subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], capture_output=True,
                              text=True).stdout.strip() or None
    except OSError:
        return None


def run(theory_filter=None, eval_filter=None, sandbox=True, do_probes=True, noise_seeds=15, log=print):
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
                               "sources": ev.meta.get("sources", []), "holdout_mask": ev.fit_mask is not None}
    out["capabilities"] = {name: {"doc": cap.doc.splitlines()[0] if cap.doc else ""} for name, cap in catalogue.items()}
    log("noise baseline")
    out["noise"] = noise_baseline(evs, noise_seeds, sandbox, log)
    for directory in discover():
        manifest = Manifest(directory)
        for variant in manifest.variants:
            label = manifest.id if variant == "default" else f"{manifest.id}@{variant}"
            if theory_filter and not any(token in label for token in theory_filter):
                continue
            try:
                out["theories"][label] = run_theory(directory, variant, evs, sandbox, do_probes, log)
            except TheoryError as error:
                log(f"  {label}: ERROR {error}")
                out["theories"][label] = {"label": label, "id": manifest.id, "variant": variant,
                                          "name": manifest.name, "kind": manifest.kind, "fatal": str(error),
                                          "results": {}}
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
