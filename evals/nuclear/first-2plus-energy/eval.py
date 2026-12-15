import numpy as np
import pandas as pd

from pe.evals import Eval as Base, Request

KEV = 1.602176634e-16        # joule per keV (exact: 1e3 * e)
FLOOR_DEX = 0.1              # declared theory-independent uncertainty floor on log10(E); see SOURCES.md


class Eval(Base):

    def load(self):
        t = pd.read_csv(self.data_path("e2plus.csv"), comment="#")
        self.Z, self.N = t["Z"].to_numpy(float), t["N"].to_numpy(float)
        E = t["E_keV"].to_numpy(float)
        unc = t["unc_keV"].fillna(0.0).to_numpy(float)
        self.y = np.log10(E)                                           # log10(E / keV)
        self.sigma = np.hypot(FLOOR_DEX, unc / E / np.log(10.0))       # floor and measurement in quadrature
        self.fit_mask = (t["half"] == "even").to_numpy()               # fits use this half; the score is on the other

    def requests(self):
        return [Request("E", "nucleus.first_2plus_energy", Z=self.Z, N=self.N)]

    def model(self, answers):
        E = np.asarray(answers["E"]["E"], dtype=float) / KEV
        return np.log10(np.where(E > 0, E, np.nan))                    # a non-positive energy is no prediction
