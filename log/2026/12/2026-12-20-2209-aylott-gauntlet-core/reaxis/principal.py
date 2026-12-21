"""Research candidate only. Run with the repo venv. Contract product patterns,
never assemble a dense state in the candidate. Compare every order before mixing.
"""
from itertools import product, permutations
from math import factorial, prod, sqrt
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[5] / "theories/aylott/derivations"))
from c4_core import H, V, chain, lambert_read

TOL = 1e-9
SIGNS = (1, -1)
X = {1: (H + V) / sqrt(2), -1: (H - V) / sqrt(2)}
Z = {1: H, -1: V}


def principal_axes(pats, k, rest):
    # 2x2 Gram matrix of the two rows of the residual coupling at end k.
    g = np.zeros((2, 2), dtype=complex)
    for u, xs in pats:
        for v, ys in pats:
            overlap = prod(np.vdot(ys[l], xs[l]) for l in rest)
            g += u * v.conjugate() * overlap * np.outer(xs[k], ys[k].conj())
    energy, axes = np.linalg.eigh(g)
    if energy[1] <= 0 or energy[0] < -1e-12 * energy[1]:
        raise ArithmeticError("singular or nonpositive conditional coupling")
    energy = energy.clip(min=0)  # roundoff only
    return zip(energy / energy.sum(), axes.T)


def candidate(pats, ports, order):
    table = {}

    def visit(remaining, active, p, outcomes):
        if p == 0:
            return
        k, *rest = remaining
        if rest:
            axes = list(principal_axes(active, k, rest))
        else:
            force = sum(w * legs[k] for w, legs in active)
            if np.linalg.norm(force) == 0:
                raise ArithmeticError("no force on a positive-mass path")
            axes = [(1.0, force)]
        for sign, port in ports[k].items():
            q = sum(weight * lambert_read(axis, port) for weight, axis in axes)
            outcomes[k] = sign
            if rest:
                clamped = [(w * np.vdot(port, legs[k]), legs) for w, legs in active]
                visit(rest, clamped, p*q, outcomes)
            else:
                table[tuple(outcomes)] = p*q

    visit(order, pats, 1., [None]*len(order))
    return table


def reference(pats, ports):
    # Independent control ONLY. All listed preparations have unit norm.
    return {s: abs(sum(w * prod(np.vdot(port[t], leg)
                                for port, t, leg in zip(ports, s, legs))
                       for w, legs in pats))**2
            for s in product(SIGNS, repeat=len(ports))}


def basis(rng):
    a, b = rng.normal(size=2) + 1j*rng.normal(size=2)
    return {1: np.array([a,b])/np.hypot(abs(a),abs(b)),
            -1: np.array([-b.conjugate(),a.conjugate()])/np.hypot(abs(a),abs(b))}


def states(rng):
    def encode(terms):
        norm = np.linalg.norm(list(terms.values()))
        return [(w/norm, [V if letter == "1" else H for letter in bitstring])
                for bitstring, w in terms.items()]

    yield "stretch", encode({"00": .961, "11": .276})
    yield "GHZ", encode({"000": 1, "111": 1})
    yield "W", encode({"100": 1, "010": 1, "001": 1})
    yield "weighted", encode({"000": 2, "110": 1, "011": 1})
    yield "parity", encode({"000": 2, "110": 1, "011": 1, "101": 1})
    yield "dense", encode({f"{i:03b}": rng.normal() + 1j*rng.normal() for i in range(8)})
    # Same state as GHZ, with an extra nonorthogonal pattern split at A.
    yield "GHZ-split", [(.5, [X[1],H,H]), (.5, [X[-1],H,H]), (1/sqrt(2), [V,V,V])]


def check(name, pats, rng):
    n = len(pats[0][1])
    settings = list(product((X,Z), repeat=n))
    settings.extend(tuple(basis(rng) for _ in range(n)) for _ in range(4))
    for label, rule in [("frozen", chain), ("recomputed", candidate)]:
        error = spread = single = 0.
        undefined = 0
        for ports in settings:
            truth = reference(pats, ports)
            rows = []
            for order in permutations(range(n)):
                # A positive-probability branch can have zero last force in a
                # nonprincipal representation. Keep this as a failed setting.
                try:
                    with np.errstate(invalid="raise", divide="raise"):
                        table = rule(pats, ports, order)
                except FloatingPointError:
                    if label != "frozen" or name != "GHZ-split":
                        raise
                    undefined += 1
                    break
                rows.append([table.get(key, 0.) for key in truth])
            if len(rows) != factorial(n):
                continue
            rows = np.array(rows)
            assert np.isfinite(rows).all() and rows.min() >= -TOL
            assert np.max(abs(rows.sum(axis=1)-1)) < TOL
            assert abs(sum(truth.values())-1) < TOL
            spread = max(spread, np.ptp(rows,axis=0).max())
            error = max(error, abs(rows.mean(axis=0)-list(truth.values())).max())
            single = max(single, abs(rows-list(truth.values())).max())
        print(f"{name:10} {label:10} {len(settings):2} settings  max cell error"
              f"  one order {single:.2e}  order range {spread:.2e}  mixed {error:.2e}"
              f"  undefined settings {undefined}")
        if label == "recomputed" or name in ("GHZ", "stretch"):
            assert max(single, spread, error) < TOL
        elif name == "W":
            assert error > .149
        elif name == "GHZ-split":
            assert undefined > 0


if __name__ == "__main__":
    states_rng = np.random.default_rng(22091)
    for name, pats in states(states_rng):
        check(name, pats, np.random.default_rng(22092))
