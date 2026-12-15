import numpy as np
import pandas as pd

from pe.evals import Eval as Base, Request

GEV = 1.602176634e-10        # joules; exact (elementary charge times 1e9)
MILLIBARN = 1.0e-31          # square metres
PROTON = 2212                # PDG Monte Carlo number of the target


class Eval(Base):
    """Total pbar p cross-section at the CERN SppS and the Tevatron, 0.54-1.8 TeV."""

    def load(self):
        t = pd.read_csv(self.data_path("sigma_tot.csv"), comment="#")
        self.projectile = t["projectile"].to_numpy(dtype=int)
        self.sqrt_s = t["sqrt_s_GeV"].to_numpy(dtype=float) * GEV
        self.y = t["sigma_mb"].to_numpy(dtype=float)                       # millibarn
        # Statistical and systematic uncertainties in quadrature, independent between points.
        self.sigma = np.hypot(t["stat_mb"].to_numpy(dtype=float), t["sys_pct"].to_numpy(dtype=float) / 100.0 * self.y)

    def requests(self):
        return [Request(str(code), "hadron.total_cross_section", sqrt_s=self.sqrt_s[self.projectile == code],
                        projectile=int(code), target=PROTON) for code in sorted(set(self.projectile.tolist()))]

    def model(self, answers):
        m = np.empty_like(self.y)
        for code in set(self.projectile.tolist()):
            m[self.projectile == code] = np.asarray(answers[str(code)]["sigma_tot"]) / MILLIBARN
        return m
