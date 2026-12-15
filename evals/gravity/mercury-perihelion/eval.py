import math

from pe.evals import Eval as Base, Request

ARCSEC = math.pi / (180.0 * 3600.0)
JULIAN_CENTURY = 36525.0 * 86400.0


class Eval(Base):
    MU_SUN = 1.32712440018e20          # m^3 s^-2
    A = 5.7909227e10                   # m
    E = 0.20563069
    PERIOD = 87.9691 * 86400.0         # s

    def load(self):
        self.y = [42.98]               # arcsec per Julian century
        self.sigma = [0.04]

    def requests(self):
        return [Request("mercury", "gravity.orbit.periapsis_advance", mu=self.MU_SUN, a=self.A, e=self.E)]

    def model(self, answers):
        per_orbit = answers["mercury"]["advance_per_orbit"]
        return [per_orbit / ARCSEC * JULIAN_CENTURY / self.PERIOD]
