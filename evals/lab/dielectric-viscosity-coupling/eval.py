"""Does the dielectric loss peak of a supercooled liquid follow its viscosity?

Data (data/coupling.tsv): for two van der Waals liquids, the dielectric loss-peak frequency and
the steady shear viscosity measured at the same temperatures, over four to eight decades.  The
theory is told the peak frequency, viscosity and temperature at one reference state per liquid
and the viscosity at every other temperature, and is asked for the peak frequency there.

Scored on log10 of the peak frequency.  Uncertainty per point: the peak-frequency scatter and the
viscosity uncertainty of that point in quadrature (the viscosity is an input, so its error is
moved to the data side with weight one, which is exact for any theory in which the peak
frequency is inversely proportional to viscosity and a fair approximation otherwise).  The
reference state carries the same kind of error and shifts all predictions of a liquid together:
one free offset per liquid absorbs it, identically for every theory.
"""
import numpy as np

from pe.evals import Eval as Base, Request

TWO_PI = 2.0 * np.pi


class Eval(Base):
    def load(self):
        rows = [line.split("\t") for line in self.data_path("coupling.tsv").read_text().splitlines()
                if line and not line.startswith("#")][1:]
        self.groups, y, sigma, nuisance = [], [], [], []
        liquids = sorted({r[0] for r in rows})
        for k, liquid in enumerate(liquids):
            mine = [r for r in rows if r[0] == liquid]
            ref = next(r for r in mine if r[7] == "1")
            rest = [r for r in mine if r[7] != "1"]
            self.groups.append({
                "key": liquid,
                "T": np.array([float(r[1]) for r in rest]),
                "eta": 10.0 ** np.array([float(r[4]) for r in rest]),
                "T_ref": float(ref[1]), "eta_ref": 10.0 ** float(ref[4]),
                "omega_ref": TWO_PI * 10.0 ** float(ref[2]),
            })
            y += [float(r[2]) for r in rest]
            sigma += [np.hypot(float(r[3]), float(r[5])) for r in rest]
            column = np.zeros(len(liquids))
            column[k] = 1.0
            nuisance += [column] * len(rest)
        self.y, self.sigma, self.nuisance = np.array(y), np.array(sigma), np.array(nuisance)

    def requests(self):
        return [Request(g["key"], "continuum.relaxation.dielectric_peak_shift", T=g["T"], eta=g["eta"],
                        T_ref=g["T_ref"], eta_ref=g["eta_ref"], omega_ref=g["omega_ref"]) for g in self.groups]

    def model(self, answers):
        with np.errstate(invalid="ignore", divide="ignore"):
            return np.concatenate([np.log10(np.asarray(answers[g["key"]]["omega_peak"]) / TWO_PI) for g in self.groups])
