"""Eval base classes.  An eval owns a question, the data that answer it, and the scoring."""
from __future__ import annotations

import hashlib
import importlib.util
import math
from pathlib import Path

import numpy as np
import yaml
from scipy import linalg, stats

from .theory import TheoryDeclined

ROOT = Path(__file__).resolve().parent.parent


class Request:
    """One question put to a theory: a capability and its inputs, all in SI."""

    def __init__(self, key, capability, **inputs):
        self.key, self.capability, self.inputs = key, capability, inputs


class Score:
    def __init__(self, chi2, n, k_nuisance=0, info=None, k_local=0):
        self.chi2 = float(chi2) if np.isfinite(chi2) else float("inf")
        self.n = int(n)
        self.k_nuisance = int(k_nuisance)
        self.k_local = int(k_local)          # theory parameters the eval fitted per object
        self.info = info or {}

    @property
    def distance(self):
        """Root-mean-square misfit in units of the data's own uncertainty; 1 is 'as good as the data'."""
        return math.sqrt(self.chi2 / max(self.n, 1)) if math.isfinite(self.chi2) else float("inf")

    def p_value(self, k_fitted=0):
        dof = max(self.n - self.k_nuisance - self.k_local - k_fitted, 1)
        return float(stats.chi2.sf(self.chi2, dof)) if math.isfinite(self.chi2) else 0.0


class Eval:
    """Subclass in evals/<domain>/<id>/eval.py as 'class Eval(pe.evals.Eval)'.

    The usual eval only defines load(), requests() and model().  The base class
    does Gaussian scoring with an optional full covariance, optional nuisance
    directions that every theory gets for free (profiled analytically), and an
    optional fit mask (points a fit may use; the rest are the score).
    """

    pass_p = 1.0e-3      # a theory passes when its p-value is at least this

    def __init__(self, directory):
        self.dir = Path(directory)
        self.meta = yaml.safe_load((self.dir / "eval.yaml").read_text(encoding="utf-8"))
        self.id = self.meta["id"]
        if self.id != self.dir.name:
            raise ValueError(f"{self.dir}: eval id {self.id!r} must equal the directory name")
        self.domain = self.dir.parent.name
        self.title = self.meta.get("title", self.id)
        self.split = self.meta.get("split", "test")          # 'train': theories may fit parameters here
        self.reference = self.meta.get("reference")           # theory label expected to pass, or None (open)
        self.pass_p = float(self.meta.get("pass_p", type(self).pass_p))
        # partial: true lets a theory answer NaN for points it does not cover; it is then scored
        # on the rest, and its skill is multiplied by the fraction covered.
        self.partial = bool(self.meta.get("partial", False))
        self.y = self.sigma = self.cov = self.nuisance = self.fit_mask = None
        self.load()
        self._prepare()

    # -- to implement -------------------------------------------------------
    def load(self):
        """Set self.y and self.sigma or self.cov (and optionally self.nuisance, self.fit_mask)."""
        raise NotImplementedError

    def requests(self):
        """The questions, as a list of Request.  Inputs only: never the observed values."""
        raise NotImplementedError

    def model(self, answers):
        """Predictions aligned with self.y, from {request key: outputs dict}."""
        raise NotImplementedError

    # -- machinery ----------------------------------------------------------
    def data_path(self, name):
        return self.dir / "data" / name

    def _prepare(self):
        self.y = np.atleast_1d(np.asarray(self.y, dtype=float))
        n = self.y.size
        if self.cov is not None:
            self.cov = np.asarray(self.cov, dtype=float)
            if self.cov.shape != (n, n):
                raise ValueError(f"{self.id}: cov shape {self.cov.shape} does not match {n} data points")
        else:
            self.sigma = np.broadcast_to(np.asarray(self.sigma, dtype=float), (n,)).copy()
            if not np.all(self.sigma > 0):
                raise ValueError(f"{self.id}: sigma must be positive")
        if self.nuisance is not None:
            self.nuisance = np.asarray(self.nuisance, dtype=float).reshape(n, -1)
        self._solvers = {}

    def _solver(self, mask_key):
        """Whitening operator for the selected points (all / fit / holdout)."""
        if mask_key not in self._solvers:
            if mask_key == "all" or self.fit_mask is None:
                idx = np.arange(self.y.size)
            elif mask_key == "fit":
                idx = np.flatnonzero(self.fit_mask)
            else:
                idx = np.flatnonzero(~np.asarray(self.fit_mask, dtype=bool))
            if self.cov is not None:
                chol = linalg.cholesky(self.cov[np.ix_(idx, idx)], lower=True)
                whiten = lambda v, chol=chol: linalg.solve_triangular(chol, v, lower=True)
            else:
                s = self.sigma[idx]
                whiten = lambda v, s=s: (v.T / s).T
            self._solvers[mask_key] = (idx, whiten)
        return self._solvers[mask_key]

    def chi2(self, m, which="all", extra_cov=None):
        """Chi-squared of predictions m.  extra_cov (full size) is added to the data covariance:
        the harness uses it for the uncertainty of parameters that were fitted on other evals."""
        m = np.atleast_1d(np.asarray(m, dtype=float))
        if m.shape != self.y.shape:
            raise ValueError(f"{self.id}: model() returned shape {m.shape}, data have {self.y.shape}")
        idx, whiten = self._solver(which)
        if extra_cov is not None:
            base = self.cov[np.ix_(idx, idx)] if self.cov is not None else np.diag(self.sigma[idx] ** 2)
            chol = linalg.cholesky(base + extra_cov[np.ix_(idx, idx)], lower=True)
            whiten = lambda v, chol=chol: linalg.solve_triangular(chol, v, lower=True)
        self.last_model, self.last_index = m, idx          # for 'pe explain'
        finite = np.isfinite(m[idx])
        if not np.all(finite):
            if not self.partial or not np.any(finite):
                return Score(float("inf"), idx.size, info={"reason": "non-finite prediction"})
            return self._partial_chi2(m, idx[finite], idx.size)
        r = whiten(self.y[idx] - m[idx])
        chi2, k = float(r @ r), 0
        if self.nuisance is not None:
            a = whiten(self.nuisance[idx])
            coef, *_ = np.linalg.lstsq(a, r, rcond=None)
            r = r - a @ coef
            chi2, k = float(r @ r), int(np.linalg.matrix_rank(a))
            return Score(chi2, idx.size, k, info={"nuisance": [float(c) for c in coef]})
        return Score(chi2, idx.size, k)

    def _partial_chi2(self, m, covered, total):
        """Score on the covered points only (their own covariance block)."""
        if self.cov is not None:
            chol = linalg.cholesky(self.cov[np.ix_(covered, covered)], lower=True)
            whiten = lambda v: linalg.solve_triangular(chol, v, lower=True)
        else:
            whiten = lambda v: (v.T / self.sigma[covered]).T
        r = whiten(self.y[covered] - m[covered])
        k, info = 0, {"coverage": covered.size / total}
        if self.nuisance is not None:
            a = whiten(self.nuisance[covered])
            coef, *_ = np.linalg.lstsq(a, r, rcond=None)
            r = r - a @ coef
            k, info["nuisance"] = int(np.linalg.matrix_rank(a)), [float(c) for c in coef]
        self.last_index = covered
        return Score(float(r @ r), covered.size, k, info=info)

    def answers(self, ask):
        return {q.key: ask(q.capability, q.inputs) for q in self.requests()}

    def evaluate(self, ask, which="all"):
        """Score a theory.  'ask(capability, inputs, extra_params=None)' questions it in SI.

        Override for evals that need an inner loop (for example per-object parameters)."""
        return self.chi2(self.model(self.answers(ask)), which)

    def evaluate_theory(self, theory, which="all"):
        """Entry point used by the harness.  Override (instead of evaluate) when the eval must
        see the theory's per-object parameters: theory.object_parameters() lists them, and
        theory.call(capability, inputs, extra_params={...}) sets them for one question.
        Report how many were fitted through Score(k_local=...)."""
        return self.evaluate(theory.call, which)

    def null_distance(self):
        """Distance of the prediction 'zero everywhere' from the data, or None if that is
        meaningless for this eval (override and return None when y is not a physical amount)."""
        if type(self).evaluate is not Eval.evaluate or type(self).evaluate_theory is not Eval.evaluate_theory:
            return None            # custom scoring: self.y need not be the scored quantity
        saved = getattr(self, "last_model", None), getattr(self, "last_index", None)
        try:
            return self.chi2(np.zeros_like(self.y)).distance
        finally:
            self.last_model, self.last_index = saved

    def capabilities(self):
        return sorted({q.capability for q in self.requests()})

    def fingerprint(self):
        """Changes when the question or the data change; keys the noise baseline cache."""
        h = hashlib.sha256()
        h.update(self.y.tobytes())
        h.update((self.cov if self.cov is not None else self.sigma).tobytes())
        for q in self.requests():
            h.update(q.capability.encode())
            for k in sorted(q.inputs):
                h.update(k.encode())
                h.update(np.asarray(q.inputs[k], dtype=float).tobytes())
        return h.hexdigest()[:16]


def discover(root=None):
    base = Path(root or ROOT) / "evals"
    return sorted(p.parent for p in base.glob("*/*/eval.yaml"))


def load(directory) -> Eval:
    directory = Path(directory)
    module_spec = importlib.util.spec_from_file_location(f"pe_eval_{directory.name.replace('-', '_')}",
                                                        directory / "eval.py")
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    return module.Eval(directory)


def load_all(root=None, only=None):
    out = []
    for directory in discover(root):
        if only and not any(token in f"{directory.parent.name}/{directory.name}" for token in only):
            continue
        out.append(load(directory))
    return out
