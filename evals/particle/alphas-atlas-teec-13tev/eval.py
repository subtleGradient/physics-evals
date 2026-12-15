import numpy as np
import pandas as pd

from pe.evals import Eval as Base, Request

GEV = 1.602176634e-10        # joules; exact (elementary charge times 1e9)


class Eval(Base):
    """alpha_s(Q) at ten scales between 0.65 and 2.1 TeV from ATLAS transverse energy-energy correlations."""

    def load(self):
        t = {k: v.to_numpy(dtype=float) for k, v in pd.read_csv(self.data_path("alphas_q.csv"), comment="#").items()}
        self.q = t["Q_GeV"] * GEV
        self.y = t["alpha_s"]
        # Independent between Q bins: experimental, non-perturbative tuning, modelling.
        # Fully correlated between bins: scale variation and PDF (the same calculation in every bin).
        # Asymmetric scale uncertainty: the larger side is used as a symmetric one (PDG practice).
        scale = np.maximum(t["scale_plus"], t["scale_minus"])
        cov = np.diag(t["exp"] ** 2 + t["nonpert"] ** 2 + t["modelling"] ** 2)
        for column in (scale, t["pdf"]):
            cov = cov + np.outer(column, column)
        self.cov = cov

    def requests(self):
        return [Request("alpha_s", "qcd.alpha_s", Q=self.q)]

    def model(self, answers):
        return answers["alpha_s"]["alpha_s"]
