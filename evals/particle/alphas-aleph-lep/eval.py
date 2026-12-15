import numpy as np
import pandas as pd

from pe.evals import Eval as Base, Request

GEV = 1.602176634e-10        # joules; exact (elementary charge times 1e9)


class Eval(Base):
    """alpha_s at eight e+e- centre-of-mass energies from 91 to 206 GeV, from ALEPH event shapes."""

    def load(self):
        t = {k: v.to_numpy(dtype=float) for k, v in pd.read_csv(self.data_path("alphas_q.csv"), comment="#").items()}
        self.q = t["sqrt_s_GeV"] * GEV
        self.y = t["alpha_s"]
        # stat and sys1 (experimental): independent between energies.  sys2 (perturbative theory)
        # and sys3 (hadronisation model): each fully correlated between energies.
        cov = np.diag(t["stat"] ** 2 + t["sys1"] ** 2)
        for column in (t["sys2"], t["sys3"]):
            cov = cov + np.outer(column, column)
        self.cov = cov

    def requests(self):
        return [Request("alpha_s", "qcd.alpha_s", Q=self.q)]

    def model(self, answers):
        return answers["alpha_s"]["alpha_s"]
