"""Dispersion of gravitational waves: frequency dependence of the propagation lag (GWTC-3).

The LIGO-Virgo-KAGRA analysis lets the frequency component f of a signal travel at

    v(f)/c = 1 - A_alpha (h f)^(alpha-2) / 2      i.e.   lag(f) = A_alpha (h f)^(alpha-2) / 2,

for eight fixed exponents alpha, and bounds A_alpha for each sign separately (90%).  A lag
common to all frequencies is not observable in this test (it shifts the arrival time).

A theory answers with lag(f) on 25 frequencies, log-spaced from 20 to 500 Hz.  The eval
  1. fits lag(f) = constant + A * (h f)^(alpha-2) / 2 by least squares for each alpha,
  2. picks the alpha whose template describes the theory's curve best,
  3. scores chi2 = (A / sigma)^2 with sigma = (90% bound for the sign of A) / 1.645,
     the standard deviation of a half-normal with that 90% point.
A theory with no dispersion has A = 0 and chi2 = 0.  One data point.
"""
import numpy as np
import yaml

from pe.evals import Eval as Base, Request, Score

H_EV_S = 6.62607015e-34 / 1.602176634e-19      # Planck constant in eV s (both numbers exact by definition)
Z90 = 1.6448536269514722                       # 90% point of a half-normal, in standard deviations


class Eval(Base):
    def load(self):
        raw = yaml.safe_load(self.data_path("mdr_bounds.yaml").read_text(encoding="utf-8"))
        self.alpha = np.array([b["alpha"] for b in raw["bounds"]], dtype=float)
        self.pos = np.array([float(b["bound_positive"]) * float(b["scale"]) for b in raw["bounds"]])
        self.neg = np.array([float(b["bound_negative"]) * float(b["scale"]) for b in raw["bounds"]])
        lo, hi = raw["request_band_Hz"]
        self.f = np.logspace(np.log10(lo), np.log10(hi), int(raw["request_points"]))
        energy = H_EV_S * self.f                                        # eV
        self.templates = [0.5 * energy ** (a - 2.0) for a in self.alpha]
        # One data point: the dispersion amplitude of the best-matching template, measured as 0 within
        # its bound.  (y and sigma are placeholders in units of that bound; evaluate() does the scoring.)
        self.y = [0.0]
        self.sigma = [1.0]

    def fingerprint(self):
        import hashlib
        h = hashlib.sha256(super().fingerprint().encode())
        for a in (self.alpha, self.pos, self.neg):
            h.update(np.asarray(a, dtype=float).tobytes())
        return h.hexdigest()[:16]

    def requests(self):
        return [Request("lag", "gw.propagation.lag", f=self.f)]

    def evaluate(self, ask, which="all"):
        lag = np.asarray(self.answers(ask)["lag"]["lag"], dtype=float)
        if not np.all(np.isfinite(lag)):
            return Score(float("inf"), 1, info={"reason": "non-finite prediction"})
        d = lag - lag.mean()
        total = float(d @ d)
        if total == 0.0:
            return Score(0.0, 1, info={"dispersion": "none"})
        best = None
        for a, t, pos, neg in zip(self.alpha, self.templates, self.pos, self.neg):
            tc = t - t.mean()
            A = float(tc @ d) / float(tc @ tc)
            left = float(np.sum((d - A * tc) ** 2)) / total             # unexplained fraction of the curve
            if best is None or left < best["unexplained"]:
                sigma = float(pos if A > 0 else neg) / Z90
                best = {"alpha": float(a), "A_eV_power": A, "sigma": sigma, "unexplained": left}
        z = best["A_eV_power"] / best["sigma"]
        return Score(z * z, 1, info=best)

    def model(self, answers):   # not used (evaluate is overridden)
        raise NotImplementedError
