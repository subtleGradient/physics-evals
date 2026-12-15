"""Physical aging of glycerol after temperature jumps: predict one jump from another.

Data (data/jumps.tsv, data/pairs.tsv): the dielectric loss of glycerol at 0.1 Hz followed for up
to two weeks after temperature steps of 2, 4 and 8 K near 180 K.  For each pair of jumps ending at
the same temperature, the theory is given the whole normalised relaxation curve of the smaller
jump and the amplitudes of both, and is asked when the other jump crosses 15 levels of R.  A
linear-response theory answers "at the same times"; the data differ from that by factors of 2 to
10 in time.

Scored on ln(crossing time).  Error model (data/error_model.json; see SOURCES.md):
  * the equilibrium value X_eq of each curve is known to sigma_X_eq (repeatability between jumps
    ending at the same temperature); an error in it moves every R of that curve by the same
    amount, hence every crossing time by that amount over the local slope |dR/dln t|: fully
    correlated within a curve (and across the two targets that share a reference);
  * point-to-point noise of X, uncorrelated.
"""
import json

import numpy as np

from pe.evals import Eval as Base, Request


class Eval(Base):
    def load(self):
        err = json.loads(self.data_path("error_model.json").read_text())
        pairs = np.loadtxt(self.data_path("pairs.tsv"), comments="#", skiprows=2)
        curves = [line.split("\t") for line in self.data_path("jumps.tsv").read_text().splitlines()[3:] if line]
        self.items, y = [], []
        n = pairs.shape[0]
        cov = np.zeros((n, n))
        reference_vectors = {}
        for meta in err["pairs"]:
            ref, tgt = meta["reference"], meta["target"]
            rows = np.flatnonzero((pairs[:, 0] == ref[0]) & (pairs[:, 1] == ref[1]) & (pairs[:, 2] == tgt[0]) & (pairs[:, 3] == tgt[1]))
            curve = np.array([[float(c[3]), float(c[4])] for c in curves
                              if c[2] == "reference" and int(c[0]) == ref[0] and int(c[1]) == ref[1]])
            levels, s_tgt, s_ref = pairs[rows, 4], pairs[rows, 6], pairs[rows, 7]
            self.items.append({"key": f"{tgt[0]}to{tgt[1]}", "rows": rows, "R": levels, "t_ref": curve[:, 0],
                               "R_ref": curve[:, 1], "dX_ref": meta["dX_ref"], "dX": meta["dX"],
                               "dT_ref": meta["dT_ref"], "dT": meta["dT"]})
            u = np.zeros(n)
            u[rows] = err["sigma_X_eq"] / abs(meta["dX"]) / s_tgt
            cov += np.outer(u, u)
            w = reference_vectors.setdefault(tuple(ref), np.zeros(n))
            w[rows] = err["sigma_X_eq"] / abs(meta["dX_ref"]) / s_ref
            noise = np.zeros(n)
            noise[rows] = (err["sigma_X_noise"] / abs(meta["dX"]) / s_tgt) ** 2 + (err["sigma_X_noise"] / abs(meta["dX_ref"]) / s_ref) ** 2
            cov += np.diag(noise)
        for w in reference_vectors.values():
            cov += np.outer(w, w)
        self.y, self.cov = pairs[:, 5], cov

    def requests(self):
        return [Request(i["key"], "continuum.aging.jump_crossing_times", R_ref=i["R_ref"], t_ref=i["t_ref"],
                        dX_ref=i["dX_ref"], dX=i["dX"], dT_ref=i["dT_ref"], dT=i["dT"], R=i["R"]) for i in self.items]

    def model(self, answers):
        out = np.full(self.y.shape, np.nan)
        with np.errstate(invalid="ignore", divide="ignore"):
            for i in self.items:
                out[i["rows"]] = np.log(np.asarray(answers[i["key"]]["t"], dtype=float))
        return out
