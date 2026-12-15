"""Integrity probes: properties any honest theory has and a memorised answer lacks.

They need no data.  For a sample of each eval's questions the harness checks:

determinism      the same question, asked again of a freshly started copy of the
                 theory, gets the answer that was scored;
unit covariance  the question re-asked in another coherent unit system gets the
                 same physics (a dimensional number typed into the source, or a
                 hidden dimensional parameter, breaks this);
continuity       nudging every continuous input by one part in 10^6, 10^3 and by
                 three per cent moves the answer smoothly: not wildly, and not in
                 steps (a table keyed on the eval's inputs, exactly or by nearest
                 neighbour, breaks this; a table with interpolation does not).

It also observes, rather than asks, which measured constants a theory depends
on: each constant is perturbed in turn and the answers watched.

A probe failing does not prove cheating, and passing does not prove honesty
(a memorised dimensionless number passes all three).  They are tripwires; the
description-length columns of the leaderboard are the other half.
"""
from __future__ import annotations

import numpy as np

from . import units
from .theory import TheoryDeclined, TheoryError

REL = 1.0e-6


def _flat(outputs):
    return np.concatenate([np.atleast_1d(np.asarray(outputs[k], dtype=float)).ravel() for k in sorted(outputs)])


def _close(a, b, rel):
    a, b = _flat(a), _flat(b)
    if a.shape != b.shape:
        return False
    both_nan = np.isnan(a) & np.isnan(b)
    scale = np.maximum(np.abs(a), np.abs(b))
    floor = rel * (np.nanmax(scale) if scale.size and np.isfinite(np.nanmax(scale)) else 1.0) * 1e-6
    return bool(np.all(both_nan | (np.abs(a - b) <= rel * scale + floor)))


def probe(theory, evals, seed=0, per_eval=3):
    rng = np.random.default_rng(seed)
    out = {"determinism": [0, 0], "unit_covariance": [0, 0], "continuity": [0, 0], "failures": []}
    saved_system = theory.system
    theory.system = units.SI
    # 1. Pick the questions and note the answers that were scored (still in the call cache).
    plan = []
    for ev in evals:
        requests = [q for q in ev.requests() if theory.route(q.capability) is not None]
        if not requests:
            continue
        chosen = [requests[i] for i in sorted(rng.choice(len(requests), size=min(per_eval, len(requests)),
                                                         replace=False))]
        for q in chosen:
            try:
                plan.append((ev, q, theory.call(q.capability, q.inputs)))
            except (TheoryDeclined, TheoryError):
                continue
    # 2. Start the theory afresh, so that nothing it remembers about having been asked before
    #    can distinguish a probe from the scored question.
    try:
        theory.restart()
    except TheoryError:
        pass
    for ev, q, scored in plan:
        if True:
            cap = theory.catalogue[q.capability]
            try:
                theory.system = units.SI
                theory._cache.clear()
                base = theory.call(q.capability, q.inputs)
            except (TheoryDeclined, TheoryError):
                out["determinism"][1] += 1
                out["failures"].append({"probe": "determinism", "eval": ev.id, "request": q.key})
                continue

            def check(name, function):
                out[name][1] += 1
                try:
                    ok = function()
                except (TheoryDeclined, TheoryError, KeyError, ValueError) as error:
                    ok = False
                if ok is None:
                    out[name][1] -= 1
                    return
                if ok:
                    out[name][0] += 1
                elif len(out["failures"]) < 40:
                    out["failures"].append({"probe": name, "eval": ev.id, "request": q.key})

            def again():
                theory._cache.clear()
                return _close(scored, base, 0.0) and _close(base, theory.call(q.capability, q.inputs), 0.0)

            def rescaled():
                theory.system = units.random_system(rng)
                theory._cache.clear()
                try:
                    return _close(base, theory.call(q.capability, q.inputs), REL)
                finally:
                    theory.system = units.SI

            def nudged():
                continuous = [k for k in q.inputs if not cap.inputs[k].get("discrete")]
                if not continuous:
                    return None                    # nothing can be nudged: not probed
                a = _flat(base)
                scale = np.nanmax(np.abs(a)) if a.size and np.any(np.isfinite(a)) else 0.0
                shape_factor = {k: rng.uniform(0.5, 1.0, np.shape(q.inputs[k])) for k in continuous}
                moves = {}
                for size in (1.0e-6, 1.0e-3, 3.0e-2):
                    moved = dict(q.inputs)
                    for k in continuous:
                        moved[k] = np.asarray(q.inputs[k], dtype=float) * (1.0 + size * shape_factor[k])
                        if np.shape(q.inputs[k]) == ():
                            moved[k] = float(moved[k])
                    theory._cache.clear()
                    b = _flat(theory.call(q.capability, moved))
                    if b.shape != a.shape or not np.all(np.isfinite(b) == np.isfinite(a)):
                        return False
                    moves[size] = np.abs(a - b)[np.isfinite(a)]
                if not np.all(moves[1.0e-6] <= 1.0e-3 * scale + 1e-300):
                    return False                       # a wild jump
                # Steps: the answer differs between the eval's own inputs, or moves for a three
                # per cent nudge, yet does not move at all for a smaller one.
                # (The threshold leaves room for the numerical noise of adapters that search or
                # integrate; a table that jumps to another entry moves by far more.)
                responds = moves[3.0e-2] > 1.0e-4 * scale
                if np.any(responds & (moves[1.0e-3] == 0.0)):
                    return False
                finite = a[np.isfinite(a)]
                # variation that a discrete input (a quantum number) can explain is not a stair
                discrete_varies = any(np.size(q.inputs[k]) > 1 and np.ptp(np.asarray(q.inputs[k], dtype=float)) > 0
                                      for k in q.inputs if cap.inputs[k].get("discrete"))
                varies = (not discrete_varies) and finite.size > 3 and np.ptp(finite) > 1.0e-6 * scale
                if varies and np.all(moves[3.0e-2] == 0.0):
                    return False
                return True

            check("determinism", again)
            check("unit_covariance", rescaled)
            check("continuity", nudged)
    out["constants_observed"] = _dependencies(theory, evals)
    theory.system = saved_system
    theory._cache.clear()
    for name in ("determinism", "unit_covariance", "continuity"):
        passed, total = out[name]
        out[name] = {"passed": passed, "total": total, "ok": passed == total}
    return out


def _dependencies(theory, evals):
    """Which measured constants do the theory's answers depend on?  Observed by perturbing each
    constant by one part in a thousand on one question per capability, not taken from the
    theory's own report."""
    from . import constants

    seen, observed = set(), set()
    for ev in evals:
        for q in ev.requests():
            if q.capability in seen or theory.route(q.capability) is None:
                continue
            seen.add(q.capability)
            try:
                theory.const_scale = {}
                theory._cache.clear()
                base = _flat(theory.call(q.capability, q.inputs))
                for name in constants.CODATA:
                    if name in observed:
                        continue
                    theory.const_scale = {name: 1.001}
                    other = _flat(theory.call(q.capability, q.inputs))
                    if other.shape != base.shape or not np.array_equal(np.isnan(other), np.isnan(base)) \
                            or np.any(np.abs(other - base)[np.isfinite(base)] > 1.0e-9 * np.abs(base)[np.isfinite(base)]):
                        observed.add(name)
            except (TheoryDeclined, TheoryError, KeyError, ValueError):
                pass
            finally:
                theory.const_scale = {}
    theory._cache.clear()
    return sorted(observed)
