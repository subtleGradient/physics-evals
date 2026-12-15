"""Strong-field adapters: observables derived from a theory's static metric.

gravity.shadow.diameter from gravity.static_metric
    For the line element -(1+dA) c^2 dt^2 + (1+dB) dr^2 + (1+dC) r^2 dOmega^2 a
    null geodesic with impact parameter b (measured by a distant observer, where
    the metric is flat) has a turning point where
        b^2 = h(r) = (1 + dC) r^2 / (1 + dA).
    Rays with b below the minimum of h outside the object never turn and end on
    it: the critical impact parameter is b_c = sqrt(min h), reached at the
    photon sphere.  dB does not enter.  The radial coordinate may be anything
    (areal, isotropic, ...): h is a scalar.
    Three outcomes: (a) h has a minimum outside the radius where g_tt changes sign: the
    photon sphere, diameter 2 sqrt(h_min); (b) h falls monotonically to a radius where the
    metric stops being static or finite: rays below h there end on that boundary, which is taken
    to be dark, diameter 2 sqrt(h_boundary); (c) h falls monotonically and the metric stays
    regular down to 1e-3 mu/c^2: every ray escapes, diameter 0.
"""
from __future__ import annotations

import numpy as np

from . import adapter


def _h(ask, mu, r, rg, with_gtt=False):
    m = ask("gravity.static_metric", mu=mu, r=r)
    A = 1.0 + np.asarray(m["dA"], dtype=float)
    C = 1.0 + np.asarray(m["dC"], dtype=float)
    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
        h = np.where((A > 0) & (C > 0), C * r * r / A, np.nan) / (rg * rg)
    return (h, A) if with_gtt else h


def _touching_zero(ask, mu, r, A, rg):
    """Index of the first grid point at or inside a radius where g_tt touches zero without
    changing sign (a degenerate point the grid would otherwise step over, so that whether it
    is seen would depend on where the samples happen to fall).  None if there is none."""
    finite = np.where(np.isfinite(A), A, np.inf)
    k = int(np.argmin(finite))
    if not (0 < k < A.size - 1) or finite[k] > 1.0e-2:
        return None
    if not np.isfinite(A[k]) or A[k] <= 0.0:
        return None                                       # the grid itself sees the boundary
    lo, hi = float(r[k + 1]), float(r[k - 1])            # r decreases with index
    for _ in range(60):                                   # ternary search for the minimum of g_tt
        a, b = lo + (hi - lo) / 3.0, hi - (hi - lo) / 3.0
        ga, gb = (_h(ask, mu, np.array([a, b]), rg, with_gtt=True)[1]).tolist()
        if not (np.isfinite(ga) and np.isfinite(gb)):
            return k, (a if not np.isfinite(ga) else b)
        if ga < gb:
            hi = b
        else:
            lo = a
    middle = 0.5 * (lo + hi)
    smallest = float(_h(ask, mu, np.array([middle]), rg, with_gtt=True)[1][0])
    return (k, middle) if (not np.isfinite(smallest) or smallest < 1.0e-10) else None


@adapter(provides="gravity.shadow.diameter", requires=["gravity.static_metric"],
         assumes="light follows null geodesics of the theory's static metric, which is trusted down to its "
                 "photon sphere; the object lies inside the photon sphere (or, if there is none, fills the "
                 "region where the metric stops being static, and is dark); spin neglected")
def shadow_from_static_metric(ask, const, mu):
    c = const["c"]
    rg = float(mu) / (c * c)
    # Scan inwards from 1000 r_g; stop at the first radius where the metric is no longer static
    # (g_tt >= 0) or not finite.  The outermost local minimum of h is the photon sphere.
    r = rg * np.logspace(3.0, -3.0, 2401)
    h, gtt = _h(ask, mu, r, rg, with_gtt=True)
    touch = _touching_zero(ask, mu, r, gtt, rg)
    edge = None
    if touch is not None:
        k, r_zero = touch
        h[k if r[k] <= r_zero else k + 1:] = np.nan      # the metric is degenerate at r_zero: a boundary
        edge = float(_h(ask, mu, np.array([r_zero * (1.0 + 1.0e-7)]), rg)[0])   # h just outside it
    bad = np.flatnonzero(~np.isfinite(h))
    stop = bad[0] if bad.size else h.size
    hv = h[:stop]
    if hv.size < 3:
        raise ValueError("static metric is not usable anywhere between 1e-3 and 1e3 gravitational radii")
    inner = np.flatnonzero((hv[1:-1] <= hv[:-2]) & (hv[1:-1] < hv[2:])) + 1
    if inner.size == 0:
        if stop < h.size:
            # The metric stops being static (or finite) at a boundary and h only falls towards it:
            # a ray with b^2 below h(boundary) has no turning point outside and ends on the boundary.
            if edge is not None and np.isfinite(edge):
                return {"diameter_rg": 2.0 * float(np.sqrt(min(edge, hv[-1])))}
            lo, hi, value = r[stop], r[stop - 1], hv[-1]          # bracket the boundary, then close in
            for _ in range(3):
                fine = np.linspace(hi, lo, 201)
                hf = _h(ask, mu, fine, rg)
                ok = np.flatnonzero(np.isfinite(hf))
                last = int(ok[np.flatnonzero(np.diff(ok) > 1)[0]] if np.any(np.diff(ok) > 1) else ok[-1]) if ok.size else 0
                if not ok.size or last + 1 >= fine.size:
                    break
                hi, lo, value = fine[last], fine[last + 1], min(value, hf[last])
            return {"diameter_rg": 2.0 * float(np.sqrt(value))}
        return {"diameter_rg": 0.0}      # no photon sphere, no horizon: every ray escapes
    i = int(inner[0])
    for _ in range(2):                   # refine twice on a finer grid around the minimum
        fine = np.linspace(r[i - 1], r[i + 1], 201)
        hf = _h(ask, mu, fine, rg)
        j = int(np.nanargmin(hf))
        j = min(max(j, 1), fine.size - 2)
        r, i = fine, j
    hf = _h(ask, mu, r[i - 1:i + 2], rg)
    x = r[i - 1:i + 2] / rg
    a2, a1, a0 = np.polyfit(x - x[1], hf, 2)
    hmin = a0 - a1 * a1 / (4.0 * a2) if a2 > 0 else hf[1]
    return {"diameter_rg": 2.0 * float(np.sqrt(hmin))}
