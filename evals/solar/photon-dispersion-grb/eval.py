import math

import numpy as np
import yaml

from pe import constants
from pe.evals import Eval as Base, Request

GEV = 1.0e9 * constants.CODATA["e"][0]          # joule
Z99 = 2.5758293035489                            # two-sided 99 percent point of the normal distribution
NODES = 24


class Eval(Base):

    def load(self):
        d = yaml.safe_load(self.data_path("grb.yaml").read_text())
        c = constants.CODATA["c"][0]
        megaparsec = 1.0e6 * 648000.0 / math.pi * float(d["au"])
        cosmo = d["cosmology"]
        h0 = float(cosmo["H0_km_s_Mpc"]) * 1.0e3 / megaparsec
        e_lo, e_hi = (float(e) * GEV for e in d["energy_range_GeV"])
        self.span_gev = (e_hi - e_lo) / GEV
        nodes, weights = np.polynomial.legendre.leggauss(NODES)
        self.bursts, y, sigma = [], [], []
        for row in d["bursts"]:
            z = 0.5 * float(row["z"]) * (nodes + 1.0)
            w = 0.5 * float(row["z"]) * weights
            hubble = h0 * np.sqrt(cosmo["Omega_Lambda"] + cosmo["Omega_m"] * (1.0 + z) ** 3)
            # A photon slower by c*s(E) (s = 1/v - 1/c) loses comoving distance c^2 s dt (1+z);
            # with dt = dz/((1+z) H) the observed lag is  Delta t = integral c s(E_obs (1+z)) dz / H(z).
            path = w * c / hubble                                   # metres per node
            kappa = float(np.sum(w * (1.0 + z) * h0 / hubble))
            if abs(kappa / float(row["kappa_1"]) - 1.0) > 0.01:    # reproduces the paper's Table I
                raise ValueError(f"{row['name']}: kappa_1 {kappa:.3f} differs from the published {row['kappa_1']}")
            energies = np.concatenate([e_lo * (1.0 + z), e_hi * (1.0 + z)])
            self.bursts.append((row["name"], energies, path))
            y.append(0.5 * (row["tau_lo"] + row["tau_hi"]))
            sigma.append(0.5 * (row["tau_hi"] - row["tau_lo"]) / Z99)
        self.y, self.sigma = y, sigma

    def requests(self):
        return [Request(name, "relativity.vacuum_dispersion", E=energies) for name, energies, _ in self.bursts]

    def model(self, answers):
        out = []
        for name, _, path in self.bursts:
            s = np.asarray(answers[name]["delay_per_length"], dtype=float)
            lag_lo, lag_hi = float(path @ s[:NODES]), float(path @ s[NODES:])
            out.append((lag_hi - lag_lo) / self.span_gev)
        return out
