"""Shadow diameters of M87* and Sgr A* in units of G M / c^2.

EHT publishes, for each object, the fractional deviation delta of the inferred shadow diameter
from 6 sqrt(3) theta_dyn, where theta_dyn = G M / (c^2 D) is the angular gravitational radius
measured from stellar dynamics.  The datum is therefore

    (shadow diameter) / (G M / c^2)  =  6 sqrt(3) (1 + delta).

One point per object.  Sgr A* has two priors on theta_dyn (VLTI, Keck) applied to the same EHT
image: they are averaged, and half their difference is added in quadrature to the uncertainty.
Asymmetric errors are symmetrised (mean of the two sides).
"""
import math

import numpy as np
import yaml

from pe.evals import Eval as Base, Request

AU = 149597870700.0                       # m, exact
PARSEC = 648000.0 / math.pi * AU          # m, exact
MICROARCSEC = math.pi / (180.0 * 3600.0e6)
C = 299792458.0
SCHWARZSCHILD = 6.0 * math.sqrt(3.0)      # the unit in which EHT quotes delta


class Eval(Base):
    def load(self):
        raw = yaml.safe_load(self.data_path("shadows.yaml").read_text(encoding="utf-8"))
        self.names, self.mu, y, sigma = [], [], [], []
        for obj in raw["objects"]:
            p = obj["priors"]
            delta = float(np.mean([q["delta"] for q in p]))
            err = float(np.mean([0.5 * (q["delta_plus"] + q["delta_minus"]) for q in p]))
            spread = 0.5 * (max(q["delta"] for q in p) - min(q["delta"] for q in p))
            theta = float(np.mean([q["theta_dyn_microarcsec"] for q in p])) * MICROARCSEC
            dist = float(np.mean([q["distance_pc"] for q in p])) * PARSEC
            self.names.append(obj["name"])
            self.mu.append(theta * dist * C * C)            # G M = theta_dyn D c^2, m^3 s^-2
            y.append(SCHWARZSCHILD * (1.0 + delta))
            sigma.append(SCHWARZSCHILD * math.hypot(err, spread))
        self.y, self.sigma = y, sigma

    def requests(self):
        return [Request(name, "gravity.shadow.diameter", mu=mu) for name, mu in zip(self.names, self.mu)]

    def model(self, answers):
        return [answers[name]["diameter_rg"] for name in self.names]
