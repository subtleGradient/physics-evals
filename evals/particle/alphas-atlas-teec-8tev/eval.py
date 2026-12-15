import numpy as np
import pandas as pd

from pe.evals import Eval as Base, Request

GEV = 1.602176634e-10        # joules; exact (elementary charge times 1e9)


class Eval(Base):
    """alpha_s(Q) at six scales between 0.41 and 0.81 TeV from ATLAS transverse energy-energy correlations at 8 TeV."""

    def load(self):
        t = {k: v.to_numpy(dtype=float) for k, v in pd.read_csv(self.data_path("alphas_q.csv"), comment="#").items()}
        self.q = t["Q_GeV"] * GEV
        self.y = t["alpha_s"]
        # Same treatment as the 13 TeV eval.  Independent between Q bins: experimental and
        # non-perturbative parts.  Fully correlated: scale variation and PDF.  Larger side of the
        # asymmetric scale uncertainty.
        scale = np.maximum(t["scale_plus"], t["scale_minus"])
        cov = np.diag(t["exp"] ** 2 + t["nonpert"] ** 2)
        for column in (scale, t["pdf"]):
            cov = cov + np.outer(column, column)
        self.cov = cov

    def requests(self):
        return [Request("alpha_s", "qcd.alpha_s", Q=self.q)]

    def model(self, answers):
        return answers["alpha_s"]["alpha_s"]
