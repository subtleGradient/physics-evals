"""One case per galaxy: the inner half of the rotation curve is offered as
calibration data, the outer half is scored.

Covariance of the scored points: the error model of galaxies/sparc-rotation-curves
conditioned on the inner half,

    C(outer | inner) = C_oo - C_oi C_ii^-1 C_io ,

that is, what the per-point errors and the per-galaxy modes (inclination,
distance, mass-to-light, gas) leave undetermined once the inner points are known.
"""
import numpy as np

MIN_POINTS = 8          # at least 4 calibration points and 4 scored points


def split(table):
    """(inner, outer) index arrays: the inner half is the first ceil(n/2) radii."""
    order = np.argsort(table[:, 0], kind="stable")
    half = (table.shape[0] + 1) // 2
    return order[:half], order[half:]


def build(ctx):
    shared = ctx.pack_module()
    values = shared.adopted(ctx)
    cases = []
    for name, row, table in shared.galaxies(ctx, min_points=MIN_POINTS):
        inner, outer = split(table)
        cov = shared.covariance(row, table, values)
        c_ii, c_oi, c_oo = cov[np.ix_(inner, inner)], cov[np.ix_(outer, inner)], cov[np.ix_(outer, outer)]
        conditional = c_oo - c_oi @ np.linalg.solve(c_ii, c_oi.T)
        conditional = 0.5 * (conditional + conditional.T)
        cases.append({
            "id": name,
            "inputs": shared.inputs_of(row, table[outer], values),
            "targets": {"v_circ_kms": table[outer, 1].tolist()},
            "cov": {"v_circ_kms": conditional.tolist()},
            "calibration": {
                "inputs": shared.inputs_of(row, table[inner], values),
                "targets": {"v_circ_kms": table[inner, 1].tolist()},
                "sigma": {"v_circ_kms": table[inner, 2].tolist()},
            },
            "meta": {"quality": row["quality"], "points_inner": int(inner.size), "points_outer": int(outer.size),
                     "radius_split_kpc": float(0.5 * (table[inner[-1], 0] + table[outer[0], 0]))},
        })
    return {"cases": cases}
