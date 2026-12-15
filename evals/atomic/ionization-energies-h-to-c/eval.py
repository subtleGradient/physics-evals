import csv

import numpy as np

from pe.constants import CODATA
from pe.evals import Eval as Base, Request

EV = CODATA["e"][0]                                   # joule per eV (exact)


def read_csv(path):
    with open(path, newline="") as handle:
        return list(csv.DictReader(line for line in handle if not line.startswith("#")))


class Eval(Base):
    def load(self):
        rows = read_csv(self.data_path("ionization.csv"))
        nuclei = {int(r["Z"]): r for r in read_csv(self.data_path("nuclei.csv"))}
        self.z = np.array([int(r["Z"]) for r in rows], dtype=float)
        self.n_electrons = np.array([int(r["N_electrons"]) for r in rows], dtype=float)
        self.m = np.array([float(nuclei[int(z)]["m_nucleus_kg"]) for z in self.z])
        self.r = np.array([float(nuclei[int(z)]["r_charge_m"]) for z in self.z])
        self.y = np.array([float(r["ionization_energy_eV"]) for r in rows])
        self.sigma = np.maximum([float(r["unc_eV"]) for r in rows], float(self.meta["floor_relative"]) * self.y)

    def requests(self):
        return [Request("ground", "atom.ionization_energy", Z=self.z, N_electrons=self.n_electrons,
                        m_nucleus=self.m, r_nucleus=self.r)]

    def model(self, answers):
        return np.asarray(answers["ground"]["ionization_energy"], dtype=float) / EV
