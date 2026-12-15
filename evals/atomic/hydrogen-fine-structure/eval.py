import csv

import numpy as np

from pe.constants import CODATA
from pe.evals import Eval as Base, Request

HC100 = CODATA["h"][0] * CODATA["c"][0] * 100.0      # joule per cm^-1 (exact)


def read_csv(path):
    with open(path, newline="") as handle:
        return list(csv.DictReader(line for line in handle if not line.startswith("#")))


class HydrogenLevels(Base):
    """Shared loader: the ASD levels of 1H that ASD marks as measured, and the proton."""

    def load_levels(self):
        rows = [r for r in read_csv(self.data_path("h1_levels.csv")) if r["asd_flag"] == "measured"]
        self.n = np.array([int(r["n"]) for r in rows], dtype=float)
        self.l = np.array([int(r["l"]) for r in rows], dtype=float)
        self.j = np.array([float(r["j"]) for r in rows])
        self.level = np.array([float(r["level_cm-1"]) for r in rows])
        self.unc = np.array([float(r["unc_cm-1"]) for r in rows])
        if not (self.n[0] == 1 and self.level[0] == 0.0):
            raise ValueError("the first row must be the 1s ground level")
        nucleus = read_csv(self.data_path("nuclei.csv"))[0]
        self.m_nucleus, self.r_nucleus = float(nucleus["m_nucleus_kg"]), float(nucleus["r_charge_m"])
        self.floor = float(self.meta["floor_relative"])

    def requests(self):
        ones = np.ones_like(self.n)
        return [Request("levels", "atom.hydrogenic.level_energy", Z=ones, m_nucleus=self.m_nucleus * ones,
                        r_nucleus=self.r_nucleus * ones, n=self.n, l=self.l, j=self.j)]

    def excitation(self, answers):
        """Level energies above 1s in cm^-1, aligned with self.level."""
        binding = np.asarray(answers["levels"]["binding_energy"], dtype=float)
        return (binding[0] - binding) / HC100


class Eval(HydrogenLevels):
    def load(self):
        self.load_levels()
        index = {(n, l, j): i for i, (n, l, j) in enumerate(zip(self.n, self.l, self.j))}
        self.pairs = [(index[(n, l, l + 0.5)], i) for (n, l, j), i in sorted(index.items())
                      if l > 0 and j == l - 0.5 and (n, l, l + 0.5) in index]
        upper, lower = np.array(self.pairs).T
        self.y = self.level[upper] - self.level[lower]
        self.sigma = np.maximum(np.hypot(self.unc[upper], self.unc[lower]), self.floor * np.abs(self.y))

    def model(self, answers):
        e = self.excitation(answers)
        upper, lower = np.array(self.pairs).T
        return e[upper] - e[lower]
