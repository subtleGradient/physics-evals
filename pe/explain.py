"""Why does this theory get this verdict on this eval?  The loop's microscope.

    python3 -m pe explain claude-medium@river hulse-taylor

Prints the question, the route each capability took, the parameters in force,
and the data points that pull hardest, so the next change to the theory can be
aimed at something specific.
"""
from __future__ import annotations

import json
import math

import numpy as np

from . import evals as evals_module
from .run import RESULTS, ROOT, skill
from .theory import Manifest, Theory, TheoryDeclined, TheoryError, discover


def _find_theory(label):
    name, _, variant = label.partition("@")
    for directory in discover():
        if directory.name == name:
            manifest = Manifest(directory)
            return directory, variant or next(iter(manifest.variants))
    raise SystemExit(f"no theory {name!r}")


def explain(label, eval_token, top=12, out=print):
    matches = [d for d in evals_module.discover() if eval_token in f"{d.parent.name}/{d.name}"]
    if len(matches) != 1:
        raise SystemExit(f"{eval_token!r} matches {len(matches)} evals: {[d.name for d in matches]}")
    ev = evals_module.load(matches[0])
    directory, variant = _find_theory(label)
    latest = RESULTS / "latest.json"
    stored = json.loads(latest.read_text(encoding="utf-8")) if latest.is_file() else {"theories": {}, "noise": {}}
    with Theory(directory, variant) as theory:
        row = stored["theories"].get(theory.label, {})
        for name, p in (row.get("parameters") or {}).items():
            if name in theory.params:
                theory.params[name] = p["value"]
        out(f"{ev.domain}/{ev.id}: {ev.title}")
        out(f"  question: {' '.join(str(ev.meta.get('question', '')).split())}")
        out(f"  theory:   {theory.label}  ({theory.manifest.name})")
        if row.get("parameters"):
            out("  parameters (from results/latest.json): " + ", ".join(
                f"{k}={v['value']:.6g}{'' if v.get('free') else ' (fixed)'}" for k, v in row["parameters"].items()))
        else:
            out("  parameters: defaults (no stored fit for this theory; run 'python3 -m pe run' first)")
        try:
            score = ev.evaluate_theory(theory, "holdout" if ev.fit_mask is not None else "all")
        except TheoryDeclined as reason:
            out(f"  NO PREDICTION: {reason}")
            return
        except TheoryError as error:
            out(f"  ERROR: {error}")
            return
        for capability in ev.capabilities():
            out(f"  route:    {capability} <- {theory.stats['routes'].get(capability, '?')}")
        noise = (stored.get("noise", {}).get(ev.id, {}).get("anchor") or stored.get("noise", {}).get(ev.id, {}).get("median"))
        s = skill(score.distance, noise)
        verdict = "PASS" if score.p_value() >= ev.pass_p else "FAIL"
        out(f"  {verdict}: chi2 = {score.chi2:.6g} over {score.n} points; rms pull = {score.distance:.4g}; "
            f"p = {score.p_value():.3g} (threshold {ev.pass_p:g}); skill = "
            f"{'n/a' if s is None else format(s, '.3f')}" + (f" (noise rms pull {noise:.3g})" if noise else ""))
        if score.info:
            out(f"  info: {json.dumps(score.info, default=float)[:600]}")
        model = getattr(ev, "last_model", None)
        if model is None:
            return
        idx = ev.last_index
        sigma = np.sqrt(np.diag(ev.cov)) if ev.cov is not None else ev.sigma
        shift = 0.0
        if ev.nuisance is not None and score.info.get("nuisance"):
            shift = ev.nuisance @ np.asarray(score.info["nuisance"])
        pull = (ev.y - model - shift) / sigma
        order = [i for i in np.argsort(-np.abs(pull)) if i in set(idx.tolist())][:top]
        out(f"  largest pulls (of {idx.size} scored points; marginal sigma, nuisance directions removed):")
        out("     index        data       model      sigma    pull")
        for i in order:
            out(f"    {i:6d} {ev.y[i]:11.6g} {model[i] + (shift[i] if np.ndim(shift) else shift):11.6g} "
                f"{sigma[i]:10.4g} {pull[i]:7.2f}")
