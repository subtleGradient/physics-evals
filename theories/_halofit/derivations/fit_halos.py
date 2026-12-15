#!/usr/bin/env python3
"""Fit the table of the _halofit fixture: per galaxy, an NFW halo (amplitude A in (km/s)^2, scale radius
r_s in kpc) and a stellar mass-to-light scale s, to the whole observed rotation curve.

    python3 theories/_halofit/derivations/fit_halos.py        (from the repository root; writes ../halos.json)

Objective: sum over points of ((V_model - V_obs) / errV)^2 + (log10 s / 0.1)^2, i.e. the published per-point
errors and the population-synthesis scatter as a prior on s.  This deliberately uses ALL data of the eval,
holdout included: the fixture is a ceiling, not an entry.
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from harness import evalspec  # noqa: E402


def mu(y):
    return np.log1p(y) - y / (1.0 + y)


def main():
    evaluation = evalspec.load("galaxies/sparc-rotation-curves")
    shared = evalspec.BuildContext(evaluation.directory).pack_module()
    ctx = evalspec.BuildContext(evaluation.directory)
    values = shared.adopted(ctx)
    table_out = {}
    for name, row, table in shared.galaxies(ctx):
        gas, disk, bulge = shared.components_squared(table, values)
        radius, speed, error = table[:, 0], table[:, 1], table[:, 2]

        def model(p):
            y = radius / 10.0 ** p[1]
            return np.sqrt(np.maximum(gas + 10.0 ** p[2] * (disk + bulge) + 10.0 ** p[0] * mu(y) / y, 1.0))

        def residuals(p):
            return np.concatenate([(model(p) - speed) / error, [p[2] / values["upsilon_scatter_dex"]]])

        best = None
        for amplitude in (4.0, 5.0, 6.0):
            for scale in (0.3, 1.0, 1.7):
                fit = least_squares(residuals, [amplitude, scale, 0.0], bounds=([1.0, -1.0, -0.5], [8.0, 3.0, 0.5]))
                if best is None or fit.cost < best.cost:
                    best = fit
        inputs = shared.inputs_of(row, table, values)
        key = "|".join(str(inputs[field]) for field in ("distance_mpc", "inclination_deg", "disk_scale_length_kpc", "hubble_type"))
        if key in table_out:
            raise SystemExit(f"key collision for {name}: {key}")
        table_out[key] = [round(float(value), 3) for value in best.x]
    path = Path(__file__).resolve().parents[1] / "halos.json"
    path.write_text(json.dumps(table_out, indent=0, sort_keys=True) + "\n")
    print(f"wrote {path} with {len(table_out)} galaxies, {3 * len(table_out)} fitted numbers")


if __name__ == "__main__":
    main()
