#!/usr/bin/env python3
"""Extract the shear-spectrum eval data from the Roskilde 'Glass and Time' archives.

Usage:  python3 extract.py            (run inside evals/lab/shear-spectrum-<liquid>/)
Reads   ~/Uploads/15_datasets-extra-hepdata-glass-cavitation/data3/glass-roskilde/
            roskilde_J_Chem_Phys_138_12A543.zip      (the spectra and viscosities used as data)
            roskilde_J_Chem_Phys_123_234511.zip      (an independent 2005 campaign on the same liquids,
                                                      used only to estimate reproducibility)
Writes  data/spectra.tsv, data/landmarks.tsv, data/error_model.json

Every number written is either copied from the archive or computed from archive numbers by the
procedure in this file; nothing is typed in.  The procedure is the same for both liquids and was
fixed before any theory was scored.
"""
import io
import json
import os
import sys
import zipfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
LIQUID = {"shear-spectrum-dc704": "DC704", "shear-spectrum-5ppe": "PPE"}[HERE.name]
ROOT = Path(os.path.expanduser("~/Uploads/15_datasets-extra-hepdata-glass-cavitation/data3/glass-roskilde"))
Z2013 = ROOT / "roskilde_J_Chem_Phys_138_12A543.zip"
Z2005 = ROOT / "roskilde_J_Chem_Phys_123_234511.zip"

RESOLUTION_GPA = 0.01     # points with a modulus component below this are not used (negative values
                          # of either sign and of this size occur at the low-frequency end of the files)
HALF_WINDOW = 3           # loss-peak position: parabola through 2*3+1 points of ln G'' against ln f
MARGIN = 10               # a temperature is used when the G'' maximum is at least this many grid points
                          # from either end of its measured frequency range
THIN = 2                  # every second frequency is kept


def table(z, name):
    return np.genfromtxt(io.BytesIO(z.read(name)))


def campaign(zpath, prefix, liquid):
    with zipfile.ZipFile(zpath) as z:
        d = f"{prefix}/{liquid}/"
        T = table(z, d + "shearTemp.dat").ravel()
        f = table(z, d + "shearFr.dat").ravel()
        re, im = table(z, d + "shearRe.dat"), table(z, d + "shearIm.dat")
        visc = table(z, d + "shearViscosity.dat") if d + "shearViscosity.dat" in z.namelist() else None
    re = np.where(re == 0.0, np.nan, re)      # the 2005 archive marks 'no data' with 0
    im = np.where(im == 0.0, np.nan, im)
    return T, f, re, im, visc


def peak(f, loss, half=HALF_WINDOW):
    """Loss-peak frequency and height from a parabola in log-log around the largest point."""
    i = int(np.nanargmax(loss))
    lo, hi = i - half, i + half + 1
    if lo < 0 or hi > len(f) or not np.all(np.isfinite(loss[lo:hi])) or np.any(loss[lo:hi] <= 0):
        return None
    c = np.polyfit(np.log(f[lo:hi]), np.log(loss[lo:hi]), 2)
    x = -c[1] / (2 * c[0])
    return float(np.exp(x)), float(np.exp(np.polyval(c, x))), i


def usable(f, loss, column_ok):
    got = peak(f, loss)
    if got is None:
        return None
    idx = np.flatnonzero(column_ok)
    if got[2] - idx.min() < MARGIN or idx.max() - got[2] < MARGIN:
        return None
    return got


def normalised(f, re, im):
    """(ln f/f_peak, ln G'/G''_peak, ln G''/G''_peak) for one temperature, resolution cut applied."""
    ok = np.isfinite(im) & np.isfinite(re)
    got = usable(f, np.where(ok, im, np.nan), ok)
    if got is None:
        return None
    fp, gp, _ = got
    a = ok & (re >= RESOLUTION_GPA)
    b = ok & (im >= RESOLUTION_GPA)
    return (np.log(f[a] / fp), np.log(re[a] / gp)), (np.log(f[b] / fp), np.log(im[b] / gp)), fp, gp


def reproducibility():
    """Campaign-to-campaign differences (2005 against 2013) for both liquids.

    Shape: at each 2013 temperature, the 2005 temperature with the closest loss-peak frequency is
    taken (only if within 0.5 decade), both are normalised by their own loss peak, and the rms
    difference of ln(G/G''_peak) on the common range is recorded.  Level: the ratio of G''_peak of
    the two campaigns at that pair of temperatures.  Returns per-liquid lists."""
    out = {}
    for liquid in ("DC704", "PPE"):
        T1, f1, re1, im1, _ = campaign(Z2005, "J_Chem_Phys_123_234511_data", liquid)
        T2, f2, re2, im2, _ = campaign(Z2013, "J_Chem_Phys_138_12A543_data", liquid)
        old = {t: normalised(f1, re1[:, j], im1[:, j]) for j, t in enumerate(T1)}
        old = {t: v for t, v in old.items() if v is not None}
        shape, level, pairs = [], [], []
        for j, t in enumerate(T2):
            new = normalised(f2, re2[:, j], im2[:, j])
            if new is None or not old:
                continue
            t_old = min(old, key=lambda k: abs(np.log10(old[k][2] / new[2])))
            if abs(np.log10(old[t_old][2] / new[2])) > 0.5:
                continue
            for part in (0, 1):
                (x1, y1), (x2, y2) = old[t_old][part], new[part]
                common = (x1 > x2.min()) & (x1 < x2.max())
                if common.sum() < 5:
                    continue
                diff = y1[common] - np.interp(x1[common], x2, y2)
                shape.append(float(np.sqrt(np.mean(diff ** 2))))
            level.append(float(np.log(old[t_old][3] / new[3])))
            pairs.append([float(t), float(t_old)])
        out[liquid] = {"shape_rms": shape, "ln_level_ratio": level, "pairs_T2013_T2005": pairs}
    return out


def main():
    T, f, re, im, visc = campaign(Z2013, "J_Chem_Phys_138_12A543_data", LIQUID)
    rep = reproducibility()
    all_shape = np.concatenate([rep[k]["shape_rms"] for k in rep])
    all_level = np.concatenate([rep[k]["ln_level_ratio"] for k in rep])
    # a difference of two campaigns has twice the variance of one
    sigma_shape = float(np.sqrt(np.mean(all_shape ** 2) / 2.0))
    sigma_level = float(np.sqrt(np.mean(all_level ** 2) / 2.0))

    spectra, landmarks = [], []
    for j, t in sorted(enumerate(T), key=lambda p: p[1]):
        ok = np.isfinite(im[:, j]) & np.isfinite(re[:, j])
        got = usable(f, np.where(ok, im[:, j], np.nan), ok)
        row = visc[visc[:, 0] == t]
        if got is None or len(row) == 0:
            continue
        log_eta = row[0, 1:]                                  # three methods, log10(eta / Pa s), NaN if not applicable
        shear_methods = log_eta[:2][np.isfinite(log_eta[:2])]  # TTS extrapolation, dc limit of G/(i omega)
        if shear_methods.size == 0:
            continue
        available = log_eta[np.isfinite(log_eta)]
        fp, gp, ipk = got
        # peak-position uncertainty: spread over parabola windows of 2..5 points either side
        alt = [peak(f, np.where(ok, im[:, j], np.nan), h) for h in (2, 3, 4, 5)]
        ln_fp = np.log([a[0] for a in alt if a is not None])
        landmarks.append((t, fp, float(ln_fp.max() - ln_fp.min()) / 2.0, gp,
                          float(np.mean(shear_methods)), float(available.max() - available.min()) / 2.0,
                          *[v for v in log_eta]))
        idx = np.flatnonzero(ok)[::THIN]
        ln_f = np.log(f)
        for i in idx:
            use_s = re[i, j] >= RESOLUTION_GPA
            use_l = im[i, j] >= RESOLUTION_GPA
            if not (use_s or use_l):
                continue
            spectra.append((t, f[i], re[i, j], im[i, j], int(use_s), int(use_l)))
    landmarks = np.array(landmarks)
    # eta uncertainty: half-range of the available methods at that temperature, but not less than the
    # rms of those half-ranges over the temperatures used (a method-to-method scatter floor)
    floor = float(np.sqrt(np.mean(landmarks[:, 5] ** 2)))
    sigma_log_eta = np.maximum(landmarks[:, 5], floor)

    data = HERE / "data"
    data.mkdir(exist_ok=True)
    with open(data / "spectra.tsv", "w") as out:
        out.write("# Shear modulus of %s, Roskilde archive J_Chem_Phys_138_12A543, files shearTemp/Fr/Re/Im.dat\n" % LIQUID)
        out.write("# every %dth frequency; use_* = 1 when that component is at least %g GPa\n" % (THIN, RESOLUTION_GPA))
        out.write("T_K\tf_Hz\tG_storage_GPa\tG_loss_GPa\tuse_storage\tuse_loss\n")
        for r in spectra:
            out.write("%.4f\t%.7e\t%.7e\t%.7e\t%d\t%d\n" % r)
    with open(data / "landmarks.tsv", "w") as out:
        out.write("# Per-temperature landmarks of %s.  f_peak, G_loss_peak: parabola through %d points of ln G'' vs ln f.\n" % (LIQUID, 2 * HALF_WINDOW + 1))
        out.write("# sigma_ln_f_peak: half-range over parabola windows of 5, 7, 9, 11 points.\n")
        out.write("# log10_eta: mean of the two shear-transducer methods (columns 2-3 of shearViscosity.dat) that exist.\n")
        out.write("# sigma_log10_eta: half-range over all available methods, floored at the rms half-range (%.4f).\n" % floor)
        out.write("T_K\tf_peak_Hz\tsigma_ln_f_peak\tG_loss_peak_GPa\tlog10_eta_Pa_s\tsigma_log10_eta\tlog10_eta_TTS\tlog10_eta_dc\tlog10_eta_helmholtz\n")
        for r, s in zip(landmarks, sigma_log_eta):
            out.write("%.4f\t%.7e\t%.5f\t%.6f\t%.6f\t%.5f\t%.6f\t%.6f\t%.6f\n" % (r[0], r[1], r[2], r[3], r[4], s, r[6], r[7], r[8]))
    with open(data / "error_model.json", "w") as out:
        json.dump({"sigma_shape_ln": sigma_shape, "sigma_level_ln": sigma_level,
                   "how": "rms over both liquids of the 2005-vs-2013 campaign differences, divided by sqrt(2); see extract.py",
                   "reproducibility": rep}, out, indent=1)
    print(LIQUID, "temperatures", landmarks[:, 0], "points", len(spectra))
    print("sigma_shape_ln", sigma_shape, "sigma_level_ln", sigma_level, "eta floor (dex)", floor)


if __name__ == "__main__":
    main()
