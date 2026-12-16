#!/usr/bin/env python3
"""Moments of parton distribution sets, computed from the LHAPDF grid files in the owner's upload.

    python3 data/lhapdf-moments/reduce.py [uploads root] > data/lhapdf-moments/moments.yaml

For every member of every set it computes, by integration over the grid,

  quark_momentum   sum over quark and antiquark flavours of  int_0^1 x f(x, Q) dx      at Q = Q_MOMENTUM
  gluon_momentum   int_0^1 x g(x, Q) dx                                                 at Q = Q_MOMENTUM
  sea_asymmetry    int_{X_LO}^{X_HI} (dbar(x, Q) - ubar(x, Q)) dx                       at Q = Q_SEA

and then, per set, the central value (member 0) and the uncertainty by the set's own prescription:

  hessian (CT18, 90% CL)     0.5 sqrt(sum over pairs (X+ - X-)^2) / 1.645
  hessian (MSHT20, 68% CL)   0.5 sqrt(sum over pairs (X+ - X-)^2)
  replicas (NNPDF4.0)        standard deviation of the replicas
  symmhessian (PDF4LHC21)    sqrt(sum over members (X_i - X_0)^2)

Method.  A grid file holds x f(x, Q) on knots in x and Q.  For the two Q knots that bracket the wanted Q
(in the subgrid that contains it), x f is interpolated in ln x by a cubic spline through the knots and
integrated on 20001 points in ln x from the first knot to x = 1 (momentum: x f e^u du with u = ln x;
number: x f du).  The two results are interpolated linearly in ln Q.  Nothing below the first x knot
(1e-9 or 1e-6) is added; for the momentum that omits less than 1e-5.
"""
import hashlib
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline

SETS = ["CT18NNLO", "MSHT20nnlo_as118", "NNPDF40_nnlo_as_01180", "PDF4LHC21_40"]
Q_MOMENTUM = 2.0                 # GeV
Q_SEA = 54.0 ** 0.5              # GeV; Q^2 = 54 GeV^2
X_LO, X_HI = 0.015, 0.35
QUARKS = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
POINTS = 20001


def read_info(path):
    info = {}
    for line in path.read_text().splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            info[key.strip()] = value.strip()
    return info


def subgrids(path):
    """[(x knots, Q knots, flavour ids, values[x, Q, flavour])] of one member file."""
    blocks = path.read_text().split("---")
    found = []
    for block in blocks[1:]:
        lines = block.strip().splitlines()
        if len(lines) < 4:
            continue
        x = np.array(lines[0].split(), dtype=float)
        q = np.array(lines[1].split(), dtype=float)
        flavours = [int(token) for token in lines[2].split()]
        values = np.array(" ".join(lines[3:]).split(), dtype=float).reshape(len(x), len(q), len(flavours))
        found.append((x, q, flavours, values))
    return found


def integral(x, xf, lo, hi, weight):
    """int_lo^hi xf(x) x^weight d ln x, cubic spline in ln x."""
    u = np.linspace(np.log(max(lo, x[0])), np.log(hi), POINTS)
    y = CubicSpline(np.log(x), xf)(u) * np.exp(weight * u)
    return float(np.sum(0.5 * (y[1:] + y[:-1]) * np.diff(u)))


def at_scale(grids, q_target, function):
    for x, q, flavours, values in grids:
        if q[0] <= q_target <= q[-1]:
            j = int(np.searchsorted(q, q_target))
            j = min(max(j, 1), len(q) - 1)
            low = function(x, flavours, values[:, j - 1, :])
            high = function(x, flavours, values[:, j, :])
            t = (np.log(q_target) - np.log(q[j - 1])) / (np.log(q[j]) - np.log(q[j - 1]))
            return low + t * (high - low)
    raise ValueError(f"Q = {q_target} outside every subgrid")


def quark_momentum(x, flavours, values):
    return sum(integral(x, values[:, flavours.index(f)], 0.0, 1.0, 1.0) for f in QUARKS if f in flavours)


def gluon_momentum(x, flavours, values):
    return integral(x, values[:, flavours.index(21)], 0.0, 1.0, 1.0)


def sea_asymmetry(x, flavours, values):
    return integral(x, values[:, flavours.index(-1)] - values[:, flavours.index(-2)], X_LO, X_HI, 0.0)


def uncertainty(kind, level, members):
    central, rest = members[0], np.array(members[1:])
    if kind == "replicas":
        return float(np.std(rest, ddof=1))
    if kind == "symmhessian":
        return float(np.sqrt(np.sum((rest - central) ** 2)))
    if kind == "hessian":
        size = 0.5 * float(np.sqrt(np.sum((rest[0::2] - rest[1::2]) ** 2)))
        return size / 1.645 if level == "90" else size
    raise ValueError(kind)


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "Uploads") / "09_lhapdf-parton-distributions"
    print("# Written by data/lhapdf-moments/reduce.py; do not edit.  Method and definitions in that file.")
    print(f"q_momentum_gev: {Q_MOMENTUM}")
    print(f"q_sea_gev: {Q_SEA:.6f}")
    print(f"x_range_sea: [{X_LO}, {X_HI}]")
    print("sets:")
    for name in SETS:
        folder = root / name
        info = read_info(folder / f"{name}.info")
        count = int(info["NumMembers"])
        rows = {"quark_momentum": [], "gluon_momentum": [], "sea_asymmetry": []}
        for member in range(count):
            grids = subgrids(folder / f"{name}_{member:04d}.dat")
            rows["quark_momentum"].append(at_scale(grids, Q_MOMENTUM, quark_momentum))
            rows["gluon_momentum"].append(at_scale(grids, Q_MOMENTUM, gluon_momentum))
            rows["sea_asymmetry"].append(at_scale(grids, Q_SEA, sea_asymmetry))
        kind, level = info["ErrorType"], info.get("ErrorConfLevel", "68").split(".")[0]
        digest = hashlib.sha256((folder / f"{name}_0000.dat").read_bytes()).hexdigest()
        print(f"  {name}:")
        print(f"    reference: \"{info.get('Reference', '')}\"")
        print(f"    members: {count}")
        print(f"    error_type: {kind}")
        print(f"    confidence_level_percent: {level}")
        print(f"    sha256_member_0000: {digest}")
        for key, values in rows.items():
            print(f"    {key}: {{central: {values[0]:.6f}, sigma: {uncertainty(kind, level, values):.6f}}}")
        total = rows["quark_momentum"][0] + rows["gluon_momentum"][0]
        print(f"    momentum_sum_quarks_plus_gluon: {total:.6f}")


if __name__ == "__main__":
    main()
