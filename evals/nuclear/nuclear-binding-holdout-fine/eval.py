import numpy as np
import pandas as pd

from pe.evals import Eval as Base, Request

MEV = 1.602176634e-13        # joule per MeV (exact: 1e6 * e)
FLOOR_MEV = 0.5              # declared theory-independent uncertainty floor; see SOURCES.md


class Eval(Base):

    def load(self):
        t = pd.read_csv(self.data_path("binding.csv"), comment="#")
        self.Z, self.N = t["Z"].to_numpy(float), t["N"].to_numpy(float)
        self.y = t["B_keV"].to_numpy(float) / 1000.0                                   # MeV
        self.sigma = np.hypot(FLOOR_MEV, t["unc_keV"].to_numpy(float) / 1000.0)        # floor and measurement in quadrature

    def requests(self):
        return [Request("B", "nucleus.binding_energy", Z=self.Z, N=self.N)]

    def model(self, answers):
        return np.asarray(answers["B"]["B"], dtype=float) / MEV
