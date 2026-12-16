#| import math
#| import numpy as np
#| from scipy.integrate import quad
#| from scipy.interpolate import BSpline
#| from scipy.linalg import eigh
#| from scipy.special import eval_genlaguerre, gammaln
#| _ORDER = 8
#| _R_MIN = 0.003
#| _KNOTS_PER_EFOLD = 7
#| _CACHE = {}
#|
#| def _lyman_sum(weight):
#|     n = np.arange(2.0, 400000.0)
#|     strength = np.exp(math.log(2 ** 8 / 3) + 5 * np.log(n) + (2 * n - 4) * np.log(n - 1) - (2 * n + 4) * np.log(n + 1))
#|     omega = 1 - 1 / n ** 2
#|     discrete = float(np.sum(strength * weight(omega)))
#|     last = n[-1]
#|     discrete += float(strength[-1] * last ** 3 / (2 * last ** 2) * weight(1.0))
#|
#|     def continuum(x):
#|         k = x / (1 - x)
#|         density = 2 ** 7 / 3 * (1 + k * k) ** (-4) * math.exp(-4 / k * math.atan(k)) / -math.expm1(-2 * math.pi / k)
#|         return density * weight(1 + k * k) * 2 * k / (1 - x) ** 2
#|     return discrete + quad(continuum, 0, 1, epsabs=0, epsrel=1e-13, limit=400)[0]
#|
#| def _ground_state():
#|     if '1s' not in _CACHE:
#|         _CACHE['1s'] = _lyman_sum(lambda w: w * w * np.log(w)) / _lyman_sum(lambda w: w * w)
#|     return _CACHE['1s']
#|
#| def _radial(n, l, r):
#|     rho = 2 * r / n
#|     norm = math.sqrt((2 / n) ** 3 * math.exp(gammaln(n - l) - gammaln(n + l + 1)) / (2 * n))
#|     laguerre = eval_genlaguerre(n - l - 1, 2 * l + 1, rho)
#|     d_laguerre = -eval_genlaguerre(n - l - 2, 2 * l + 2, rho) if n - l > 1 else 0 * rho
#|     envelope = norm * np.exp(-rho / 2)
#|     big_r = envelope * rho ** l * laguerre
#|     d_big_r = envelope * (rho ** l * (d_laguerre - laguerre / 2) + (l * rho ** (l - 1) * laguerre if l else 0)) * 2 / n
#|     return (r * big_r, big_r + r * d_big_r)
#|
#| class _Box:
#|
#|     def __init__(self, r_max):
#|         intervals = int(_KNOTS_PER_EFOLD * math.log(r_max / _R_MIN))
#|         grid = np.concatenate([[0.0], np.geomspace(_R_MIN, r_max, intervals)])
#|         knots = np.concatenate([[0.0] * (_ORDER - 1), grid, [r_max] * (_ORDER - 1)])
#|         count = len(knots) - _ORDER
#|         nodes, weights = np.polynomial.legendre.leggauss(_ORDER + 2)
#|         lower, upper = (grid[:-1], grid[1:])
#|         self.r = ((upper - lower)[:, None] / 2 * nodes[None, :] + (upper + lower)[:, None] / 2).ravel()
#|         self.w = ((upper - lower)[:, None] / 2 * weights[None, :]).ravel()
#|         basis = np.zeros((count, self.r.size))
#|         slope = np.zeros_like(basis)
#|         for index in range(count):
#|             coefficients = np.zeros(count)
#|             coefficients[index] = 1
#|             spline = BSpline(knots, coefficients, _ORDER - 1, extrapolate=False)
#|             basis[index] = np.nan_to_num(spline(self.r))
#|             slope[index] = np.nan_to_num(spline.derivative()(self.r))
#|         self.basis, slope = (basis[1:-1], slope[1:-1])
#|         self.overlap = self.basis * self.w @ self.basis.T
#|         self.kinetic = slope * self.w @ slope.T / 2
#|         self.coulomb = self.basis * (self.w / self.r) @ self.basis.T
#|         self.centrifugal = self.basis * (self.w / self.r ** 2) @ self.basis.T
#|         self.spectra = {}
#|
#|     def spectrum(self, l):
#|         if l not in self.spectra:
#|             self.spectra[l] = eigh(self.kinetic + l * (l + 1) / 2 * self.centrifugal - self.coulomb, self.overlap)
#|         return self.spectra[l]
#|
#|     def log_sum(self, n, l):
#|         u, du = _radial(n, l, self.r)
#|         total = 0.0
#|         for l_mid, weight, source in ((l + 1, (l + 1) / (2 * l + 1), du - (l + 1) * u / self.r), (l - 1, l / (2 * l + 1), du + l * u / self.r)):
#|             if l_mid < 0:
#|                 continue
#|             energies, vectors = self.spectrum(l_mid)
#|             amplitude = vectors.T @ (self.basis @ (self.w * source))
#|             gap = energies + 1 / (2 * n * n)
#|             total += weight * float(np.sum(amplitude ** 2 * gap * np.log(np.abs(2 * gap))))
#|         return total * n ** 3 / 2
#|
#| def bethe_logarithm(n, l):
#|     if (n, l) == (1, 0):
#|         return _ground_state()
#|     if (n, l) not in _CACHE:
#|         shell = max(4, 2 ** math.ceil(math.log2(n)))
#|         if ('box', shell) not in _CACHE:
#|             _CACHE['box', shell] = _Box(50 + 8 * shell * shell)
#|         box = _CACHE['box', shell]
#|         value = box.log_sum(n, l)
#|         if l == 0:
#|             value += _ground_state() - box.log_sum(1, 0)
#|         _CACHE[n, l] = value
#|     return _CACHE[n, l]
