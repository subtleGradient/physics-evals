"""Read-only companion to the Aylott decision note. Standard library, Python 3.10+.

Run from physics-evals with python3 -IB /path/to/aylott-checks.py
Use --synthetic-only without any checkout. No harness or board writes.
"""
from pathlib import Path
from math import cos, sin, pi, atan2, radians, remainder, isclose
from hashlib import sha256
from argparse import ArgumentParser
import runpy


def checked(path, digest):
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Different source at {path}. Inspect changes before comparing.")
    return path


def audit(root, outputs):
    raw = checked(root / "data/weihs-1998/scanblue1_R.dat",
                  "709711e841927292c9923d76f09aee7f6af886dfdcfac8af9502235182365e55")
    rows = [line.split() for line in raw.read_text(encoding="latin1").splitlines()[4:] if line.split()]
    assert len(rows) == 42 and all(len(row) == 40 for row in rows)
    duplicates = [(i,j) for i in range(1,len(rows),2) for j in range(0,len(rows),2) if rows[i] == rows[j]]
    assert duplicates == [(27,28)] and float(rows[27][0]) == 35 and rows[29] != rows[28]
    print("Identical scored/calibration lines (1-based)", [(i+5,j+5) for i,j in duplicates])
    c = runpy.run_path(str(checked(outputs / "continuum_checks.py",
                                  "6246ba1b415414aa9b74c845a63e498f77db1edcc679f5de42e90522061aee42")))
    c["check_source"](root)
    train = c["observations"](0, range(4))
    score = c["observations"](1, range(4))
    # In this separate historical script the voltage coordinate is U / 100.
    clean_train = [t for t in train if t[0] != .35]
    clean_test = [t for t in score if t[0] != .35]
    assert len(clean_train) == 80 and len(clean_test) == 76
    print("Retrospective response-curve fits. Strict chi-square, no prediction error added.")
    print("Calibration, test, common (5), factorized (7), independent (8)")
    for tr, te in [(train,score), (clean_train,score), (clean_train,clean_test)]:
        assert tr is train or not ({x[0] for x in tr} & {x[0] for x in te})
        chisq = [c["squared"](c["residuals"](c["fit"](tr,n),te)) for n in (5,7,8)]
        print(len(tr), len(te), *(f"{v:.6f}" for v in chisq))
    print("Earlier leave-one-switch-pair checks on the original split")
    c["innsbruck"]()
    print("Earlier ideal readout checks")
    read = runpy.run_path(str(checked(outputs / "c4_readout_checks.py",
                                     "93c77b6ca94556ef21474f98c1ebf5b81bc84c27983dc06b93852519105901ce")))
    read["psi_minus"]()
    read["stretched"]()


def synthetic():
    # Director angles. The phase circle uses twice these angles. This stretch has unit norm.
    a, b = cos(pi/8), sin(pi/8)
    def ports(angle):
        return angle, angle + pi/2

    def first(z):
        return (a*cos(z))**2 + (b*sin(z))**2

    def anchor(z):
        return atan2(b*sin(z), a*cos(z))

    def response(offset, eps):
        # Integrate the candidate density over the positive sign arc, with no Born shortcut.
        def primitive(d):
            return ((1-eps)*sin(d) - eps*sin(7*d))/2
        d = remainder(2*offset, 2*pi)
        return primitive(min(pi/2, d+pi/2)) - primitive(max(-pi/2, d-pi/2))

    def cells(x, y, eps):
        # Both tables indexed by (A result, B result), with + first.
        ab = [first(i)*response(j-anchor(i),eps) for i in ports(x) for j in ports(y)]
        ba = [first(j)*response(i-anchor(j),eps) for i in ports(x) for j in ports(y)]
        for arr in ab,ba:
            assert min(arr) >= -1e-14 and isclose(sum(arr),1,abs_tol=1e-13,rel_tol=0)
        return ab,ba

    print("Synthetic stretch, A at 22.5 degrees. Max cell gap before averaging, then A+ rates.")
    print("epsilon  B(deg)  max gap     A first    B first    mixture")
    for eps in (0, .02):
        for deg in (0,22.5,45):
            ab,ba = cells(pi/8,radians(deg),eps)
            gap = max(abs(s-t) for s,t in zip(ab,ba))
            p,q = sum(ab[:2]),sum(ba[:2])
            print(f"{eps:6.2f} {deg:6.1f}  {gap:.7f}  {p:.7f}  {q:.7f}  {(p+q)/2:.7f}")
            if eps == 0:
                assert gap < 2e-15
            target = .74286708 if eps and deg == 22.5 else .75
            assert abs((p+q)/2-target) < 1e-8
    for k in range(181):
        x = pi*k/180
        # Compare remote settings within each order. Only Lambert needs to agree across orders.
        hv,diag = cells(x,0,.02),cells(x,pi/4,.02)
        for order in (0,1):
            assert abs(sum(hv[order][:2])-sum(diag[order][:2])) < 2e-14
        for y in (0,pi/8,pi/4):
            ab,ba = cells(x,y,0)
            assert max(abs(s-t) for s,t in zip(ab,ba)) < 2e-14
    print("The rival hides in A's singles at B = 0 and 45 degrees for all 181 sampled A angles.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--outputs", type=Path,
                        default=Path(__file__).resolve().parent)
    parser.add_argument("--synthetic-only", action="store_true")
    args = parser.parse_args()
    synthetic()
    if not args.synthetic_only:
        audit(args.repo, args.outputs)
