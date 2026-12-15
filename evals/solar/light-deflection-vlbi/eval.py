import math

import numpy as np
import yaml

from pe import constants
from pe.evals import Eval as Base, Request

ARCSEC = math.pi / (180.0 * 3600.0)


class Eval(Base):

    def load(self):
        d = yaml.safe_load(self.data_path("deflection.yaml").read_text())
        self.mu, self.b = float(d["mu_sun"]), float(d["r_sun"])
        c = constants.CODATA["c"][0]
        einstein = 4.0 * self.mu / (c * c * self.b) / ARCSEC          # 1.7512 arcsec: the unit of the scale factor
        rows = d["measurements"]
        self.names = [row["name"] for row in rows]
        self.y = [einstein * (1.0 + 0.5 * row["gamma_minus_1"]) for row in rows]
        self.sigma = [einstein * 0.5 * row["sigma"] for row in rows]

    def requests(self):
        return [Request("limb", "gravity.light.deflection", mu=self.mu, b=np.array([self.b]))]

    def model(self, answers):
        return np.full(len(self.y), answers["limb"]["angle"][0] / ARCSEC)
