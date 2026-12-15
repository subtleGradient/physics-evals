import numpy as np
import yaml

from pe import constants
from pe.evals import Eval as Base, Request

UNIT = 1.0e-10


class Eval(Base):

    def load(self):
        d = yaml.safe_load(self.data_path("redshift.yaml").read_text())
        self.mu = float(d["mu_earth"])
        r1, r2, alpha, sigma = [], [], [], []
        for row in d["measurements"]:
            if "eccentricity" in row:        # clock on an eccentric orbit: perigee against apogee
                a = float(row["radial_excursion"]) / (2.0 * float(row["eccentricity"]))
                r1.append(a * (1.0 - row["eccentricity"]))
                r2.append(a * (1.0 + row["eccentricity"]))
            else:                            # rocket: ground against apogee
                r1.append(float(d["r_earth"]))
                r2.append(float(d["r_earth"]) + float(row["altitude"]))
            alpha.append(float(row["alpha"]))
            sigma.append(float(row["sigma"]))
        self.r1, self.r2 = np.array(r1), np.array(r2)
        # The experiments publish alpha in  z = (1 + alpha) dU/c^2, with dU the Newtonian potential difference.
        c = constants.CODATA["c"][0]
        potential = self.mu / (c * c) * (1.0 / self.r1 - 1.0 / self.r2)
        self.y = potential * (1.0 + np.array(alpha)) / UNIT
        self.sigma = potential * np.array(sigma) / UNIT

    def requests(self):
        return [Request("clocks", "gravity.clock.redshift", mu=self.mu, r1=self.r1, r2=self.r2)]

    def model(self, answers):
        return np.asarray(answers["clocks"]["rate_difference"], dtype=float) / UNIT
