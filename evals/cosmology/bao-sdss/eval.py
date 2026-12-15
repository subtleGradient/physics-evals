"""SDSS BAO compilation: MGS, BOSS DR12 and eBOSS DR16 (13 distance ratios, 0.15 <= z <= 2.33)."""
import numpy as np

from pe.evals import Eval as Base, Request


class Eval(Base):
    FILE = "bao_sdss"

    def load(self):
        table = np.genfromtxt(self.data_path(self.FILE + ".csv"), delimiter=",", names=True, dtype=None,
                              encoding="utf-8")
        self.z = np.asarray(table["z"], dtype=float)
        self.kind = [str(k) for k in table["kind"]]              # DM, DH or DV (each over r_d)
        self.y = np.asarray(table["value"], dtype=float)
        self.cov = np.loadtxt(self.data_path(self.FILE + "_cov.txt"))
        self.z_unique = np.unique(self.z)
        self.where = np.searchsorted(self.z_unique, self.z)

    def requests(self):
        return [Request("bao", "cosmology.bao", z=self.z_unique)]

    def model(self, answers):
        out = answers["bao"]
        return np.array([out[kind + "_over_rd"][i] for kind, i in zip(self.kind, self.where)])
