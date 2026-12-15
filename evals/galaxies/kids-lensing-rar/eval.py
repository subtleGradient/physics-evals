"""Weak-lensing radial acceleration relation, KiDS-bright isolated lenses (Brouwer et al. 2021).

The theory is asked for the apparent lensing acceleration g_lens = 4 G DeltaSigma
at the g_bar of each bin.  One nuisance of the measurement is profiled for every
theory alike: a common shift of all stellar masses, that is of log10 g_bar,
with a Gaussian prior of SIGMA_DEX (Brouwer et al. 2021, Sect. 3.3: stellar
masses cannot be constrained to better than 0.2 dex systematically).  The
theory answers on a grid of shifts (steps of 0.02 dex) in one call; the
chi-squared (full covariance of the excess surface density, plus the prior)
is the minimum over the grid.
"""
import numpy as np
from astropy import constants as astro

from pe import constants
from pe.evals import Eval as Base, Request, Score

MSUN_PER_PC2 = (astro.GM_sun.value / constants.CODATA["G"][0]) / astro.pc.value ** 2     # kg/m^2
FOUR_G = 4.0 * constants.CODATA["G"][0]


class Eval(Base):
    SIGMA_DEX = 0.2                                   # systematic uncertainty of the stellar mass scale
    SHIFTS = np.linspace(-0.6, 0.6, 61)               # dex; three prior sigmas either way

    def load(self):
        table = np.loadtxt(self.data_path("esd.txt"))
        self.g_bar = table[:, 0]                      # m/s^2 (h70 = 1)
        self.y = table[:, 1]                          # excess surface density, M_sun/pc^2 (h70 = 1)
        self.cov = np.loadtxt(self.data_path("cov.txt"))
        self.grid = self.g_bar[None, :] * 10.0 ** self.SHIFTS[:, None]

    def requests(self):
        return [Request("lensing", "gravity.weak_field.lensing_acceleration_relation", g_bar=self.grid.ravel())]

    def _esd(self, answers):
        g_lens = np.asarray(answers["lensing"]["g_lens"], dtype=float).reshape(self.grid.shape)
        return g_lens / FOUR_G / MSUN_PER_PC2

    def model(self, answers):
        return self._esd(answers)[self.SHIFTS.size // 2]          # no shift

    def evaluate(self, ask, which="all"):
        esd = self._esd(self.answers(ask))
        chi2 = np.array([self.chi2(row, which).chi2 for row in esd]) + (self.SHIFTS / self.SIGMA_DEX) ** 2
        n = int(self.y.size)
        if not np.any(np.isfinite(chi2)):
            return Score(float("inf"), n, info={"reason": "non-finite prediction"})
        k = int(np.argmin(np.where(np.isfinite(chi2), chi2, np.inf)))
        self.chi2(esd[k], which)                      # leaves the best-shift prediction for 'pe explain'
        return Score(float(chi2[k]), n, info={"stellar_mass_shift_dex": float(self.SHIFTS[k]),
                                              "chi2_without_shift": float(chi2[self.SHIFTS.size // 2])})
