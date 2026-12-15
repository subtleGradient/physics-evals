"""Shared machinery for binary-pulsar evals: post-Keplerian observables with the two masses as
eval-owned nuisance parameters.

A pulsar-timing fit yields Keplerian elements (Pb, e, x) and several post-Keplerian numbers.  The
two masses are not measured independently.  For each theory the eval therefore

  1. asks binary.post_keplerian on a coarse grid of trial masses (one request),
  2. refines the best grid points by Levenberg-Marquardt (a handful of small requests),
  3. reports the minimum chi-squared over the masses, with k_nuisance = 2.

The procedure never looks at how the theory computes anything, and it is the same for every
theory.  Observables with asymmetric published errors are scored with a split normal: the upper
error bar applies when the prediction lies above the measurement, the lower when below.

The observable 'mass_ratio' (when present) is not asked of the theory: it is the ratio of the two
projected semi-major axes, which equals m1/m2 to first post-Newtonian order in any theory with a
conserved total momentum; the eval compares it directly with mu1/mu2.
"""
from __future__ import annotations

import math

import numpy as np
import yaml

from pe.evals import Eval as Base, Request, Score

DAY = 86400.0
JULIAN_YEAR = 365.25 * DAY
DEG = math.pi / 180.0
# What each unit string in the data files means in SI.
UNITS = {"deg/yr": DEG / JULIAN_YEAR, "ms": 1.0e-3, "us": 1.0e-6, "s": 1.0, "1": 1.0, "s/s": 1.0}
OUTPUTS = ("omega_dot", "gamma", "pb_dot", "shapiro_r", "shapiro_s", "delta_theta",
           "spin_precession_1", "spin_precession_2")
BIG = 1.0e9        # residual (in sigma) assigned to a non-finite prediction while searching


class PostKeplerianEval(Base):
    DATA = "system.yaml"
    GRID = np.arange(0.40, 3.2001, 0.05)         # trial masses, solar units

    def load(self):
        raw = yaml.safe_load(self.data_path(self.DATA).read_text(encoding="utf-8"))
        self.gm_sun = float(raw["gm_sun_nominal_m3_s2"])
        kep = raw["keplerian"]
        self.Pb = float(kep["Pb_day"]) * DAY
        self.e = float(kep["e"])
        self.x = float(kep["x_s"])
        self.names, y, up, down = [], [], [], []
        for obs in raw["observables"]:
            if obs["name"] not in OUTPUTS + ("mass_ratio",):
                raise ValueError(f"{self.id}: unknown observable {obs['name']}")
            unit = UNITS[obs["unit"]]
            self.names.append(obs["name"])
            y.append(float(obs["value"]) * unit)
            up.append(float(obs["sigma_plus"]) * unit)
            down.append(float(obs["sigma_minus"]) * unit)
        self.y = np.array(y)
        self.up, self.down = np.array(up), np.array(down)
        self.sigma = 0.5 * (self.up + self.down)          # for the record; scoring uses up/down

    # A representative request (capability discovery, integrity probes, fingerprint).
    def requests(self):
        m = self.gm_sun * np.array([1.2, 1.4, 1.6])
        return [Request("pk", "binary.post_keplerian", Pb=self.Pb, e=self.e, x=self.x, mu1=m, mu2=m[::-1].copy())]

    def model(self, answers):
        raise NotImplementedError("scored through evaluate(): the masses are solved for")

    # -- the mass solve ------------------------------------------------------------------
    def _predict(self, ask, m):
        """Predictions (k, n_obs) for trial masses m (k, 2) in solar units."""
        m = np.atleast_2d(np.asarray(m, dtype=float))
        out = ask("binary.post_keplerian", {"Pb": self.Pb, "e": self.e, "x": self.x,
                                            "mu1": self.gm_sun * m[:, 0], "mu2": self.gm_sun * m[:, 1]})
        cols = []
        for name in self.names:
            cols.append(m[:, 0] / m[:, 1] if name == "mass_ratio" else np.asarray(out[name], dtype=float))
        return np.stack(cols, axis=1)

    def _residuals(self, ask, m):
        p = self._predict(ask, m)
        d = p - self.y
        z = d / np.where(d > 0, self.up, self.down)
        finite = np.isfinite(z)
        return np.where(finite, z, BIG), finite

    def _refine(self, ask, start):
        """Levenberg-Marquardt in (m1, m2) with a central-difference Jacobian (one request per step)."""
        m = np.array(start, dtype=float)
        h = 1.0e-6
        z, _ = self._residuals(ask, m)
        z = z[0]
        best = float(z @ z)
        lam = 1.0e-3
        for _ in range(80):
            pts = np.array([m + [h, 0], m - [h, 0], m + [0, h], m - [0, h]])
            zz, _ = self._residuals(ask, pts)
            J = np.stack([(zz[0] - zz[1]) / (2 * h), (zz[2] - zz[3]) / (2 * h)], axis=1)
            g, H = J.T @ z, J.T @ J
            improved = False
            for _ in range(12):
                try:
                    step = -np.linalg.solve(H + lam * np.diag(np.diag(H)) + 1e-300 * np.eye(2), g)
                except np.linalg.LinAlgError:
                    break
                trial = m + step
                if np.all(trial > 0.05) and np.all(trial < 10.0):
                    zt, _ = self._residuals(ask, trial)
                    value = float(zt[0] @ zt[0])
                    if value < best:
                        gain = best - value
                        m, z, best, lam, improved = trial, zt[0], value, max(lam / 5.0, 1e-12), True
                        break
                lam *= 7.0
            if not improved or gain < 1.0e-10 * max(best, 1.0) or float(np.max(np.abs(step))) < 1.0e-12:
                break
        return m, best

    def evaluate(self, ask, which="all"):
        g1, g2 = np.meshgrid(self.GRID, self.GRID, indexing="ij")
        grid = np.stack([g1.ravel(), g2.ravel()], axis=1)
        z, _ = self._residuals(ask, grid)
        chi2 = np.einsum("ij,ij->i", z, z)
        starts = [grid[i] for i in np.argsort(chi2)[:3]]
        m, best = min((self._refine(ask, s) for s in starts), key=lambda t: t[1])
        z, finite = self._residuals(ask, m)
        info = {"m1_Msun": float(m[0]), "m2_Msun": float(m[1]),
                "pulls": {name: (float(v) if ok else None) for name, v, ok in zip(self.names, z[0], finite[0])},
                "note": "masses are eval-owned nuisance parameters (k_nuisance = 2); pull = (prediction - "
                        "measurement) / sigma"}
        if not np.all(finite):
            info["reason"] = "non-finite prediction for " + ", ".join(n for n, ok in zip(self.names, finite[0]) if not ok)
            return Score(float("inf"), self.y.size, k_nuisance=2, info=info)
        return Score(best, self.y.size, k_nuisance=2, info=info)

