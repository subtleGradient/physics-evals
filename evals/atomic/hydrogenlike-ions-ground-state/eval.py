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
        rows = read_csv(self.data_path("ionization.csv"))
        nuclei = {int(r["Z"]): r for r in read_csv(self.data_path("nuclei.csv"))}
        self.z = np.array([int(r["Z"]) for r in rows], dtype=float)
        self.m = np.array([float(nuclei[int(z)]["m_nucleus_kg"]) for z in self.z])
        self.r = np.array([float(nuclei[int(z)]["r_charge_m"]) for z in self.z])
        self.y = np.array([float(r["ionization_energy_eV"]) for r in rows])
        self.sigma = np.maximum([float(r["unc_eV"]) for r in rows], float(self.meta["floor_relative"]) * self.y)

    def requests(self):
        ones = np.ones_like(self.z)
        return [Request("ground", "atom.hydrogenic.level_energy", Z=self.z, m_nucleus=self.m, r_nucleus=self.r,
                        n=ones, l=0.0 * ones, j=0.5 * ones)]

    def model(self, answers):
        return np.asarray(answers["ground"]["binding_energy"], dtype=float) / EV
