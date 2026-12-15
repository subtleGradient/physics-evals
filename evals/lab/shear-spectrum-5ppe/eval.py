"""Dynamic shear modulus of a supercooled liquid, from its viscosity and loss-peak frequency.

Data: complex shear modulus G'(f) + i G''(f) measured with the piezoelectric shear-modulus gauge
at Roskilde University (data/spectra.tsv), at the temperatures where the loss peak lies well inside
the measured band.  At each temperature the theory is told two measured landmarks, the steady
shear viscosity and the loss-peak frequency (data/landmarks.tsv), and is asked for G' and G'' at
the measured frequencies.  Scored on ln G' and ln G''.

Error model (data/error_model.json, derived in extract.py from two independent measurement
campaigns on the same liquids; nothing here was tuned to any theory):
  * sigma_shape: uncorrelated, per point, on ln G;
  * sigma_level: one calibration factor common to the whole liquid (fully correlated);
  * per temperature: the viscosity uncertainty (moves every prediction of that temperature
    together) and the loss-peak-frequency uncertainty (slides the spectrum along the frequency
    axis; propagated with the measured logarithmic slope of the data).
"""
import json

import numpy as np

from pe.evals import Eval as Base, Request

GPA = 1.0e9
LN10 = np.log(10.0)


class Eval(Base):
    def load(self):
        spectra = np.loadtxt(self.data_path("spectra.tsv"), comments="#", skiprows=3)
        marks = np.loadtxt(self.data_path("landmarks.tsv"), comments="#", skiprows=5)
        err = json.loads(self.data_path("error_model.json").read_text())
        self.blocks, y, level_rows = [], [], []
        n = 0
        for T, f_peak, s_ln_fp, _g_peak, log_eta, s_log_eta in marks[:, :6]:
            rows = spectra[spectra[:, 0] == T]
            omega = 2.0 * np.pi * rows[:, 1]
            use_s, use_l = rows[:, 4] == 1, rows[:, 5] == 1
            ln_s, ln_l = np.log(rows[use_s, 2] * GPA), np.log(rows[use_l, 3] * GPA)
            ln_w = np.log(omega)
            # measured logarithmic slopes, for propagating the peak-frequency uncertainty
            slope = np.concatenate([np.gradient(ln_s, ln_w[use_s]), np.gradient(ln_l, ln_w[use_l])])
            size = ln_s.size + ln_l.size
            self.blocks.append({"key": f"T{T:g}", "omega": omega, "use_s": use_s, "use_l": use_l,
                                "eta": 10.0 ** log_eta, "omega_peak": 2.0 * np.pi * f_peak,
                                "span": slice(n, n + size), "s_eta": s_log_eta * LN10,
                                "shift": s_ln_fp * (1.0 - slope)})
            y += [ln_s, ln_l]
            n += size
        self.y = np.concatenate(y)
        cov = np.eye(n) * err["sigma_shape_ln"] ** 2 + err["sigma_level_ln"] ** 2
        for b in self.blocks:
            cov[b["span"], b["span"]] += b["s_eta"] ** 2 + np.outer(b["shift"], b["shift"])
        self.cov = cov

    def requests(self):
        return [Request(b["key"], "continuum.viscoelastic.shear_modulus", omega=b["omega"], eta=b["eta"],
                        omega_peak=b["omega_peak"]) for b in self.blocks]

    def model(self, answers):
        out = []
        with np.errstate(invalid="ignore", divide="ignore"):
            for b in self.blocks:
                a = answers[b["key"]]
                out += [np.log(np.asarray(a["G_storage"])[b["use_s"]]), np.log(np.asarray(a["G_loss"])[b["use_l"]])]
        return np.concatenate(out)
