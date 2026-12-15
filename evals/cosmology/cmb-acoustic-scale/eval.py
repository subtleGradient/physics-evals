"""Angular acoustic scale of the CMB (Planck 2018): one number, known to 0.03%."""
import numpy as np

from pe.evals import Eval as Base, Request


class Eval(Base):
    def load(self):
        table = np.genfromtxt(self.data_path("theta_star.csv"), delimiter=",", names=True, dtype=None,
                              encoding="utf-8")
        self.y = [float(table["value"])]            # 100 theta_*
        self.sigma = [float(table["sigma"])]

    def requests(self):
        return [Request("cmb", "cosmology.cmb_acoustic_scale")]

    def model(self, answers):
        return [100.0 * answers["cmb"]["theta_star"]]
