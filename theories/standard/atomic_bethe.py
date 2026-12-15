"""Bethe logarithms of hydrogenic levels, computed rather than tabulated.

The leading radiative shift of a bound electron (Bethe 1947) contains the
average excitation energy

    ln k0(n, l) = (n^3 / 2 Z^4)  sum_m |<n l| p |m>|^2 (E_m - E_n) ln( |E_m - E_n| / (Z^2 Ry) )

(atomic units; the sum runs over all bound and continuum states).  It does not
depend on Z, so it is computed for Z = 1.

Method.  With A = H - E_n and v = p|n l> (one radial function per channel
l' = l -+ 1), the identity  x ln x = int_0^inf dk [ x/(1+k) - 1 + k/(x+k) ]
turns the sum into an integral over k of the resolvent <v| (A + k)^-1 |v>,
which is obtained by solving the radial inhomogeneous equation in a B-spline
basis on a grid that is exponential near the nucleus (the sum converges only
at energies ~ 1e10 Ry, i.e. distances ~ 1e-5 a0) and uniform outside.  States
m <= n of the channel, for which x <= 0, are known in closed form and are
projected out and summed by hand.  Beyond k_max the known asymptotic form of
the resolvent for s states, k w(k) = P - D/k + 2 sqrt(2) Z D k^(-3/2) + ...,
is integrated analytically.  Accuracy: about 1e-6 absolute for n <= 12
(checked against the literature values while writing; none is stored here).
"""
import math

import numpy as np
from scipy.linalg.lapack import dgbsv

ORDER = 8            # B-spline order
R_FIRST = 2.0e-7     # first knot (Bohr radii / Z)
GROWTH = 0.35        # geometric growth of the knot spacing near the nucleus
K_MIN = 1.0e-5                 # below this the integrand is constant to rounding (all level gaps are larger)
K_MAX_S, K_MAX_OTHER = 1.0e10, 1.0e6    # s states have a k^(-3/2) tail, the others fall off faster
PANEL, PANEL_POINTS = 2.0, 6

_grids, _values = {}, {}


def _poly_integral(c, a, shift=0):
    """integral_0^inf sum_q c[q] r^(q - shift) exp(-a r) dr"""
    return sum(cq * math.factorial(q - shift) / a ** (q - shift + 1) for q, cq in enumerate(c) if cq != 0.0)


def _poly_value(c, x, shift=0):
    return np.polyval(c[::-1], x) / x ** shift


def radial_function(n, l):
    """u_nl(r) = sum_q c[q] r^q exp(-r/n), normalised to integral u^2 dr = 1 (Z = 1, atomic units)."""
    k, a = n - l - 1, 2 * l + 1
    c = np.zeros(n + 1)
    for i in range(k + 1):
        c[l + 1 + i] = (-1) ** i * math.comb(k + a, k - i) / math.factorial(i) * (2.0 / n) ** i
    return c / math.sqrt(_poly_integral(np.convolve(c, c), 2.0 / n))


def _bsplines(t, order, x):
    """All B-splines of the given order on knots t, and their derivatives, at the points x (Cox-de Boor)."""
    t = np.asarray(t)
    b = ((x[:, None] >= t[None, :-1]) & (x[:, None] < t[None, 1:])).astype(float)
    db = None
    for k in range(2, order + 1):
        count = len(t) - k
        d1, d2 = t[k - 1:k - 1 + count] - t[:count], t[k:k + count] - t[1:1 + count]
        inv1 = np.divide(1.0, d1, out=np.zeros_like(d1), where=d1 > 0)
        inv2 = np.divide(1.0, d2, out=np.zeros_like(d2), where=d2 > 0)
        left, right = b[:, :count], b[:, 1:count + 1]
        db = (k - 1) * (left * inv1 - right * inv2)
        b = (x[:, None] - t[None, :count]) * inv1 * left + (t[None, k:k + count] - x[:, None]) * inv2 * right
    return b, db


def _banded(a, kd):
    n = a.shape[0]
    ab = np.zeros((2 * kd + 1, n))
    for d in range(-kd, kd + 1):
        ab[kd - d, max(d, 0):n + min(d, 0)] = np.diagonal(a, d)
    return ab


class _Grid:
    """Galerkin matrices of the radial problem with u(0) = u(R) = 0."""

    def __init__(self, n):
        radius, h_max = 3 * n * n + 30 * n, 0.5 * n
        pts = [0.0, R_FIRST]
        while pts[-1] < radius:
            pts.append(pts[-1] + min(GROWTH * pts[-1], h_max))
        pts = np.array(pts)
        knots = np.concatenate([[0.0] * (ORDER - 1), pts, [pts[-1]] * (ORDER - 1)])
        xg, wg = np.polynomial.legendre.leggauss(ORDER + 2)
        lo, hi = pts[:-1], pts[1:]
        self.x = (0.5 * (hi - lo)[:, None] * xg[None, :] + 0.5 * (hi + lo)[:, None]).ravel()
        self.w = (0.5 * (hi - lo)[:, None] * wg[None, :]).ravel()
        b, db = _bsplines(knots, ORDER, self.x)
        self.b, db = b[:, 1:-1], db[:, 1:-1]
        self.kd = ORDER - 1
        weighted = lambda f, g, weight: _banded(f.T @ (weight[:, None] * g), self.kd)
        self.s = weighted(self.b, self.b, self.w)
        self.t = 0.5 * weighted(db, db, self.w)
        self.c1 = weighted(self.b, self.b, self.w / self.x)
        self.c2 = weighted(self.b, self.b, self.w / self.x ** 2)


def bethe_log(n, l):
    n, l = int(n), int(l)
    if (n, l) in _values:
        return _values[(n, l)]
    if n not in _grids:
        _grids[n] = _Grid(n)
    grid = _grids[n]
    x, w = grid.x, grid.w
    e_n = -0.5 / n ** 2
    decay = np.exp(-x / n)
    u = radial_function(n, l)
    tg, wg = np.polynomial.legendre.leggauss(PANEL_POINTS)
    edges = np.arange(math.log(K_MIN), math.log(K_MAX_S if l == 0 else K_MAX_OTHER) + PANEL, PANEL)
    half, mid = 0.5 * (edges[1:] - edges[:-1]), 0.5 * (edges[1:] + edges[:-1])
    ks = np.exp((half[:, None] * tg[None, :] + mid[:, None]).ravel())
    wk = (half[:, None] * wg[None, :]).ravel() * ks
    k_lo, k_hi = math.exp(edges[0]), math.exp(edges[-1])
    total = 0.0
    for lp in (l - 1, l + 1):
        if lp < 0:
            continue
        angular = max(l, lp) / (2 * l + 1)
        s = -(l + 1) if lp == l + 1 else l
        # v = (d/dr + s/r) u = sum_q v[q] r^q exp(-r/n)
        v = np.zeros(n + 1)
        for q, cq in enumerate(u):
            if cq != 0.0:
                v[q - 1] += (q + s) * cq
                v[q] -= cq / n
        # g = (H_lp - E_n) v = sum_q g[q] r^(q-2) exp(-r/n)
        g = np.zeros(n + 3)
        for q, cq in enumerate(v):
            g[q] += (-0.5 * q * (q - 1) + 0.5 * lp * (lp + 1)) * cq
            g[q + 1] += (q / n - 1.0) * cq
            g[q + 2] += (-0.5 / n ** 2 - e_n) * cq
        p = _poly_integral(np.convolve(v, v), 2.0 / n)
        d = _poly_integral(np.convolve(v, g), 2.0 / n, shift=2)
        d_all = d
        fv = _poly_value(v, x) * decay
        fg = _poly_value(g, x, shift=2) * decay
        below = 0.0
        for m in range(lp + 1, n):
            um = radial_function(m, lp)
            rm = _poly_integral(np.convolve(um, v), 1.0 / m + 1.0 / n)
            xm = -0.5 / m ** 2 - e_n
            fm = _poly_value(um, x) * np.exp(-x / m)
            below += rm * rm * xm * math.log(2.0 * abs(xm))
            p -= rm * rm
            d -= rm * rm * xm
            fv = fv - rm * fm
            fg = fg - rm * xm * fm
        bv, bg = grid.b.T @ (w * fv), grid.b.T @ (w * fg)
        h = grid.t + 0.5 * lp * (lp + 1) * grid.c2 - grid.c1
        kd = grid.kd
        matrix = np.zeros((3 * kd + 1, h.shape[1]))          # LAPACK band storage with room for pivoting
        integral = (d - p) * k_lo
        for k, weight in zip(ks, wk):
            matrix[kd:] = h + (k - e_n) * grid.s
            if k < 1.0:
                integrand = d / (1.0 + k) - p + k * (bv @ dgbsv(kd, kd, matrix, bv)[2])
            else:       # the same quantity, written without cancellation at large k
                integrand = (bg @ dgbsv(kd, kd, matrix, bg)[2] - d / (1.0 + k)) / k
            integral += weight * integrand
        integral -= d * math.log1p(1.0 / k_hi)
        if l == 0:
            integral += 2.0 * 2.0 * math.sqrt(2.0) * d_all / math.sqrt(k_hi)
        total += angular * (math.log(2.0) * d + below + integral)
    _values[(n, l)] = total * n ** 3 / 2.0
    return _values[(n, l)]
