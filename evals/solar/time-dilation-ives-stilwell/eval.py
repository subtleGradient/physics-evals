import numpy as np
import yaml

from pe import constants
from pe.evals import Eval as Base, Request

UNIT = 1.0e-9


class Eval(Base):

    def load(self):
        rows = yaml.safe_load(self.data_path("ives_stilwell.yaml").read_text())["measurements"]
        self.beta = np.array([float(row["beta"]) for row in rows])
        self.v = self.beta * constants.CODATA["c"][0]
        y, sigma = [], []
        for row in rows:
            if "epsilon" in row:
                y.append(row["epsilon"])
                sigma.append(row["sigma"])
            else:                                   # a limit on alpha = epsilon/beta^2, centred on zero
                y.append(0.0)
                sigma.append(row["alpha_limit"] * row["beta"] ** 2)
        self.y, self.sigma = np.array(y) / UNIT, np.array(sigma) / UNIT

    def requests(self):
        return [Request("ions", "relativity.time_dilation", v=self.v)]

    def model(self, answers):
        # Light travels at c in the laboratory in both directions; an ion moving at beta meets the
        # wave crests of the parallel (antiparallel) beam at the rate nu (1 -+ beta) per unit
        # laboratory time, hence nu (1 -+ beta)/D per unit of its own time, with D = d tau/dt.
        # Resonance: nu_p (1 - beta)/D = nu_1 and nu_a (1 + beta)/D = nu_2, so
        # nu_a nu_p/(nu_1 nu_2) = D^2/(1 - beta^2).
        rate = 1.0 - np.asarray(answers["ions"]["deficit"], dtype=float)
        return (rate / np.sqrt(1.0 - self.beta ** 2) - 1.0) / UNIT
