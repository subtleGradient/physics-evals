import numpy as np
import yaml

from pe.evals import Eval as Base, Request

UNIT = 1.0e-13


class Eval(Base):

    def load(self):
        d = yaml.safe_load(self.data_path("llr.yaml").read_text())
        self.s_moon = np.array([float(d["self_energy_moon"])])
        self.s_earth = self.s_moon + float(d["self_energy_difference"])
        self.y = [d["delta_mg_over_mi_sep"]["value"] / UNIT]
        self.sigma = [d["delta_mg_over_mi_sep"]["sigma"] / UNIT]

    def requests(self):
        return [Request("earth-moon", "gravity.free_fall.self_gravity", s1=self.s_earth, s2=self.s_moon)]

    def model(self, answers):
        return np.asarray(answers["earth-moon"]["eotvos"], dtype=float) / UNIT
