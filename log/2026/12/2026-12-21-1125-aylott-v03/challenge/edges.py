"""Additional development checks for exact cancellations and impossible prefixes."""
from itertools import product
from math import isfinite
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from challenge import H, V, TOL, bases, run


def fixtures():
    # Both nontrivial decompositions equal HH + VV exactly over the integers.
    for tag, pats in [
        ("rescaled", [(2**28+1, [H,H]), (-2**27, [(2,0),H]), (1, [V,V])]),
        ("expanded", [(2**27, [(1,1),H]), (2**27, [(1,-1),H]),
                      (1-2**28, [H,H]), (1, [V,V])]),
    ]:
        for a, b in product(bases, repeat=2):
            yield tag, a+b, pats, [bases[a], bases[b]], None
    # A zero residual can have a positive mass of one ulp after a nearly unit arc.
    for a, b in product(range(1,17), repeat=2):
        u = (a,b)
        yield "aligned", "ZZ", [(1, [u,H])], [(u,(-b,a)), (H,V)], None


def main():
    stats = {}
    for tag, _, rows, (truth, broken), _ in run(Path(sys.argv[1]), list(fixtures())):
        m = stats.setdefault(tag, [0,0,0,0.])
        m[0] += 1
        values = [(x,float(y)) for k,v in rows.items()
                  for x,y in zip(v, broken if k == "broken" else truth)]
        if any(not isfinite(x) for x,y in values):
            m[1] += 1
        err = max([abs(x-y) for x,y in values if isfinite(x)] +
                  [abs(sum(v)-1) for v in rows.values() if all(map(isfinite,v))], default=None)
        if err is None:
            continue
        if err > TOL:
            m[2] += 1
        m[3] = max(m[3], err)
    print("Additional tests   settings   nonfinite   finite errors > 1e-9   max finite error")
    for k,(n,bad,fail,err) in stats.items():
        print(f"{k:16} {n:10} {bad:11} {fail:22} {err:18.3g}")
    if "--report-only" not in sys.argv:
        assert all(bad + fail == 0 for n,bad,fail,err in stats.values())


if __name__ == "__main__":
    main()
