"""Binned radial acceleration relation of the SPARC train half.

The theory is asked for g_obs at the g_bar of every one of the 1356 points;
its answers are averaged in log10 within each bin exactly as the data were,
so no approximation is made about the bin widths.  Scoring is Gaussian in
log10 g_obs with the covariance built by extract.py (galaxy bootstrap plus a
common-mode stellar mass-to-light systematic).  See SOURCES.md.
"""
import numpy as np

from pe.evals import Eval as Base, Request


class Eval(Base):
    def load(self):
        points = np.loadtxt(self.data_path("points.txt"))
        bins = np.loadtxt(self.data_path("bins.txt"))
        self.g_bar = 10.0 ** points[:, 0]                    # m/s^2
        self.bin = points[:, 1].astype(int)
        self.y = bins[:, 1]                                  # mean log10 g_obs [m/s^2]
        self.cov = np.loadtxt(self.data_path("cov.txt"))
        self.counts = np.bincount(self.bin, minlength=self.y.size)

    def requests(self):
        return [Request("rar", "gravity.weak_field.acceleration_relation", g_bar=self.g_bar)]

    def model(self, answers):
        g_obs = np.asarray(answers["rar"]["g_obs"], dtype=float)
        with np.errstate(divide="ignore", invalid="ignore"):
            log_g = np.where(g_obs > 0, np.log10(g_obs), np.nan)
        return np.bincount(self.bin, weights=log_g, minlength=self.y.size) / self.counts
