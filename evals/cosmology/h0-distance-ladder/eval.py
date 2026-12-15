"""The local distance ladder: Cepheid-calibrated supernovae against Hubble-flow supernovae (SH0ES)."""
import numpy as np
from scipy import linalg

from pe.evals import Eval as Base, Request

C = 299792458.0                              # m/s, exact
TEN_PARSEC = 3.0856775814913673e17           # m (IAU parsec)


class Eval(Base):
    def load(self):
        table = np.genfromtxt(self.data_path("ladder.csv"), delimiter=",", names=True, dtype=None, encoding="utf-8")
        cal = np.asarray(table["role"]) == "cal"
        self.hf = ~cal
        self.z_cmb = np.asarray(table["zHD"], dtype=float)[self.hf]
        self.z_hel = np.asarray(table["zHEL"], dtype=float)[self.hf]
        # Calibrators: apparent magnitude minus Cepheid distance modulus = absolute magnitude M.
        # Hubble flow: apparent magnitude = M + distance modulus at redshift z.
        # Both are reduced to "M plus something small": the Hubble-flow rows by subtracting the
        # theory-free kinematic term 5 log10(z) (subtracted from the prediction as well).
        observed = np.asarray(table["m_b_corr"], dtype=float)
        observed[cal] -= np.asarray(table["CEPH_DIST"], dtype=float)[cal]
        self.kinematic = 5.0 * np.log10(self.z_cmb)
        observed[self.hf] -= self.kinematic
        pack = np.load(self.data_path("ladder_cov.npz"))
        n = int(pack["n"][0])
        cov = np.zeros((n, n))
        cov[np.triu_indices(n)] = pack["triu_1e8"] * 1.0e-8
        cov = cov + np.triu(cov, 1).T
        # Compression to two numbers with the full covariance (generalised least squares):
        # the mean of the calibrator rows and the mean of the Hubble-flow rows.  The same operator
        # P acts on the prediction, so each theory's own m(z) shape is used inside the Hubble flow.
        A = np.column_stack([cal.astype(float), self.hf.astype(float)])
        CiA = linalg.cho_solve(linalg.cho_factor(cov, lower=True), A)
        cov_b = np.linalg.inv(A.T @ CiA)
        self.P = cov_b @ CiA.T
        self.cov = 0.5 * (cov_b + cov_b.T)
        self.y = self.P @ observed
        self.nuisance = np.ones((2, 1))       # the absolute magnitude M, common to both groups
        self.n_rows = n

    def requests(self):
        return [Request("sn", "cosmology.distance_modulus", z_cmb=self.z_cmb, z_hel=self.z_hel),
                Request("h0", "cosmology.hubble_constant")]

    def model(self, answers):
        h0 = answers["h0"]["H0"]
        if not (np.isfinite(h0) and h0 > 0.0):
            return np.full(2, np.nan)
        full = np.zeros(self.n_rows)
        # absolute distance modulus: 5 log10(d_L / 10 pc), with d_L = (c/H0) 10^(mu/5)
        full[self.hf] = answers["sn"]["mu"] + 5.0 * np.log10(C / h0 / TEN_PARSEC) - self.kinematic
        return self.P @ full
