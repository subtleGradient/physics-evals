"""Polarization content of compact-binary gravitational waves, from the GWTC-5.0 null-stream test.

The release gives, for each observing epoch, log10 Bayes factors B(X/T) of the hypotheses that
the signals are purely scalar (S), purely vector (V) or a mixture (VS, TS, TV, TVS), against
purely tensor (T).  Summed over epochs: S -19.5, V -6.4, VS -6.0; the mixtures containing T are
indistinguishable from T (|log10 B| < 1).

A theory answers with the fractions (f_T, f_V, f_S) of strain power in each class.  Score:

    chi2 = -2 ln 10 * (f_V * log10 B(V/T) + f_S * log10 B(S/T)),   floored at 0,   N = 1.

For a pure theory this is exactly -2 ln of the published likelihood ratio against pure tensor
(the Gaussian equivalent of a Bayes factor between hypotheses with equal parameter counts).  For a
mixture it is a linear interpolation in the non-tensor power fraction: the null-stream statistic
is quadratic in strain, so the evidence lost by a signal component the data do not contain grows
in proportion to that component's power.  That interpolation is the eval's own (SOURCES.md); the
release does not constrain definite mixtures, and its free-amplitude mixed hypotheses (TS, TV,
TVS) are not used in the score.  They are reported in Score.info.
"""
import json
import math

import numpy as np

from pe.evals import Eval as Base, Request, Score

KEYS = ("S", "V", "VS", "TS", "TV", "TVS")


class Eval(Base):
    def load(self):
        raw = json.loads(self.data_path("pol_log10_bayes_factors.json").read_text(encoding="utf-8"))
        epochs = [k for k in raw if not k.startswith("_")]
        self.log10B = {k: sum(raw[e]["log_bayes_factor"][k] for e in epochs) for k in KEYS}
        self.log10B_err = {k: math.sqrt(sum(raw[e]["log_bayes_factor_err"][k] ** 2 for e in epochs)) for k in KEYS}
        # One data point: the log-likelihood of the theory's mode content relative to pure tensor.
        # (y and sigma are placeholders; evaluate() does the scoring from the Bayes factors.)
        self.y = [0.0]
        self.sigma = [1.0]

    def fingerprint(self):
        import hashlib
        h = hashlib.sha256(super().fingerprint().encode())
        h.update(json.dumps([self.log10B, self.log10B_err], sort_keys=True).encode())
        return h.hexdigest()[:16]

    def requests(self):
        return [Request("pol", "gw.polarizations")]

    def evaluate(self, ask, which="all"):
        out = self.answers(ask)["pol"]
        f = np.array([out["tensor"], out["vector"], out["scalar"]], dtype=float)
        if not np.all(np.isfinite(f)) or np.any(f < 0) or f.sum() <= 0:
            return Score(float("inf"), 1, info={"reason": "fractions must be finite, non-negative and not all zero"})
        f = f / f.sum()
        chi2 = -2.0 * math.log(10.0) * (f[1] * self.log10B["V"] + f[2] * self.log10B["S"])
        return Score(max(chi2, 0.0), 1,
                     info={"fractions": {"tensor": float(f[0]), "vector": float(f[1]), "scalar": float(f[2])},
                           "log10_bayes_factor_vs_tensor": {k: round(v, 3) for k, v in self.log10B.items()},
                           "log10_bayes_factor_err": {k: round(v, 3) for k, v in self.log10B_err.items()}})

    def model(self, answers):   # not used (evaluate is overridden)
        raise NotImplementedError
