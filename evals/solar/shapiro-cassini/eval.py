import numpy as np
import yaml

from pe import constants
from pe.evals import Eval as Base, Request

MICROSECOND = 1.0e-6


def log_slope(b, delay):
    """Least-squares slope of the delay against ln(b): seconds per e-fold of impact parameter."""
    x = np.log(b)
    x = x - x.mean()
    return float(x @ (delay - delay.mean()) / (x @ x))


class Eval(Base):

    def load(self):
        d = yaml.safe_load(self.data_path("cassini.yaml").read_text())
        self.mu = float(d["mu_sun"])
        self.r_emit = float(d["earth_distance_au"]) * float(d["au"])
        self.r_recv = float(d["spacecraft_distance_au"]) * float(d["au"])
        self.b = float(d["closest_approach_rsun"]) * float(d["r_sun"]) * 2.0 ** np.arange(
            int(d["impact_parameter_doublings"]) + 1)
        # The experiment is published as a scale factor (1 + gamma)/2 on the post-Newtonian
        # delay model (Will 2014 Eq. 62).  Evaluate that model with gamma = 1 on this geometry.
        c = constants.CODATA["c"][0]
        le, lr = np.sqrt(self.r_emit ** 2 - self.b ** 2), np.sqrt(self.r_recv ** 2 - self.b ** 2)
        near = self.b ** 2 / (self.r_emit + le) + self.b ** 2 / (self.r_recv + lr)
        einstein = 2.0 * self.mu / c ** 3 * np.log((self.r_emit + self.r_recv + le + lr) / near)
        slope = log_slope(self.b, einstein) / MICROSECOND           # about -19.7 microseconds per e-fold
        g = d["gamma_minus_1"]
        self.y = [slope * (1.0 + 0.5 * g["value"])]
        self.sigma = [abs(slope) * 0.5 * g["sigma"]]

    def requests(self):
        return [Request("conjunction", "gravity.light.time_delay", mu=self.mu, r_emit=self.r_emit,
                        r_recv=self.r_recv, b=self.b)]

    def model(self, answers):
        return [log_slope(self.b, np.asarray(answers["conjunction"]["delay"], dtype=float)) / MICROSECOND]
