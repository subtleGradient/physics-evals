"""Cosmic chronometers: H(z) from differential ages of passive galaxies, with the Moresco et al. (2020) covariance."""
import numpy as np

from pe.evals import Eval as Base, Request

KM_PER_MPC = 3.0856775814913673e19       # IAU parsec; H [1/s] * KM_PER_MPC = H [km/s/Mpc]


class Eval(Base):
    def load(self):
        table = np.genfromtxt(self.data_path("cc_hz.csv"), delimiter=",", names=True, dtype=None, encoding="utf-8")
        self.z = np.asarray(table["z"], dtype=float)
        self.y = np.asarray(table["H_km_s_Mpc"], dtype=float)
        self.cov = np.loadtxt(self.data_path("cc_cov.txt"))

    def requests(self):
        return [Request("cc", "cosmology.hubble_rate", z=self.z)]

    def model(self, answers):
        return answers["cc"]["H"] * KM_PER_MPC
