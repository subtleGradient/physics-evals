import numpy as np
import pandas as pd

from pe.evals import Eval as Base, Request

GEV = 1.602176634e-10        # joules; exact (elementary charge times 1e9)
C = 299792458.0              # m/s, exact
H = 6.62607015e-34           # J s, exact
HBAR_C = H / (2.0 * np.pi) * C   # J m


class Eval(Base):
    """Mass of the Higgs boson: the three independent measurements in the PDG 2025 average."""

    def load(self):
        t = pd.read_csv(self.data_path("higgs_mass.csv"), comment="#")
        self.y = t["m_GeV"].to_numpy(dtype=float)          # GeV/c^2
        self.sigma = t["sigma_GeV"].to_numpy(dtype=float)
        entries = dict(line.split(None, 1) for line in self.data_path("fermi_constant.txt").read_text().splitlines()
                       if not line.startswith("#"))
        assert entries["unit"].strip() == "GeV^-2"
        # G_F/(hbar c)^3 in GeV^-2  ->  G_F in J m^3
        self.fermi_constant = float(entries["value"]) / GEV ** 2 * HBAR_C ** 3

    def requests(self):
        return [Request("higgs", "electroweak.higgs_mass", G_F=self.fermi_constant)]

    def model(self, answers):
        mass_gev = answers["higgs"]["m_H"] * C ** 2 / GEV
        return np.full_like(self.y, mass_gev)
