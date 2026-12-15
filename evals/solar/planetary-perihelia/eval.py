import math

import yaml

from pe import constants
from pe.evals import Eval as Base, Request

MAS = math.pi / (180.0 * 3600.0 * 1000.0)
JULIAN_YEAR = 365.25 * 86400.0
PER_CENTURY = 100.0


class Eval(Base):

    def load(self):
        orbit = yaml.safe_load(self.data_path("orbit.yaml").read_text())
        d = yaml.safe_load(self.data_path("supplementary_advances.yaml").read_text())
        self.mu = float(orbit["mu_sun"])
        c = constants.CODATA["c"][0]
        self.planets, self.y, self.sigma = [], [], []
        for name, sigma in d["sigma"].items():
            p = orbit["planets"][name]
            a, e, period = float(p["a"]), float(p["e"]), float(p["period"])
            to_rate = PER_CENTURY * JULIAN_YEAR / period / MAS          # rad per orbit -> mas per century
            self.planets.append((name, a, e, to_rate))
            # measured = Einstein value for these elements + (0 +- sigma) supplementary advance
            self.y.append(6.0 * math.pi * self.mu / (c * c * a * (1.0 - e * e)) * to_rate)
            self.sigma.append(float(sigma) * PER_CENTURY)

    def requests(self):
        return [Request(name, "gravity.orbit.periapsis_advance", mu=self.mu, a=a, e=e)
                for name, a, e, _ in self.planets]

    def model(self, answers):
        return [answers[name]["advance_per_orbit"] * to_rate for name, _, _, to_rate in self.planets]
