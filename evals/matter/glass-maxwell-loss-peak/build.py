"""One case per liquid: the shear loss-peak frequency at every temperature where the same sample
also has a measured Maxwell time eta/G_inf.  Four liquids, 42 temperatures.

The covariance of a case has two parts, both in decades (the comparison is made in log10):
an uncorrelated part per temperature and a part common to all temperatures of one liquid.
Their sizes are in ERROR_MODEL below and are argued in the README; they are not published.
"""
import math

import numpy as np

ERROR_MODEL = {
    # The spectra are sampled at 16 frequencies per decade (archive of 2021, both liquids); a maximum
    # located on that grid is taken to be good to half a step.
    "point_decades": 0.5 / 16.0,
    # eta/G_inf needs G' extrapolated to infinite frequency; allow ten per cent, common to one liquid.
    "common_decades": math.log10(1.1),
}

# liquid: (folder, loss-peak file, Maxwell-time file, format)
#   "log10_hz": column 2 is log10 of a frequency in Hz (for the Maxwell file, of 1/(2 pi tau_M))
#   "seconds":  column 2 is a time in s (1/(2 pi f_peak), or eta/G_inf)
LIQUIDS = {
    "DC704": ("jcp136_081102_2012", "dc704_G.dat", "dc704_tauM.dat", "log10_hz"),
    "5PPE": ("jcp136_081102_2012", "5PPE_G.dat", "5PPE_tau_M.dat", "log10_hz"),
    "squalane": ("jcp154_184508_2021", "squalane_ts_G", "squalane_ts_etaGinf", "seconds"),
    "1,2,6-hexanetriol": ("jcp154_184508_2021", "hexanetriol_ts_G", "hexanetriol_ts_etaGinf", "seconds"),
}

# Questions with no measurement behind them: Maxwell times in s at made-up temperatures.
OFF_GRID = [("a liquid that was not measured", [300.0, 310.0], [2.0e-3, 5.0e-5]),
            ("another", [120.0], [30.0])]


def read(path):
    """{temperature: second column}; comment lines and the zero padding of the 2021 files are skipped."""
    table = {}
    for line in open(path, encoding="utf-8"):
        fields = line.split()
        if not fields or fields[0].startswith("#"):
            continue
        temperature, value = float(fields[0]), float(fields[1])
        if temperature > 0:
            table[temperature] = value
    return table


def build(ctx):
    cases = []
    for liquid, (folder, peak_file, maxwell_file, kind) in LIQUIDS.items():
        peak = read(ctx.data(f"roskilde-glass/{folder}/{peak_file}"))
        maxwell = read(ctx.data(f"roskilde-glass/{folder}/{maxwell_file}"))
        temperatures = sorted(set(peak) & set(maxwell))
        if kind == "log10_hz":
            peak_hz = [10.0 ** peak[t] for t in temperatures]
            maxwell_time = [1.0 / (2.0 * math.pi * 10.0 ** maxwell[t]) for t in temperatures]
        else:
            peak_hz = [1.0 / (2.0 * math.pi * peak[t]) for t in temperatures]
            maxwell_time = [maxwell[t] for t in temperatures]
        n = len(temperatures)
        log_cov = ERROR_MODEL["point_decades"] ** 2 * np.eye(n) + ERROR_MODEL["common_decades"] ** 2 * np.ones((n, n))
        scale = np.array(peak_hz) * math.log(10.0)          # d f = f ln(10) d log10(f)
        cases.append({
            "id": liquid.replace(",", "-"),
            "inputs": {"liquid": liquid, "temperature_k": temperatures, "viscosity_over_shear_modulus_s": maxwell_time},
            "targets": {"shear_loss_peak_frequency_hz": peak_hz},
            "cov": {"shear_loss_peak_frequency_hz": (log_cov * np.outer(scale, scale)).tolist()},
            "meta": {"source": folder, "temperatures": n,
                     "log10_peak_over_maxwell": [math.log10(2.0 * math.pi * f * tau) for f, tau in zip(peak_hz, maxwell_time)]},
        })
    probes = [{"inputs": {"liquid": name, "temperature_k": temperatures, "viscosity_over_shear_modulus_s": times},
               "n": {"shear_loss_peak_frequency_hz": len(times)}} for name, temperatures, times in OFF_GRID]
    return {"cases": cases, "probe_inputs": probes}
