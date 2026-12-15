import csv

import numpy as np

from pe.constants import CODATA
from pe.evals import Eval as Base, Request

HC100 = CODATA["h"][0] * CODATA["c"][0] * 100.0      # joule per cm^-1 (exact)
EV = CODATA["e"][0]                                   # joule per eV (exact)


def read_csv(path):
    with open(path, newline="") as handle:
        return list(csv.DictReader(line for line in handle if not line.startswith("#")))


class Eval(Base):
    def load(self):
        rows = [r for r in read_csv(self.data_path("levels.csv")) if int(r["n"]) == 2 and r["asd_flag"] != "calculated"]
        nuclei = {int(r["Z"]): r for r in read_csv(self.data_path("nuclei.csv"))}
        self.z = np.array([int(r["Z"]) for r in rows], dtype=float)
        self.m = np.array([float(nuclei[int(z)]["m_nucleus_kg"]) for z in self.z])
        self.r = np.array([float(nuclei[int(z)]["r_charge_m"]) for z in self.z])
        self.n, self.L, self.S, self.J = (np.array([float(r[k]) for r in rows]) for k in ("n", "L", "S", "J"))
        # ionization energy of the level = first ionization limit - level, in cm^-1
        self.y = np.array([float(r["limit_cm-1"]) - float(r["level_cm-1"]) for r in rows])
        self.sigma = np.maximum([float(r["unc_cm-1"]) for r in rows], float(self.meta["floor_relative"]) * self.y)

    def requests(self):
        return [Request("levels", "atom.two_electron.level_energy", Z=self.z, m_nucleus=self.m, r_nucleus=self.r,
                        n=self.n, L=self.L, S=self.S, J=self.J)]

    def model(self, answers):
        return np.asarray(answers["levels"]["ionization_energy"], dtype=float) / HC100
