import pandas as pd

from pe.evals import Eval as Base, Request

MEV = 1.602176634e-13        # joules; exact (elementary charge times 1e6)
C = 299792458.0              # m/s, exact


class Eval(Base):
    """Rest mass of the charged pion, the lightest hadron."""

    def load(self):
        t = pd.read_csv(self.data_path("pion_mass.csv"), comment="#")
        self.code = int(t["pdg_mc_number"][0])
        self.y = t["mass_MeV"].to_numpy(dtype=float)           # MeV/c^2
        self.sigma = t["sigma_MeV"].to_numpy(dtype=float)

    def requests(self):
        return [Request("pion", "particle.mass", particle=self.code)]

    def model(self, answers):
        return [answers["pion"]["mass"] * C ** 2 / MEV]
