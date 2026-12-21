"""Synthetic C4 detector pilot. Python 3.10+, no files, fits or Monte Carlo.

All angles are directors in radians, except delta (the doubled-phase offset).
Integrate over z = sin(delta), uniform by the assumed Lambert law. Midpoints
only label intervals on which a bit and all threshold responses are constant.
"""
from bisect import bisect_right
from collections import Counter
from itertools import pairwise
from math import asin, atan2, cos, pi, radians, remainder, sin, sqrt

A, B = 0.961, 0.276  # preparation in the earlier ideal NIST geometry fixture
P = A**2 / (A**2 + B**2)
C = 2 * P - 1
Q = 1 / sqrt(2)  # high drive iff |z| < Q
EPS = 2e-13
CUTS = sorted(sign*r for r in [Q, C/2, C, (1+C)/2] for sign in [-1, 1])


def arcs(anchor, analyzer):
    """Yield (sign bit, representative z, probability) for each partition cell."""
    d = remainder(2 * (anchor - analyzer), 2 * pi)
    # Sign changes at delta = (k+1/2) pi - d. Include all instrument cuts.
    cuts = {-1, 1, *CUTS}
    for k in (-1, 0):
        delta = (k + 0.5) * pi - d
        if -pi/2 < delta < pi/2:
            cuts.add(sin(delta))
    for lo, hi in pairwise(sorted(cuts)):
        z = (lo + hi) / 2
        yield cos(asin(z) + d) > 0, z, (hi - lo) / 2


def table(atoms):
    out = Counter()
    for event, mass in atoms:
        assert mass >= 0
        out[event] += mass
    assert abs(sum(out.values()) - 1) < EPS
    return out


def distance(x, y):
    return max(abs(x[k] - y[k]) for k in x.keys() | y.keys())


def mixture(x, y):
    return table((k, (x[k] + y[k])/2) for k in x.keys() | y.keys())


def stretch(first, second):
    """C5 first axis and two independent Lambert draws, as an ordered pair."""
    for axis, w in [(0, P), (pi/2, 1-P)]:
        for bit, z, m in arcs(axis, first):
            port = first if bit else first + pi/2
            anchor = atan2(B*sin(port), A*cos(port))
            for other, t, n in arcs(anchor, second):
                yield bit, z, other, t, w * m * n


def orders(x, y):
    ab = list(stretch(x, y))
    ba = [(a, z, b, t, w) for b, t, a, z, w in stretch(y, x)]
    return ab, ba


def record(atoms, instrument):
    return table((event, w * chance)
                 for a, z, _, _, w in atoms
                 for event, chance in instrument(a, z).items())


def joint(flip=0, erase=0):
    """Independent symmetric pulse error and whole-record loss. Keep all trials."""
    def channel(bit, z):
        high = abs(z) < Q
        return {(bit, high): (1-erase)*(1-flip), (bit, not high): (1-erase)*flip,
                None: erase}
    return channel


def separate(bit, z):
    # An independent fair switch. The flag remains part of the record.
    return {("bit", bit): 0.5, ("drive", abs(z) < Q): 0.5}


def gated(bit, z):
    return {bit if abs(z) < Q else None: 1}


def folded(bit, z):
    # A nonmonotone readout tuned to evade the 0 and 45 degree audit only.
    r = abs(z)
    return {(bit, r < C/2 or C < r < (1+C)/2): 1}


def compare(x, y, channel):
    first, second = [record(atoms, channel) for atoms in orders(x, y)]
    return first, second, mixture(first, second)


def test_stretch():
    x = radians(90 + 25.9)
    y0, y1 = radians(90 + 4.2), radians(90 - 25.9)
    left, right = (compare(x, y, joint()) for y in (y0, y1))
    print("Intact stretch, A -25.9°, B -4.2° -> +25.9° from vertical")
    print("order      P(A+ and high) at each B     max local cell change")
    for name, l, r in zip(("A first", "B first", "mixture"), left, right):
        print(f"{name:8} {l[True,True]:.9f}  {r[True,True]:.9f}     {distance(l,r):.9f}")
    for j, target in zip((left[2], right[2]), (0.0871794, 0.1080928)):
        assert abs(j[True, True] - target) < 5e-8
        assert abs(j[True, True] + j[False, True] - Q) < EPS
        assert abs(j[True, True] + j[True, False] - 0.237918) < 5e-7
    leak = distance(left[2], right[2])
    print("channel                                max local cell change")
    for name, channel, factor in [
        ("ideal bit and drive", joint(), 1),
        ("10% pulse flips, 20% erase both", joint(.1, .2), .64),
        ("50% pulse flips", joint(.5), 0),
        ("bit only on high, else missing", gated, 1),
        ("random bit OR drive", separate, 0),
    ]:
        l, r = (compare(x, y, channel)[2] for y in (y0, y1))
        gap = distance(l, r)
        print(f"{name:38} {gap:.9f}")
        assert abs(gap - factor * leak) < EPS

    max_binary = max_separate = max_order = 0
    for i in range(13):
        x = i * pi/13
        control = compare(x, 0, separate)[2]
        for j in range(17):
            y = j * pi/17
            ab, ba = orders(x, y)
            cells = [table(((a, b), w) for a, _, b, _, w in atoms) for atoms in (ab, ba)]
            max_binary = max(max_binary, distance(*cells))
            max_order = max(max_order, distance(record(ab, joint()), record(ba, joint())))
            max_separate = max(max_separate, distance(control, compare(x, y, separate)[2]))
    print("13 x 17 angle grid, max discrepancies")
    print(f"binary pair between orders             {max_binary:.3g}")
    print(f"local bit and drive between orders     {max_order:.9f}")
    print(f"random bit OR drive as B varies        {max_separate:.3g}")
    assert max_binary < EPS and max_order > .01 and max_separate < EPS

    print("A strong axis, max local cell change vs B at 0°")
    for name, channel in [("threshold", joint()), ("folded", folded)]:
        ref = compare(0, 0, channel)[2]
        gaps = [distance(ref, compare(0, y, channel)[2]) for y in (pi/4, pi/8)]
        print(f"{name:10} 45° {gaps[0]:.9f}, 22.5° {gaps[1]:.9f}")
        if channel is folded:
            assert gaps[0] < EPS and gaps[1] > .001
        else:
            assert abs(gaps[0] - Q*(1-P)/2) < EPS


def test_design():
    """Columns j are changes in P(A+, z in bin j). A is fixed on the strong axis."""
    def bins(bit, z):
        return {(bit, bisect_right(CUTS, z)): 1}

    ref = compare(0, 0, bins)[2]
    matrix = []
    for s in CUTS:
        beta = atan2(A * sqrt(1-s), B * sqrt(1+s))
        law = compare(0, beta, bins)[2]
        row = [law[True, j] - ref[True, j] for j in range(len(CUTS)+1)]
        assert abs(sum(row)) < EPS  # constant response in the null space
        matrix.append(row)
    # Eliminate columns in order. A nonzero pivot for every row proves numeric
    # rank m-1 within this tolerance, leaving only the constant vector.
    pivots = []
    for j, row in enumerate(matrix):
        pivots.append(abs(row[j]))
        assert pivots[-1] > EPS
        for other in matrix[j+1:]:
            scale = other[j] / row[j]
            for k, x in enumerate(row):
                other[k] -= scale * x
    print(f"{len(CUTS)+1} bins, {len(matrix)+1} remote angles, rank {len(pivots)}, "
          f"smallest absolute pivot {min(pivots):.6g}")


def game(x, y, first_a, shared):
    """Psi-minus. Sample first bit fairly and transport its opposite port."""
    first, second = (x, y) if first_a else (y, x)
    for bit in (True, False):
        anchor = first + pi/2 if bit else first
        for other, z, weight in arcs(anchor, second):
            h = abs(z) < Q
            bins = [(h, 1)] if shared else [(True, Q), (False, 1-Q)]
            for high, prob in bins:
                a, b = (bit, high), (other, h)
                yield ((a, b) if first_a else (b, a)), weight * prob/2


def test_game():
    print("Psi-minus, all trials       raw win      recoded      high at both")
    for shared in (True, False):
        raw = recoded = both = gap = 0
        local = table(((b, h), w/2) for b in (True, False) for h, w in [(True, Q), (False, 1-Q)])
        for x in (0, pi/4):
            for y in (-pi/8, pi/8):
                same = x == pi/4 and y == -pi/8
                laws = [table(game(x, y, first_a, shared)) for first_a in (True, False)]
                gap = max(gap, distance(*laws))
                binary = [table(((a, b), w) for ((a, _), (b, _)), w in t.items()) for t in laws]
                assert distance(*binary) < EPS
                for law in laws:
                    for i in (0, 1):
                        assert distance(local, table((k[i], w) for k, w in law.items())) < EPS
                for ((a, ha), (b, hb)), w in mixture(*laws).items():
                    raw += w/4 * ((a == b) == same)
                    recoded += w/4 * (((ha and a) == (not hb or b)) == same)
                    both += w/4 * (ha and hb)
        name = "shared offset" if shared else "independent first bin"
        print(f"{name:24} {raw:.8%}  {recoded:.8%}  {both:.8%}")
        print(f"  largest full two-lab cell difference between orders {gap:.8f}")
        assert (gap < EPS if shared else gap > .01)
        assert abs(raw - (1+Q)/2) < EPS
        assert abs(both - (Q if shared else Q**2)) < EPS
        assert abs(recoded - (Q + .75 * (1-Q)**(1 if shared else 2))) < EPS


if __name__ == "__main__":
    test_stretch()
    test_design()
    test_game()
