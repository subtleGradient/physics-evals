"""Compare the frozen Lean joint cells to independent exact, real quantum projections."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import subprocess

# H/V amplitude words, up to scale. X and T port integer norms are constant per basis.
bases = {"Z": ((1, 0), (0, 1)), "X": ((1, 1), (1, -1)), "T": ((3, 4), (4, -3))}
spectator = {"HHH": 2, "VVH": 1}
triple = spectator | {"HVV": 1}
parity = triple | {"VHV": 1}
expanded = parity | {"HHH": 1}
cases = {
    "stretch": ({"HH": 2, "VV": 1}, "XX"),
    "ghz": ({"HHH": 1, "VVV": 1}, "XXZ"),
    "compact": (expanded, "XTZ"), "expanded": (expanded, "XTZ"),
    "spectator": (spectator, "XXZ"),
    "triple_ZXZ": (triple, "ZXZ"), "triple_XXZ": (triple, "XXZ"),
    "parity_ZXZ": (parity, "ZXZ"), "parity_XXZ": (parity, "XXZ"),
}


def born(words, settings):
    import math
    masses = []
    # Lean index bit k encodes minus at leg k.
    for i in range(2 ** len(settings)):
        amplitude = sum(weight * math.prod(bases[b][(i >> k) & 1][word[k] == "V"]
                                           for k, b in enumerate(settings))
                        for word, weight in words.items())
        masses.append(amplitude ** 2)
    return [F(m, sum(masses)) for m in masses]


here = Path(__file__).resolve().parent
lean = subprocess.check_output(["lake", "env", "lean", "--run", str(here / "Challenge.lean")],
                               cwd=here.parents[4] / "theories/aylott", text=True)
tol = 1e-12
results = {}
for line in lean.splitlines():
    name, order, *cells = line.split()
    row = [float(c) / 1e8 for c in cells]
    assert min(row) >= 0 and abs(sum(row) - 1) < tol
    results.setdefault(name, {})[order] = row

assert results.keys() == cases.keys()
print("Columns: order, first cell (+...+), last leg +, maximum absolute cell error vs Born")
for name, (words, settings) in cases.items():
    q = born(words, settings)
    rows = results[name]
    orders = ["".join(p) for p in permutations("012"[:len(settings)])]
    assert list(sorted(rows)) == orders + ["mix"]
    print(f"{name} {settings}  Born {q[0]}  last+ {sum(q[:len(q)//2])}")
    for order in orders + ["mix"]:
        row = rows[order]
        assert len(row) == len(q)
        error = max(abs(a - b) for a, b in zip(row, q))
        bad = name in {"expanded", "spectator", "triple_XXZ", "parity_XXZ"}
        expect_gap = bad and (order == "mix" or order.endswith("2"))
        assert error > 1e-9 if expect_gap else error < tol
        print(f"  {order}  {row[0]:.10f}  {sum(row[:len(q)//2]):.10f}  {error:.3g}")
    for i, cell in enumerate(rows["mix"]):
        assert abs(cell - sum(rows[o][i] for o in orders) / len(orders)) < tol

for state, delta in [("triple", F(-2, 45)), ("parity", F(4, 91))]:
    zxz, xxz = (sum(results[state + "_" + s]["mix"][:4]) for s in ("ZXZ", "XXZ"))
    assert abs(xxz - zxz - delta) < tol
    print(f"{state}  C+ ZXZ -> XXZ  {zxz:.10f} -> {xxz:.10f}  delta {xxz-zxz:+.10f}")
