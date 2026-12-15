"""Dimensions and unit systems.

Every quantity that crosses the harness/theory boundary is a plain number (or
array) in a *coherent* unit system whose base units are those of mass (M),
length (L), time (T), electric current (I) and temperature (K).  The default
system is SI.  Because the system is coherent, a theory never needs a unit
conversion factor: it combines the inputs and constants it is given.

That makes a cheap integrity probe possible.  The harness can re-ask any
question in a different coherent system (all lengths times 3.7, all times
times 0.21, ...).  A theory that derives its answer from its inputs returns the
same physics; a theory with a dimensional number typed into its source does not.
"""
from __future__ import annotations

import math
import numpy as np

BASE = ("M", "L", "T", "I", "K")
SI = {b: 1.0 for b in BASE}


def parse_dims(dims) -> dict:
    """Accept {'L': 1, 'T': -1}, 'L T^-1', 'L1 T-1', '' or None (dimensionless)."""
    if dims is None or dims == "" or dims == {}:
        return {}
    if isinstance(dims, dict):
        out = {k: float(v) for k, v in dims.items() if float(v) != 0.0}
    else:
        out = {}
        for token in str(dims).replace("*", " ").split():
            token = token.replace("^", "")
            base, power = token[0], token[1:] or "1"
            out[base] = out.get(base, 0.0) + float(power)
    for k in out:
        if k not in BASE:
            raise ValueError(f"unknown base dimension {k!r} in {dims!r}; use {BASE}")
    return out


def factor(dims, system) -> float:
    """Number by which an SI value is multiplied to express it in *system*."""
    f = 1.0
    for base, power in parse_dims(dims).items():
        f *= system.get(base, 1.0) ** power
    return f


def to_system(value, dims, system):
    if value is None:
        return None
    return np.asarray(value, dtype=float) * factor(dims, system) if not np.isscalar(value) \
        else float(value) * factor(dims, system)


def from_system(value, dims, system):
    f = factor(dims, system)
    return np.asarray(value, dtype=float) / f if not np.isscalar(value) else float(value) / f


def random_system(rng) -> dict:
    """A coherent unit system with base units rescaled by factors in [1e-3, 1e3]."""
    return {b: float(10.0 ** rng.uniform(-3.0, 3.0)) for b in BASE}


def describe(dims) -> str:
    d = parse_dims(dims)
    if not d:
        return "1"
    return " ".join(f"{b}^{d[b]:g}" if d[b] != 1 else b for b in BASE if b in d)
