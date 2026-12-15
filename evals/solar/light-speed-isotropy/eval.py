import numpy as np
import yaml

from pe import constants
from pe.evals import Eval as Base, Request

UNIT = 1.0e-18


class Eval(Base):

    def load(self):
        d = yaml.safe_load(self.data_path("isotropy.yaml").read_text())
        rows = d["measurements"]
        self.v = np.full(len(rows), float(d["v_cmb"]))
        c = constants.CODATA["c"][0]
        boost2 = (self.v / c) ** 2
        # (c_par - c_perp)/c = P (v/c)^2, with the sign fixed by the classical-ether limit (SOURCES.md)
        self.y = np.array([row["P"] for row in rows]) * boost2 / UNIT
        self.sigma = np.array([row["sigma"] for row in rows]) * boost2 / UNIT

    def requests(self):
        return [Request("cmb-frame", "relativity.light_speed_anisotropy", v=self.v)]

    def model(self, answers):
        return np.asarray(answers["cmb-frame"]["anisotropy"], dtype=float) / UNIT
