"""GW170817 / GRB 170817A: how much later (or earlier) than light does a gravitational wave arrive?

Measured: the gamma-ray burst began dt = 1.74 +- 0.05 s after the gravitational-wave merger
time.  With a source at distance D, photons emitted t_emit after the gravitational-wave peak,
and a gravitational wave that lags light by the fraction 'lag' of the light travel time,

    dt = t_emit - lag * D / c.

t_emit is not measured.  The paper's astrophysical assumption is 0 <= t_emit <= 10 s; the eval
treats t_emit as its own bounded nuisance (the same for every theory) and minimises chi-squared
over it.  Any lag inside the published window [-6.5e-16, +3.1e-15] therefore scores chi2 = 0,
and outside it chi2 grows with the 0.05 s timing error.  D is the paper's conservative 26 Mpc.
"""
import math

import numpy as np
import yaml

from pe.evals import Eval as Base, Request, Score

AU = 149597870700.0                       # m, exact (IAU 2012)
PARSEC = 648000.0 / math.pi * AU          # m, exact (IAU 2015)
C = 299792458.0                           # m/s, exact


class Eval(Base):
    def load(self):
        d = yaml.safe_load(self.data_path("gw170817_grb170817a.yaml").read_text(encoding="utf-8"))
        self.y = [d["arrival_delay_s"]]
        self.sigma = [d["arrival_delay_sigma_s"]]
        self.light_time = d["distance_Mpc"] * 1.0e6 * PARSEC / C          # s
        self.window = tuple(d["emission_delay_window_s"])
        self.f = np.asarray(d["request_frequencies_Hz"], dtype=float)

    def requests(self):
        return [Request("speed", "gw.propagation.lag", f=self.f)]

    def evaluate(self, ask, which="all"):
        lag = np.asarray(self.answers(ask)["speed"]["lag"], dtype=float)
        if not np.all(np.isfinite(lag)):
            return Score(float("inf"), 1, info={"reason": "non-finite prediction"})
        # The merger time is fixed by the whole chirp; use the mean lag over the band.
        shift = float(np.mean(lag)) * self.light_time                      # s by which the GW is late
        t_emit = min(max(self.y[0] + shift, self.window[0]), self.window[1])   # best allowed emission delay
        z = (self.y[0] - (t_emit - shift)) / self.sigma[0]
        return Score(z * z, 1, k_nuisance=0,
                     info={"mean_lag": float(np.mean(lag)), "t_emit_s": t_emit,
                           "allowed_lag": [(self.window[0] - self.y[0]) / self.light_time,
                                           (self.window[1] - self.y[0]) / self.light_time]})

    def model(self, answers):   # not used (evaluate is overridden); kept for completeness
        lag = float(np.mean(answers["speed"]["lag"]))
        return [min(max(self.y[0] + lag * self.light_time, self.window[0]), self.window[1]) - lag * self.light_time]
