import math

import numpy as np
import yaml

from pe import constants
from pe.evals import Eval as Base, Request

UNIT = 1.0e-15


class Eval(Base):

    def load(self):
        bodies = yaml.safe_load(self.data_path("test_bodies.yaml").read_text())["materials"]
        rows = yaml.safe_load(self.data_path("eotvos.yaml").read_text())["measurements"]
        m_u = constants.CODATA["m_u"][0]
        self.inputs = {}
        for index, key in (("1", "body_1"), ("2", "body_2")):
            self.inputs["Z" + index] = np.array([bodies[row[key]]["Z"] for row in rows])
            self.inputs["N" + index] = np.array([bodies[row[key]]["N"] for row in rows])
            self.inputs["m" + index] = np.array([bodies[row[key]]["m_u"] for row in rows]) * m_u
        self.y = [row["eta"] / UNIT for row in rows]
        self.sigma = [math.hypot(row["sigma_stat"], row["sigma_syst"]) / UNIT for row in rows]

    def requests(self):
        return [Request("pairs", "gravity.free_fall.composition", **self.inputs)]

    def model(self, answers):
        return np.asarray(answers["pairs"]["eotvos"], dtype=float) / UNIT
