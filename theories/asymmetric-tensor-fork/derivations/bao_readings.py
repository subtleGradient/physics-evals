"""The CLE Preprint's two distances against the shape of flat Lambda-CDM, at the DESI DR2 redshifts.

No data are read here: the comparison is with the Lambda-CDM distances that reproduce the BAO
ratios to a per cent (status-quo passes desi-dr2-bao at chi2/dof 0.86).  What BAO tests with the
ruler profiled is the ratio D_M / D_H; a reading whose ratio to Lambda-CDM's varies with z by more
than a few per cent cannot pass.  Output in bao_readings.out.
"""
import numpy as np
from scipy.integrate import quad

OMEGA_M = 0.295                                   # status-quo's value
E = lambda z: np.sqrt(OMEGA_M * (1 + z) ** 3 + 1 - OMEGA_M)
zs = np.array([0.30, 0.51, 0.71, 0.93, 1.32, 1.49, 2.33])
dm_lcdm = np.array([quad(lambda x: 1 / E(x), 0, z)[0] for z in zs])
dh_lcdm = 1 / E(zs)
r_opt = zs / 2 + np.log1p(2 * zs) / 4
r_true = np.log1p(zs)
dh_true = 1 / (1 + zs)
dh_opt = (1 + zs) / (2 * zs + 1)
readings = {"original: D_M = r_opt, D_H = K/(1+z)": r_opt / dh_true,
            "R_h = ct: D_M = r_true, D_H = K/(1+z)": r_true / dh_true,
            "optical both: D_M = r_opt, D_H = d r_opt/dz": r_opt / dh_opt}
print("ratio of the model's D_M/D_H to flat Lambda-CDM's, normalised to 1 at z = 0.51 (the ruler is profiled):")
print("z      " + "  ".join(f"{z:6.2f}" for z in zs))
for name, ratio in readings.items():
    rel = ratio / (dm_lcdm / dh_lcdm)
    rel = rel / rel[1]
    print(f"{name:48s} " + "  ".join(f"{r:6.3f}" for r in rel))
