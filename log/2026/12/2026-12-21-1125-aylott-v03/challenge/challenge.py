"""Exact reference for small synthetic ideal preparations. Python 3.10+, stdlib."""
from fractions import Fraction
from itertools import permutations, product
from math import isfinite, prod, sqrt
from pathlib import Path
from struct import pack, unpack
import subprocess
import argparse

HERE = Path(__file__).resolve().parent
TOL = 1e-9
H, V = (1, 0), (0, 1)
# Integer ports of equal length within each basis. Include complex column phases.
bases = {"Z": (H, V), "X": ((1, 1), (1, -1)), "Y": ((1, 1j), (1j, 1)),
         "Q": ((1+2j, -3j), (3, 2+1j)), "T": ((3, 4), (4j, -3j))}


def inner(a, b):
    return sum(x.conjugate()*y for x, y in zip(a, b))


def fixtures():
    yield "stretch", [(3, [H, H]), (2, [V, V])], "ZXQ", None
    yield "GHZ", [(1, [H]*4), (1, [V]*4)], "ZX", None
    yield "W", [(1, [V, H, H]), (1, [H, V, H]), (1, [H, H, V])], "ZX", None
    yield "spectator", [(2, [H, H, H]), (1, [V, V, H])], "ZXQ", None
    yield "weighted", [(2, [H, H, H]), (1, [V, V, H]), (1, [H, V, V])], "ZXQ", None
    yield "dark", [(1, [H, H, H])], "ZXQ", None
    yield "dark-split", [(1, [(1, 1j), H, H]), (1, [(1, -1j), H, H])], "ZXQ", "dark"
    yield "Hardy", [(1, [H, H]), (1, [H, V]), (1, [V, H])], "ZX", None
    yield "two-pairs", [(1, [a, a, b, b]) for a, b in product((H, V), repeat=2)], "ZQ", None
    # Equivalent encodings of one complex nonorthogonal tensor.
    p = [(1+2j, [(1, 1j), (2, 1-1j), (1, -2j)]),
         (2-1j, [(1j, 2), (2j, 1), (3, -1)]),
         (-3j, [(1, 3), (2, -3j), (1+2j, -1)])]
    yield "complex", p, "ZYQ", None
    yield "dense", [(sum(w*prod(x[k] for x, k in zip(xs, bits)) for w, xs in p),
                     [(H, V)[k] for k in bits]) for bits in product((0, 1), repeat=3)], "ZYQ", "complex"
    yield "gauge", [(-1j*w, [tuple(1j*x for x in xs[0]), *xs[1:]]) for w, xs in p[::-1]], "ZYQ", "complex"
    yield "rescale", [(w*(2**(12-i)), [tuple(x*2**i for x in xs[0]), *xs[1:]])
                      for i, (w, xs) in enumerate(p)], "ZYQ", "complex"
    # Equivalent encodings of a balanced pair with exact zeros in some bases.
    yield "pair", [(1, [H, H]), (1, [V, V])], "ZXYQT", None
    yield "split", [(1, [(1, 1j), H]), (1, [(1, -1j), H]), (2, [V, V])], "ZXYQT", "pair"
    for k in (2, 28):
        yield f"cancel{k}", [(2**k+1, [H, H]), (-2**k, [H, H]), (1, [V, V])], "ZXYQT", "pair"


def reference(pats, ports):
    # Gaussian integers in complex floats. Bound every partial product/sum by
    # the corresponding expansion using l1 norms of real + imaginary parts.
    def bound(z):
        assert int(z.real) == z.real and int(z.imag) == z.imag
        return abs(int(z.real)) + abs(int(z.imag))
    for a, b in ports:
        assert inner(a, b) == 0 and inner(a, a) == inner(b, b) != 0
    assert sum(max(1, bound(w))*prod(max(1, sum(map(bound, x))) * max(sum(map(bound, u)) for u in uv)
                             for x, uv in zip(xs, ports)) for w, xs in pats) < 2**52
    masses = []
    for i in range(2**len(ports)):
        z = sum(w*prod(inner(uv[i >> k & 1], x) for k, (uv, x) in enumerate(zip(ports, xs)))
                for w, xs in pats)
        masses.append(int(z.real)**2 + int(z.imag)**2)
    exact = [Fraction(m, sum(masses)) for m in masses]
    broken = [prod(sum(p for j, p in enumerate(exact) if (i ^ j) & (1 << k) == 0)
                   for k in range(len(ports))) for i in range(len(exact))]
    return exact, broken


def encode(pats, ports):
    def bits(x):
        return str(unpack(">Q", pack(">d", x))[0])
    values = [z/sqrt(inner(u, u).real) for uv in ports for u in uv for z in u]
    for w, xs in pats:
        values += [w] + [z for x in xs for z in x]
    return f"{len(ports)} {len(pats)} " + " ".join(bits(x) for z in values for x in (z.real, z.imag))


def run(row, cases):
    batch = "\n".join(encode(p, u) for _, _, p, u, _ in cases) + "\n"
    raw = subprocess.check_output(["lake", "env", "lean", "--run", str(HERE/"Probe.lean")],
                                  cwd=row, input=batch, text=True)
    lines = iter(raw.splitlines())
    for name, s, p, u, ref in cases:
        orders = ["".join(o) for o in permutations("0123"[:len(s)])]
        rows = {}
        for expected in orders + ["chain", "broken"]:
            key, *bits = next(lines).split()
            assert key == expected and len(bits) == 2**len(s), (name, s, key, expected)
            rows[key] = [unpack(">d", pack(">Q", int(b)))[0] for b in bits]
        yield name, s, rows, reference(p, u), ref
    assert next(lines, None) is None


def compare(row):
    cases = [(name, "".join(s), p, [bases[k] for k in s], ref)
             for name, p, alphabet, ref in fixtures() for s in product(alphabet, repeat=len(p[0][1]))]
    tables, stats = {}, {}
    print("family       sets invalid   order_err      spread       chain      broken      prefix    encoding       total")
    for name, s, rows, truth, ref in run(row, cases):
        m = stats.setdefault(name, dict(sets=0, invalid=0, order=0., span=0., chain=0., broken=0.,
                                        prefix=0., encoding=0. if ref else None, total=0.))
        def update(k, err):
            if isfinite(err):
                m[k] = max(m[k], abs(err))
        m["sets"] += 1
        tables[name, s] = rows, truth
        if ref:
            assert tables[ref, s][1] == truth
        for key, cells in rows.items():
            if any(not (-TOL <= x <= 1+TOL) for x in cells):
                m["invalid"] += 1
            update("total", 1-sum(cells))
            for i, x in enumerate(cells):
                update("order" if key.isdigit() else key, x - float(truth[key == "broken"][i]))
                if ref:
                    update("encoding", x - tables[ref, s][0][key][i])
        for col in zip(*(v for k, v in rows.items() if k.isdigit())):
            update("span", max(col) - min(col))
        for (other, t), (alt, _) in tables.items():
            if other != name or sum(a != b for a, b in zip(s, t)) != 1:
                continue
            bit = 1 << next(k for k in range(len(s)) if s[k] != t[k])
            for key, cells in rows.items():
                for i, x in enumerate(cells):
                    if i & bit == 0:
                        update("prefix", x + cells[i+bit] - (alt[key][i] + alt[key][i+bit]))
    failed = set()
    for name, m in stats.items():
        print(f"{name:12} {m['sets']:4} {m['invalid']:7}",
              *(f"{v:11.3g}" if v is not None else "          —" for v in list(m.values())[2:]))
        if max(v for v in list(m.values())[1:] if v is not None) > TOL:
            failed.add(name)
    print(f"{len(cases)} settings, {sum(len(v[0]) for v in tables.values())} tables. Failed:", sorted(failed))
    for s in ("XXX", "XZZ", "XXZ"):
        rows, (q, _) = tables["W", s]
        print(f"W {s} chain +++ {rows['chain'][0]:.12g} vs {q[0]}, C+ {sum(rows['chain'][:4]):.12g} vs {sum(q[:4])}")
    for name, s, i in (("Hardy", "XX", 3), ("Hardy", "XZ", 1), ("Hardy", "ZX", 2),
                       ("Hardy", "ZZ", 3), ("dark-split", "ZZZ", 1), ("cancel28", "ZZ", 0)):
        rows, (q, _) = tables[name, s]
        print(f"{name} {s} chain cell {i} {rows['chain'][i]:.12g} vs {q[i]}")
    return failed


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("row", type=Path, help="built theories/aylott directory")
    parser.add_argument("--parent", action="store_true")
    parser.add_argument("--strict", action="store_true", help="also reject ill-conditioned stress failure")
    args = parser.parse_args()
    failures = compare(args.row)
    if args.parent:
        assert "W" in failures and not failures.intersection({"GHZ", "stretch", "pair"})
    else:
        assert failures <= (set() if args.strict else {"cancel28"}), failures
