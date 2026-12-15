"""A published bound on one post-Newtonian parameter, scored as a Gaussian null test.

The data file gives the parameter's name, the published central value (zero when the source
gives only a limit), the published limit L on its absolute value and the confidence level CL
of that limit.  The eval asks the theory for its post-Newtonian parameters (no inputs) and
scores the one named:

    sigma = L / z(CL),   z = the two-sided Gaussian quantile (1.960 for 95 per cent),
    chi2  = ((value - central) / sigma)^2,   N = 1.

SOURCES.md says where L and CL come from and what was assumed to get them.
"""
import hashlib

import yaml
from scipy import stats

from pe.evals import Eval as Base, Request


class Eval(Base):
    def load(self):
        d = yaml.safe_load(self.data_path("bound.yaml").read_text(encoding="utf-8"))
        self.parameter = d["parameter"]
        self.limit = float(d["limit"])
        self.confidence = float(d["confidence"])
        z = float(stats.norm.ppf(0.5 + 0.5 * self.confidence))
        self.y = [float(d["central"])]
        self.sigma = [self.limit / z]

    def requests(self):
        return [Request("ppn", "gravity.ppn")]

    def model(self, answers):
        return [answers["ppn"][self.parameter]]

    def fingerprint(self):
        h = hashlib.sha256(super().fingerprint().encode())
        h.update(self.parameter.encode())
        return h.hexdigest()[:16]
