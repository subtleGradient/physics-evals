import numpy as np
import pandas as pd

from pe.evals import Eval as Base, Request

GEV = 1.602176634e-10        # joules; exact (elementary charge times 1e9)


class Eval(Base):
    """R = sigma(e+e- -> hadrons)/sigma_pt at 175 energies in three windows between resonance regions."""

    def load(self):
        t = pd.read_csv(self.data_path("r_continuum.csv"), comment="#")
        self.sqrt_s = t["sqrt_s_GeV"].to_numpy(dtype=float) * GEV
        self.y = t["R"].to_numpy(dtype=float)
        # Statistical and point-to-point systematic uncertainties: independent.
        # Normalisation uncertainty: fully correlated between the points of one experiment.
        cov = np.diag(t["stat"].to_numpy(dtype=float) ** 2 + t["ptp_abs"].to_numpy(dtype=float) ** 2)
        norm = t["norm_pct"].to_numpy(dtype=float) / 100.0 * self.y
        same = t["experiment"].to_numpy()[:, None] == t["experiment"].to_numpy()[None, :]
        self.cov = cov + np.where(same, np.outer(norm, norm), 0.0)

    def requests(self):
        return [Request("R", "ee.hadron_ratio", sqrt_s=self.sqrt_s)]

    def model(self, answers):
        return answers["R"]["R"]
