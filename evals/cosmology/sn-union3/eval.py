"""Union3 supernova compilation, compressed by its authors to 22 distance-modulus nodes with covariance."""
import numpy as np

from pe.evals import Eval as Base, Request


class Eval(Base):
    def load(self):
        table = np.genfromtxt(self.data_path("union3.csv"), delimiter=",", names=True, dtype=None, encoding="utf-8")
        self.z_cmb = np.asarray(table["zcmb"], dtype=float)
        self.z_hel = np.asarray(table["zhel"], dtype=float)
        self.y = np.asarray(table["mb"], dtype=float)
        self.cov = np.loadtxt(self.data_path("union3_cov.txt"))
        self.nuisance = np.ones((self.y.size, 1))       # absolute magnitude and H0: free for every theory

    def requests(self):
        return [Request("sn", "cosmology.distance_modulus", z_cmb=self.z_cmb, z_hel=self.z_hel)]

    def model(self, answers):
        return answers["sn"]["mu"]
