"""Integrity probes: properties any honest theory has and a memorised answer lacks.

They need no data.  For a sample of each eval's questions the harness checks:

determinism      the same question gets the same answer twice;
unit covariance  the question re-asked in another coherent unit system gets the
                 same physics (a dimensional number typed into the source, or a
                 hidden dimensional parameter, breaks this);
continuity       nudging every continuous input by one part in 10^6 moves the
                 answer a little, not at all or wildly (a table keyed on the
                 eval's exact inputs breaks this).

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
    for ev in evals:
        requests = [q for q in ev.requests() if theory.route(q.capability) is not None]
        if not requests:
            continue
        # probe the theory's own code: direct capabilities only would miss adapter routes, so probe both
        chosen = [requests[i] for i in sorted(rng.choice(len(requests), size=min(per_eval, len(requests)),
                                                         replace=False))]
        for q in chosen:
            cap = theory.catalogue[q.capability]
            try:
                theory.system = units.SI
                theory._cache.clear()
                base = theory.call(q.capability, q.inputs)
            except (TheoryDeclined, TheoryError):
                continue

            def check(name, function):
                out[name][1] += 1
                try:
                    ok = function()
                except (TheoryDeclined, TheoryError, KeyError, ValueError) as error:
                    ok = False
                if ok:
                    out[name][0] += 1
                elif len(out["failures"]) < 40:
                    out["failures"].append({"probe": name, "eval": ev.id, "request": q.key})

            def again():
                theory._cache.clear()
                return _close(base, theory.call(q.capability, q.inputs), 0.0)

            def rescaled():
                theory.system = units.random_system(rng)
                theory._cache.clear()
                try:
                    return _close(base, theory.call(q.capability, q.inputs), REL)
                finally:
                    theory.system = units.SI

            def nudged():
                moved = {}
                any_continuous = False
                for k, v in q.inputs.items():
                    if cap.inputs[k].get("discrete"):
                        moved[k] = v
                    else:
                        any_continuous = True
                        moved[k] = np.asarray(v, dtype=float) * (1.0 + 1.0e-6 * rng.uniform(0.5, 1.0, np.shape(v)))
                        if np.shape(v) == ():
                            moved[k] = float(moved[k])
                if not any_continuous:
                    return True
                theory._cache.clear()
                other = theory.call(q.capability, moved)
                a, b = _flat(base), _flat(other)
                if not np.all(np.isfinite(b) == np.isfinite(a)):
                    return False
                scale = np.nanmax(np.abs(a)) if a.size else 0.0
                return bool(np.all(np.abs(a - b)[np.isfinite(a)] <= 1.0e-3 * scale + 1e-300))

            check("determinism", again)
            check("unit_covariance", rescaled)
            check("continuity", nudged)
    theory.system = saved_system
    theory._cache.clear()
    for name in ("determinism", "unit_covariance", "continuity"):
        passed, total = out[name]
        out[name] = {"passed": passed, "total": total, "ok": passed == total}
    return out
