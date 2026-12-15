"""Parameter fitting, done by the harness.

A theory declares its free parameters and their allowed ranges in theory.yaml.
It never sees observed values, so it cannot fit anything itself: the harness
moves the parameters and watches the chi-squared of the evals.

Parameters are fitted on 'train' evals and then frozen; 'test' evals are scored
with the frozen values.  A parameter that no train eval constrains is fitted on
the test evals that respond to it, and those results are flagged
'fitted on test' so the reader knows there was no holdout.
"""
from __future__ import annotations

import math

import numpy as np
from scipy import optimize

from .theory import TheoryDeclined, TheoryError


def _chi2(theory, ev, which="fit"):
    try:
        score = ev.evaluate_theory(theory, which)
        coverage = score.info.get("coverage", 1.0)
        if coverage < 1.0:
            # a fit must not be able to improve chi2 by covering fewer points
            return score.chi2 + 1.0e6 * round(score.n * (1.0 / coverage - 1.0))
        return score.chi2
    except (TheoryDeclined, TheoryError, FloatingPointError, ValueError, ZeroDivisionError):
        return float("inf")


def _to_x(p, value):
    return math.log(value) if p.log else value


def _from_x(p, x):
    lo, hi = (math.log(p.lo), math.log(p.hi)) if p.log else (p.lo, p.hi)
    x = min(max(x, lo), hi)
    return math.exp(x) if p.log else x


def _covariance(objective, x, bounds, f0):
    """Covariance of the fitted parameters (in the fit's own coordinates: logarithms for scale
    parameters) from the curvature of chi-squared at the minimum: 2 * inverse Hessian.
    None when the minimum sits on a bound or is not a bowl."""
    k = len(x)
    steps = []
    for i in range(k):
        lo, hi = bounds[i]
        h = 1.0e-3 * (hi - lo)
        for _ in range(12):                       # aim for a rise of order one in chi2
            if x[i] - h < lo or x[i] + h > hi:
                h *= 0.3
                continue
            e = np.zeros(k)
            e[i] = h
            rise = 0.5 * (objective(x + e) + objective(x - e)) - f0
            if rise > 30.0:
                h *= 0.3
            elif rise < 0.3:
                h *= 3.0
            else:
                break
        if x[i] - h < lo or x[i] + h > hi or h <= 0:
            return None
        steps.append(h)
    hessian = np.zeros((k, k))
    for i in range(k):
        ei = np.zeros(k)
        ei[i] = steps[i]
        hessian[i, i] = (objective(x + ei) - 2.0 * f0 + objective(x - ei)) / steps[i] ** 2
        for j in range(i):
            ej = np.zeros(k)
            ej[j] = steps[j]
            mixed = (objective(x + ei + ej) - objective(x + ei - ej) - objective(x - ei + ej)
                     + objective(x - ei - ej)) / (4.0 * steps[i] * steps[j])
            hessian[i, j] = hessian[j, i] = mixed
    if not np.all(np.isfinite(hessian)):
        return None
    try:
        if np.min(np.linalg.eigvalsh(hessian)) <= 0:
            return None
        covariance = 2.0 * np.linalg.inv(hessian)
    except np.linalg.LinAlgError:
        return None
    return covariance


def fit(theory, evals, seed=0, log=lambda *_: None):
    """Fit the theory's free global parameters.  Returns a report dict."""
    free = theory.free_parameters()
    report = {"parameters": {}, "fitted_on": {}, "fitted_on_test": [], "evaluations": 0, "covariances": []}
    if not free or not evals:
        for p in theory.manifest.parameters:
            report["parameters"][p.name] = {"value": theory.params[p.name], "free": p.free and p.scope == "global",
                                            "scope": p.scope}
        return report
    rng = np.random.default_rng(seed)

    # 1. which evals respond to which parameter (finite perturbation at two points)
    responds = {p.name: set() for p in free}
    base = {p.name: theory.params[p.name] for p in free}
    for p in free:
        values = []
        for q in (0.31, 0.67):
            lo, hi = (math.log(p.lo), math.log(p.hi)) if p.log else (p.lo, p.hi)
            theory.params[p.name] = _from_x(p, lo + q * (hi - lo))
            values.append([_chi2(theory, ev) for ev in evals])
        theory.params[p.name] = base[p.name]
        for i, ev in enumerate(evals):
            a, b = values[0][i], values[1][i]
            if (math.isfinite(a) or math.isfinite(b)) and not math.isclose(a, b, rel_tol=1e-9, abs_tol=1e-12):
                responds[p.name].add(ev.id)
    by_id = {ev.id: ev for ev in evals}

    # 2. choose the evals each parameter is fitted on: train if any, else test (flagged)
    target = {}
    for p in free:
        train = {i for i in responds[p.name] if by_id[i].split == "train"}
        target[p.name] = train or set(responds[p.name])
        if not train and responds[p.name]:
            report["fitted_on_test"].append(p.name)

    # 3. connected components of the parameter/eval graph
    remaining, components = [p for p in free if target[p.name]], []
    while remaining:
        group, evs = [remaining.pop(0)], set()
        evs |= target[group[0].name]
        grew = True
        while grew:
            grew = False
            for p in list(remaining):
                if target[p.name] & evs:
                    group.append(p)
                    evs |= target[p.name]
                    remaining.remove(p)
                    grew = True
        components.append((group, [by_id[i] for i in sorted(evs)]))

    # 4. minimise each component: coarse space-filling scan, then Nelder-Mead from the best points
    for group, evs in components:
        names = [p.name for p in group]
        bounds = [((math.log(p.lo), math.log(p.hi)) if p.log else (p.lo, p.hi)) for p in group]

        def objective(x):
            for p, xi in zip(group, x):
                theory.params[p.name] = _from_x(p, float(xi))
            report["evaluations"] += 1
            total = sum(_chi2(theory, ev) for ev in evs)
            return total if math.isfinite(total) else 1.0e300

        starts = [[_to_x(p, theory.params[p.name]) for p in group]]
        k = len(group)
        scan = rng.uniform(size=(12 * k, k))
        scan = np.array([[b[0] + u * (b[1] - b[0]) for u, b in zip(row, bounds)] for row in scan])
        scored = sorted(((objective(x), list(x)) for x in scan), key=lambda t: t[0])
        starts += [x for _, x in scored[:2]]
        best = None
        for x0 in starts:
            result = optimize.minimize(objective, x0, method="Nelder-Mead", bounds=bounds,
                                       options={"xatol": 1e-7, "fatol": 1e-6, "maxfev": 400 * k,
                                                "adaptive": k > 2})
            if best is None or result.fun < best.fun:
                best = result
        for p, xi in zip(group, best.x):
            theory.params[p.name] = _from_x(p, float(xi))
        for name in names:
            report["fitted_on"][name] = [ev.id for ev in evs]
        covariance = _covariance(objective, np.array(best.x, dtype=float), bounds, best.fun)
        n_fit = sum(ev.y.size if ev.fit_mask is None else int(np.sum(ev.fit_mask)) for ev in evs)
        from scipy import stats as _stats
        # judged on the covered points' own chi2, not on the objective (which penalises coverage)
        plain = 0.0
        for ev in evs:
            try:
                plain += ev.evaluate_theory(theory, "fit").chi2
            except (TheoryDeclined, TheoryError, ValueError):
                plain = float("inf")
        train_passed = bool(math.isfinite(plain)
                            and _stats.chi2.sf(plain, max(n_fit - k, 1)) >= min(ev.pass_p for ev in evs))
        for p, xi in zip(group, best.x):                 # the Hessian probe moved the parameters
            theory.params[p.name] = _from_x(p, float(xi))
        if covariance is not None:
            report["covariances"].append({"names": names, "log": [p.log for p in group],
                                          "x": [float(v) for v in best.x], "cov": covariance.tolist(),
                                          "train_passed": train_passed})
        log(f"    fitted {', '.join(f'{p.name}={theory.params[p.name]:.6g}' for p in group)} "
            f"on {', '.join(ev.id for ev in evs)} (chi2 {best.fun:.4g})")

    for p in theory.manifest.parameters:
        at_edge = False
        if p.free and p.scope == "global":
            v = theory.params[p.name]
            at_edge = math.isclose(v, p.lo, rel_tol=1e-6) or math.isclose(v, p.hi, rel_tol=1e-6)
        report["parameters"][p.name] = {"value": theory.params[p.name], "free": p.free and p.scope == "global",
                                        "scope": p.scope, "at_prior_edge": at_edge,
                                        "responds": sorted(responds.get(p.name, []))}
    theory._cache.clear()
    return report
