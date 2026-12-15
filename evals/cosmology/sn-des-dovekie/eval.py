"""DES-SN5YR supernova Hubble diagram, Dovekie recalibration (1820 SNe, full covariance)."""
import numpy as np
from scipy import linalg

from pe.evals import Eval as Base, Request


NODE_SPACING = 0.1      # dex in redshift


def hat_matrix(z, spacing=NODE_SPACING):
    """Weights of piecewise-linear interpolation in log10(z) between equally spaced nodes."""
    x = np.log10(z)
    count = int(np.ceil((x.max() - x.min()) / spacing)) + 1
    nodes = np.linspace(x.min(), x.max(), count)
    A = np.zeros((x.size, count))
    right = np.clip(np.searchsorted(nodes, x), 1, count - 1)
    t = (x - nodes[right - 1]) / (nodes[right] - nodes[right - 1])
    A[np.arange(x.size), right - 1] = 1.0 - t
    A[np.arange(x.size), right] = t
    return A, 10.0 ** nodes


def project(A, cov):
    """P and Cov(b) of the generalised least-squares projection onto the columns of A."""
    chol = linalg.cho_factor(cov, lower=True)
    CiA = linalg.cho_solve(chol, A)
    cov_b = np.linalg.inv(A.T @ CiA)
    cov_b = 0.5 * (cov_b + cov_b.T)
    return cov_b @ CiA.T, cov_b


class Eval(Base):
    def load(self):
        table = np.genfromtxt(self.data_path("des_dovekie.csv"), delimiter=",", names=True)
        self.z_cmb = np.asarray(table["zHD"], dtype=float)      # CMB frame, peculiar-velocity corrected
        self.z_hel = np.asarray(table["zHEL"], dtype=float)
        modulus = np.asarray(table["MU"], dtype=float)          # distance modulus up to a constant
        # The release gives the inverse of the STAT+SYS covariance as an upper triangle.
        pack = np.load(self.data_path("des_dovekie_covinv.npz"))
        n = int(pack["nsn"][0])
        inverse = np.zeros((n, n))
        inverse[np.triu_indices(n)] = pack["cov"]
        inverse = inverse + np.triu(inverse, 1).T
        cov = np.linalg.inv(inverse)
        cov = 0.5 * (cov + cov.T)

    # Compression (theory-agnostic, linear, lossless for smooth curves).  Any theory's m(z) is a smooth
    # curve; the scatter of single supernovae about a smooth curve cannot tell theories apart and
    # only dilutes chi-squared.  So data and prediction are both projected, by the same generalised
    # least-squares operator P, onto piecewise-linear functions of log10(z) with nodes every
    # NODE_SPACING dex:   b = P m,  Cov(b) = (A^T C^-1 A)^-1,  P = Cov(b) A^T C^-1,
    # where A holds the hat-function weights of each supernova.  chi2 = (P r)^T Cov(b)^-1 (P r) is
    # exactly the part of the full chi-squared r^T C^-1 r that lies in the span of A; the rest
    # (about N - K degrees of freedom of scatter) is dropped.  No fiducial cosmology is involved.
        A, self.z_nodes = hat_matrix(self.z_cmb)
        self.P, self.cov = project(A, cov)
        self.y = self.P @ modulus
        # MU assumes a fiducial absolute magnitude and H0 = 70 km/s/Mpc: one free offset for every
        # theory.  A constant is reproduced exactly by the hat functions (P 1 = 1).
        self.nuisance = np.ones((self.y.size, 1))

    def requests(self):
        return [Request("sn", "cosmology.distance_modulus", z_cmb=self.z_cmb, z_hel=self.z_hel)]

    def model(self, answers):
        return self.P @ answers["sn"]["mu"]
