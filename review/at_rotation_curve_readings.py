#!/usr/bin/env python3
"""Readings of the Asymmetric Metric-Tensor galactic statement (Preprint Sect. 11.6 step 7), scored alike.

The text: Newtonian rotation in Zone 1; "As radial acceleration decays, the spatial gradient intersects
the temporal limit" at r_t, written G M_bar / r_t^2 = a0 (a point-mass formula); beyond it a plug flow with
"constitutive acceleration matching" a_2D(r_t) = a_N(r_t) = a0, v_rot^2 = a0 r_t, v_rot^4 = a0 G M_bar.
For a point mass every reading below is the same curve.  For an extended disc they differ:

global        (theories/asymmetric-tensor/modules/galaxies.py, galaxy.rotation_curve)  Newtonian inside
              r_t = sqrt(G M_bar / a0) computed from the TOTAL baryonic mass, then a jump to (a0 G M_bar)^(1/4).
local-rar     (the same module's galaxy.radial_acceleration, "point-mass reading")  g = g_N where the local
              Newtonian acceleration exceeds a0, g = sqrt(a0 g_N) below it.
local-flat    Newtonian until the local Newtonian acceleration first falls to a0 (that radius is r_t), then
              flat at v^2 = a0 r_t (the author's matching condition; continuous by construction).
local-global  Newtonian until the local Newtonian acceleration first falls to a0, then flat at (a0 G M_bar)^(1/4).

Run from the repository root:  python3 review/at_rotation_curve_readings.py
"""
import math, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from harness import constants, evalspec, scoring

C = constants.CONSTANTS["c"][0]; PC = constants.CONSTANTS["pc"][0]; GM_SUN = constants.CONSTANTS["GM_sun"][0]
A0 = C ** 2 / (2 * math.pi * 4200.4e6 * PC)
KPC = 1e3 * PC

def vbar2(inputs):
    gas, disk, bulge = (np.asarray(inputs[k], dtype=float) for k in ("v_gas_kms", "v_disk_kms", "v_bulge_kms"))
    return gas * np.abs(gas) + inputs["upsilon_disk"] * disk * np.abs(disk) + inputs["upsilon_bulge"] * bulge * np.abs(bulge)

def total_gm(inputs):
    bulge = inputs["bulge_luminosity_1e9lsun"]
    stars = inputs["upsilon_disk"] * (inputs["luminosity_1e9lsun"] - bulge) + inputs["upsilon_bulge"] * bulge
    return GM_SUN * 1e9 * (stars + inputs["helium_factor"] * inputs["hi_mass_1e9msun"])

def global_reading(inputs):
    gm = total_gm(inputs)
    rt = math.sqrt(gm / A0) / KPC
    r = np.asarray(inputs["radius_kpc"], dtype=float)
    return np.where(r < rt, np.sqrt(np.maximum(vbar2(inputs), 1.0)), (A0 * gm) ** 0.25 / 1e3)

def local_rar(inputs):
    r = np.asarray(inputs["radius_kpc"], dtype=float) * KPC
    v2 = np.maximum(vbar2(inputs), 1.0) * 1e6
    g = v2 / r
    return np.sqrt(np.where(g > A0, g, np.sqrt(A0 * g)) * r) / 1e3

def _local_transition(inputs):
    """Index of the first point beyond which the local Newtonian acceleration stays below a0, and r_t by
    linear interpolation of g_N(r) between the bracketing points (None if never above a0)."""
    r = np.asarray(inputs["radius_kpc"], dtype=float) * KPC
    v2 = np.maximum(vbar2(inputs), 1.0) * 1e6
    g = v2 / r
    above = np.nonzero(g > A0)[0]
    if above.size == 0:
        return r, v2, 0, r[0]
    last = above[-1]
    if last == len(r) - 1:
        return r, v2, len(r), None
    f = (g[last] - A0) / (g[last] - g[last + 1])
    return r, v2, last + 1, r[last] + f * (r[last + 1] - r[last])

def local_flat(inputs):
    r, v2, first, rt = _local_transition(inputs)
    out = np.sqrt(v2) / 1e3
    if rt is not None:
        out[first:] = math.sqrt(A0 * rt) / 1e3
    return out

def local_global(inputs):
    r, v2, first, rt = _local_transition(inputs)
    out = np.sqrt(v2) / 1e3
    if rt is not None:
        out[first:] = (A0 * total_gm(inputs)) ** 0.25 / 1e3
    return out

if __name__ == "__main__":
    print(f"a0 = {A0:.3e} m/s^2")
    readings = (("global (as implemented)", global_reading), ("local-rar (its own RAR module)", local_rar),
                ("local-flat (v^2 = a0 r_t)", local_flat), ("local-global", local_global))
    for eval_id in ("galaxies/sparc-rotation-curves", "galaxies/sparc-outer-from-inner"):
        ev = evalspec.load(eval_id)
        for name, f in readings:
            ans = {c["id"]: {"outputs": {"v_circ_kms": f(c["inputs"]).tolist()}} for c in ev.cases}
            s = scoring.score_eval(ev, ans)
            print(f"{eval_id:32s} {name:31s} {s['all']['verdict']:8s} median {s['all']['median_case_chi2_per_n']:6.2f} pooled {s['all']['chi2_per_dof']:6.2f} closeness {100*s['all']['closeness']:5.1f}% | holdout median {s['holdout']['median_case_chi2_per_n']:6.2f} pooled {s['holdout']['chi2_per_dof']:6.2f}")
