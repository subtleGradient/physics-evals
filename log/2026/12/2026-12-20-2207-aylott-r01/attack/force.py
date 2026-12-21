"""All-trial sign tables by integrating phase arcs. Python 3.10+, no data or fits."""
from math import acos, atan2, cos, degrees, exp, pi, remainder, sin, sqrt

A, B = cos(pi / 8), sin(pi / 8)
R = A*A - B*B
W = (1 + 1/sqrt(3)) / 2
Y = acos((2*W - 1) / R) / 2
X = atan2(B*sin(Y), A*cos(Y)) + pi/9
EPS = .01
TOL = 2e-14


def gate(w, width):
    """Signed amplitude. None = Lambert, -1 = fixed rival, 0 = point resonance."""
    if width is None:
        return 0
    if width == -1:
        return EPS

    def bump(d):
        if width == 0:  # Group roundoff-equivalent realizations of the exact force.
            return float(abs(d) < 2e-15)
        if abs(d) >= width:
            return 0
        return exp(1 - 1/(1 - (d/width)**2))

    return EPS*(1-w)*(bump(w-W) - bump(w-(1-W)))


def pass_arc(angle, c):
    """angle in director radians. Primitive of the driven density in doubled phase."""
    def F(d):
        return (sin(d) - c*(sin(3*d) + sin(9*d))) / 2

    phase = remainder(2*angle, 2*pi)
    return F(min(pi/2, phase+pi/2)) - F(max(-pi/2, phase-pi/2))


def order(x, y, width, balanced):
    """First x, then y. Along and across are integrated separately."""
    a, b = (sqrt(.5), sqrt(.5)) if balanced else (A, B)
    table = []
    for z in (x, x+pi/2):
        u, v = a*cos(z), b*sin(z)
        w = (u*u + v*v) / (a*a + b*b)
        p = atan2(v, u)
        table.extend(w * pass_arc(t-p, gate(w, width)) for t in (y, y+pi/2))
    assert min(table) >= -TOL and abs(sum(table)-1) < TOL
    return table


def trial(x, y, width, balanced=False):
    ab = order(x, y, width, balanced)
    pp, mp, pm, mm = order(y, x, width, balanced)
    ba = [pp, pm, mp, mm]
    gap = max(abs(i-j) for i, j in zip(ab, ba))
    mixed = [(i+j)/2 for i, j in zip(ab, ba)]
    return gap, mixed[0], mixed[0]+mixed[1], mixed[0]+mixed[2]


def survey(width, balanced=False):
    angles = [i*pi/32 for i in range(32)] + [X, Y, -Y, Y+pi/2, pi/2-Y]
    if width and width > 0:
        # Deliberately probe inside the narrow bump. A fixed grid would miss it.
        for k in range(1, 5):
            y = acos((2*(W+k*width/5)-1)/R)/2
            angles.extend([y, -y, pi/2+y, pi/2-y])
    worst = drift_a = drift_b = 0
    refs = {x: trial(x, 0, width, balanced)[2] for x in angles}
    for x in angles:
        for y in angles:
            gap, _, p, q = trial(x, y, width, balanced)
            worst = max(worst, gap)
            drift_a = max(drift_a, abs(p-refs[x]))
            drift_b = max(drift_b, abs(q-refs[y]))  # exchange identical labs
    witness_gap, cell, _, _ = trial(X, Y, width, balanced)
    _, base, _, _ = trial(X, Y, None, balanced)
    print(f"{len(angles)**2:5d}  {str(width):>6}  {str(balanced):>5}"
          f"  {worst:11.4g}  {drift_a:11.4g}  {drift_b:11.4g}  {cell-base:+.8f}")
    if width is None or balanced:
        assert max(worst, drift_a, drift_b) < TOL
    elif width == -1:
        assert min(worst, drift_a, drift_b) > 1e-4
    else:
        assert abs(witness_gap - 1/800) < TOL
        assert abs(cell - base + 1/1600) < TOL
        if width == 0:
            assert max(drift_a, drift_b) < TOL
        else:
            assert TOL < min(drift_a, drift_b) <= max(drift_a, drift_b) < .06*width


if __name__ == "__main__":
    print(f"Witness x={degrees(X):.9f}, y={degrees(Y):.9f} degrees")
    print("Widths: None = Lambert, -1 = fixed perturbation, 0 = resonant forces only.")
    print("pairs   width   equal   order gap      A vs B0      B vs A0  witness ++ shift")
    for mode in (None, -1, 0, .01, .001, .0001, .00001):
        survey(mode)
    survey(-1, balanced=True)
