import numpy as np
import pandas as pd

from pe.evals import Eval as Base, Request

FM = 1.0e-15                 # metre per femtometre
FLOOR_FM = 0.02              # declared theory-independent uncertainty floor; see SOURCES.md


class Eval(Base):

    def load(self):
        t = pd.read_csv(self.data_path("radii.csv"), comment="#")
        self.Z, self.N = t["Z"].to_numpy(float), t["N"].to_numpy(float)
        self.y = t["r_fm"].to_numpy(float)                               # fm
        self.sigma = np.hypot(FLOOR_FM, t["unc_fm"].to_numpy(float))                   # floor and measurement in quadrature

    def requests(self):
        return [Request("r", "nucleus.charge_radius", Z=self.Z, N=self.N)]

    def model(self, answers):
        return np.asarray(answers["r"]["r_rms"], dtype=float) / FM
