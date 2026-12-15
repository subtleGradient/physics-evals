import numpy as np
import pandas as pd

from pe.evals import Eval as Base, Request

MEV = 1.602176634e-13        # joule per MeV (exact: 1e6 * e)
MILLIBARN = 1.0e-31          # square metre per millibarn
FLOOR = 0.01                 # declared relative uncertainty floor; see SOURCES.md
FIT_BELOW_MEV = 10.0         # a fit may use T_lab <= 10 MeV; the score is on 11 to 30 MeV


class Eval(Base):

    def load(self):
        t = pd.read_csv(self.data_path("sgt.csv"), comment="#")
        self.T = t["T_lab_MeV"].to_numpy(float)
        self.y = t["sigma_mb"].to_numpy(float)                                   # mb
        self.sigma = np.hypot(FLOOR * self.y, t["half_range_mb"].to_numpy(float))
        self.fit_mask = self.T <= FIT_BELOW_MEV

    def requests(self):
        return [Request("np", "nucleon.np_total_cross_section", T_lab=self.T * MEV)]

    def model(self, answers):
        return np.asarray(answers["np"]["sigma"], dtype=float) / MILLIBARN
