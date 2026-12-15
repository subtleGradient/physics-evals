"""Baryonic Tully-Fisher relation, one point per galaxy (SPARC test half).

Observable: log10 of the flat rotation velocity V_f.  The theory is asked for
the circular velocity at the outermost measured radius, given the total
baryonic mass, that radius and the Newtonian baryonic acceleration there.

Errors (see SOURCES.md): the published error of V_f, plus the published error
of log M_b carried to log V with the slope of the observed relation itself
(an orthogonal-distance straight-line fit to these data; no theory enters),
plus a common-mode term for the normalisation of the stellar mass scale
(0.1 dex times each galaxy's stellar mass fraction, fully correlated).
"""
import math

import numpy as np
from astropy import constants as astro
from scipy import odr

from pe import constants
from pe.evals import Eval as Base, Request

KPC = astro.kpc.value
MSUN = astro.GM_sun.value / constants.CODATA["G"][0]
KMS = 1.0e3


class Eval(Base):
    UPS_DISK, UPS_BULGE, HELIUM = 0.5, 0.7, 1.33
    SYS_DEX = 0.1            # common normalisation uncertainty of the stellar mass-to-light ratio

    def load(self):
        rows = [line.split() for line in self.data_path("btfr.txt").read_text().splitlines()
                if line.strip() and not line.startswith("#")]
        self.names = [r[0] for r in rows]
        a = np.array([[float(x) for x in r[1:]] for r in rows])
        log_mb, e_log_mb, vf, e_vf, r_last, v_gas, v_disk, v_bul, lum, l_bul, m_hi = a.T
        self.M_bar = 10.0 ** log_mb * MSUN
        self.r = r_last * KPC
        v2 = v_gas * np.abs(v_gas) + self.UPS_DISK * v_disk * np.abs(v_disk) + self.UPS_BULGE * v_bul * np.abs(v_bul)
        self.g_bar = v2 * KMS ** 2 / self.r
        self.y = np.log10(vf)                                         # log10 (V_f / km/s)
        e_y = e_vf / vf / math.log(10.0)
        fit = odr.ODR(odr.RealData(log_mb, self.y, sx=e_log_mb, sy=e_y),
                      odr.Model(lambda beta, x: beta[0] + beta[1] * (x - 10.0)), beta0=[2.0, 0.25]).run()
        self.slope = float(fit.beta[1])                               # d log V / d log M of the data
        m_star = self.UPS_DISK * (lum - l_bul) + self.UPS_BULGE * l_bul
        f_star = m_star / (m_star + self.HELIUM * m_hi)
        common = self.slope * self.SYS_DEX * f_star
        self.cov = np.diag(e_y ** 2 + (self.slope * e_log_mb) ** 2) + np.outer(common, common)

    def requests(self):
        return [Request("btfr", "galaxy.outer_circular_velocity", M_bar=self.M_bar, r=self.r, g_bar=self.g_bar,
                        z=np.zeros_like(self.r))]

    def model(self, answers):
        v = np.asarray(answers["btfr"]["v"], dtype=float)
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.where(v > 0, np.log10(v / KMS), np.nan)
