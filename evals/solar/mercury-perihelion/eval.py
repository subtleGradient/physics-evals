import math

import yaml

from pe import constants
from pe.evals import Eval as Base, Request

ARCSEC = math.pi / (180.0 * 3600.0)
JULIAN_CENTURY = 36525.0 * 86400.0


class Eval(Base):

    def load(self):
        orbit = yaml.safe_load(self.data_path("orbit.yaml").read_text())
        m = yaml.safe_load(self.data_path("measurement.yaml").read_text())
        self.mu = float(orbit["mu_sun"])
        mercury = orbit["planets"]["mercury"]
        self.a, self.e, self.period = float(mercury["a"]), float(mercury["e"]), float(mercury["period"])
        c = constants.CODATA["c"][0]
        # The measurement is published as a fraction of the Einstein value (see SOURCES.md):
        # (2 + 2 gamma - beta)/3 = 1 + (2 (gamma - 1) - (beta - 1))/3.
        g, b = m["gamma_minus_1"], m["beta_minus_1"]
        fraction = 1.0 + (2.0 * g["value"] - b["value"]) / 3.0
        fraction_sigma = math.sqrt((2.0 * g["sigma"]) ** 2 + b["sigma"] ** 2) / 3.0
        # Einstein value for the elements this eval sends, in arcsec per century.  It only sets the
        # unit of the comparison: the same elements go to the theory, so their error cancels.
        self.to_rate = JULIAN_CENTURY / self.period / ARCSEC
        einstein = 6.0 * math.pi * self.mu / (c * c * self.a * (1.0 - self.e ** 2)) * self.to_rate
        self.y = [einstein * fraction]
        self.sigma = [einstein * fraction_sigma]

    def requests(self):
        return [Request("mercury", "gravity.orbit.periapsis_advance", mu=self.mu, a=self.a, e=self.e)]

    def model(self, answers):
        return [answers["mercury"]["advance_per_orbit"] * self.to_rate]
