#!/usr/bin/env python3
"""Independent checks of a continuum model report. Python 3.9+, no dependencies.

    python3 continuum_checks.py
    python3 continuum_checks.py /path/to/physics-evals

This is a retrospective analysis, separate from the contestant and its scoreboard.
The optional repository path verifies every embedded Innsbruck count against
data/weihs-1998/scanblue1_R.dat from subtleGradient/physics-evals revision
34d7ddf3c9026e29b981937a7b68c5b9df61a592, derived from Zenodo 7185335.
The shot errors match evals/quantum/_shared.py. The strict chi-square per
point treats fitted predictions as fixed. A second, exploratory statistic
propagates the calibration covariance to the withheld points to first order.
Four folds share calibration data. They are not independent replications.
"""
import cmath
import itertools
import math
from pathlib import Path
import sys

# Measured quantities only. Columns are voltage, then (equal, unequal) counts
# for setting pairs 00, 01, 10, 11 in that order. Retain repeated voltages.
COUNTS = [
    (-100, 1667, 34, 723, 888, 892, 760, 1401, 76),
    (-95, 1623, 56, 601, 1049, 1049, 586, 1379, 97),
    (-90, 1630, 83, 462, 1016, 1191, 524, 1373, 176),
    (-85, 1497, 138, 384, 1211, 1255, 375, 1318, 212),
    (-80, 1413, 218, 270, 1320, 1355, 288, 1223, 317),
    (-75, 1310, 334, 212, 1355, 1491, 209, 1090, 412),
    (-70, 1229, 433, 150, 1419, 1508, 138, 997, 438),
    (-65, 1140, 572, 109, 1443, 1550, 72, 896, 590),
    (-60, 991, 673, 74, 1450, 1646, 41, 860, 674),
    (-55, 887, 802, 60, 1479, 1583, 28, 786, 828),
    (-50, 720, 916, 59, 1473, 1646, 49, 579, 890),
    (-45, 637, 1087, 79, 1464, 1597, 81, 519, 1001),
    (-40, 478, 1196, 151, 1411, 1538, 114, 389, 1100),
    (-35, 366, 1328, 193, 1364, 1574, 182, 345, 1267),
    (-30, 290, 1446, 260, 1252, 1465, 279, 236, 1383),
    (-25, 184, 1511, 341, 1200, 1262, 361, 176, 1380),
    (-20, 130, 1518, 463, 1068, 1192, 431, 137, 1442),
    (-15, 87, 1569, 505, 1023, 1083, 623, 84, 1479),
    (-10, 40, 1607, 649, 881, 888, 674, 63, 1491),
    (-5, 32, 1698, 798, 745, 868, 858, 58, 1505),
    (0, 38, 1592, 906, 641, 709, 1041, 97, 1552),
    (5, 70, 1727, 1057, 538, 608, 1142, 135, 1440),
    (10, 118, 1562, 1098, 480, 436, 1254, 154, 1413),
    (15, 208, 1564, 1249, 351, 330, 1253, 220, 1302),
    (20, 300, 1449, 1349, 237, 283, 1406, 315, 1368),
    (25, 365, 1390, 1446, 190, 172, 1498, 404, 1184),
    (30, 506, 1239, 1482, 156, 109, 1575, 535, 1090),
    (35, 625, 1173, 1428, 103, 64, 1707, 683, 950),
    (35, 625, 1173, 1428, 103, 64, 1707, 683, 950),
    (35, 607, 1209, 1472, 111, 72, 1648, 566, 932),
    (40, 658, 1070, 1520, 78, 37, 1644, 680, 889),
    (45, 875, 929, 1473, 72, 28, 1620, 854, 734),
    (50, 994, 781, 1478, 82, 55, 1597, 946, 619),
    (55, 1109, 645, 1482, 132, 67, 1600, 1004, 542),
    (60, 1247, 470, 1481, 171, 141, 1572, 1157, 396),
    (65, 1355, 380, 1299, 239, 202, 1470, 1251, 329),
    (70, 1401, 283, 1261, 313, 272, 1396, 1298, 245),
    (75, 1496, 179, 1188, 411, 408, 1295, 1382, 173),
    (80, 1541, 110, 1120, 479, 502, 1153, 1368, 121),
    (85, 1626, 59, 1016, 596, 654, 1050, 1402, 89),
    (90, 1647, 41, 832, 711, 724, 874, 1409, 71),
    (95, 1613, 33, 723, 822, 923, 764, 1402, 75),
]


def check_source(root):
    path = Path(root) / 'data/weihs-1998/scanblue1_R.dat'
    rows = []
    for line in path.read_text(encoding='latin1').splitlines()[4:]:
        if len(line.split()) < 39:
            continue
        z = list(map(float, line.split()))
        row = [z[0]]
        for h in range(4):
            k = 12 + h//2 + 4*(h % 2)
            same, diff = z[k]+z[k+10], z[k+2]+z[k+8]
            assert abs((same-diff)/(same+diff) - z[29+2*h]) < 0.0011
            row.extend([same, diff])
        assert sum(row[1:]) == z[28]
        rows.append(tuple(row))
    assert rows == COUNTS
    print('All Innsbruck count pairs verified against', path)


def observations(parity, channels):
    samples = []
    for row in COUNTS[parity::2]:
        for h in channels:
            same, diff = row[1+2*h:3+2*h]
            n = same + diff
            y = (same-diff)/n
            sigma = math.sqrt(max(1-y*y, 1/n)/n)
            samples.append((row[0]/100, h, y, sigma))
    return samples


def solve(M, r):
    """Small dense system with partial pivoting."""
    a = [row+[b] for row, b in zip(M, r)]
    for k in range(len(a)):
        i = max(range(k, len(a)), key=lambda i: abs(a[i][k]))
        a[i], a[k] = a[k], a[i]
        assert abs(a[k][k]) > 1e-12
        a[k] = [y/a[k][k] for y in a[k]]
        for i in range(len(a)):
            if i != k:
                a[i] = [y-a[i][k]*z for y, z in zip(a[i], a[k])]
    return [row[-1] for row in a]


def contrasts(p):
    if len(p) == 5:
        return [p[4]]*4
    if len(p) == 7:
        return [*p[4:], p[5]*p[6]/p[4]]
    return p[4:]


def phasors(p):
    # One complex number encodes both the amplitude and phase of a curve.
    return [-v*cmath.exp(1j*(p[1+h//2]-(h%2)*p[3]))
            for h, v in enumerate(contrasts(p))]


def residuals(p, samples):
    c = phasors(p)
    return [((c[h]*cmath.exp(1j*p[0]*x)).real - y)/sigma
            for x, h, y, sigma in samples]


def squared(r):
    return sum(x*x for x in r)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def jacobian_columns(p, samples):
    columns = []
    step = 1e-6
    for j in range(len(p)):
        a, b = p.copy(), p.copy()
        a[j] += step
        b[j] -= step
        columns.append([(x-y)/(2*step) for x, y in zip(
            residuals(a, samples), residuals(b, samples))])
    return columns


def gram(columns):
    return [[dot(x,y) for y in columns] for x in columns]


def with_calibration_error(p, train, test):
    """Use r' (I + J_test cov(p) J_test')^-1 r via the Woodbury identity.
    The Jacobians include shot-error scaling. Local linearity and independent
    count errors are approximations. No corrections for model selection.
    """
    a = jacobian_columns(p, train)
    b = jacobian_columns(p, test)
    r = residuals(p, test)
    q = [dot(x, r) for x in b]
    m = gram([x+y for x, y in zip(a, b)])
    return squared(r)-dot(q, solve(m, q))


def fit(samples, size):
    """Weighted least squares. Grid initialization uses only supplied samples.
    Parameters are phase per 100 V, three phases, and 1, 3, or 4 contrasts.
    The grid follows the orientation and frequency ranges of quantum_foundations.py.
    """
    span = max(z[0] for z in samples) - min(z[0] for z in samples)
    P = math.pi
    starts = ([t*P/(2*span), u*P/4, u*P/4+du, w]+[0.9]*(size-4)
              for t, u, du, w in itertools.product(
                  range(1, 13), range(8), (-P/2, P/2), (-P/2, P/2)))
    p = min(starts, key=lambda a: squared(residuals(a, samples)))
    for _ in range(60):
        r = residuals(p, samples)
        columns = jacobian_columns(p, samples)
        dp = solve(gram(columns), [-dot(x,r) for x in columns])
        for i in range(35):
            q = [x+v*2**(-i) for x,v in zip(p, dp)]
            if min(q[4:]) <= 0 or max(contrasts(q)) > 1:
                continue
            if squared(residuals(q, samples)) <= squared(r):
                break
        else:
            return p
        if max(abs(x-y) for x,y in zip(p,q)) < 1e-10:
            return q
        p = q
    raise ArithmeticError('fit did not converge')


def innsbruck():
    all_pairs = range(4)
    train = observations(0, all_pairs)
    test = observations(1, all_pairs)
    assert len(train) == len(test) == 84
    print('Innsbruck, fit 21 calibration rows, score 21 different rows')
    solutions = {}
    for size in (5, 7, 8):
        p = solutions[size] = fit(train, size)
        print(f'  {size} numbers, chi^2/84 = {squared(residuals(p,test))/len(test):.6f}')
    a, b = (residuals(solutions[i], test) for i in (7,8))
    print(f'  largest shift, 7 vs 8 = {max(abs(x-y) for x,y in zip(a,b)):.5f} sigma')
    print('Delete one setting pair from calibration. Test that pair only.')
    print('pair   predicted V   full 8-fit V   chi^2/21   max |z|   chi^2/21 incl. cal.')
    for h in all_pairs:
        kept = observations(0, [j for j in all_pairs if j != h])
        p = fit(kept, 7)
        values = phasors(p)
        # Directly recover the withheld curve from the other three.
        recovered = values[h^1]*values[h^2]/values[h^3]
        assert abs(recovered-values[h]) < 1e-10
        check = observations(1, [h])
        r = [((recovered*cmath.exp(1j*p[0]*x)).real-y)/sigma
             for x, _, y, sigma in check]
        print(f'{h:02b}     {abs(recovered):.6f}      {contrasts(solutions[8])[h]:.6f}'
              f'       {squared(r)/len(r):.4f}     {max(map(abs,r)):.2f}'
              f'        {with_calibration_error(p, kept, check)/len(r):.4f}')


def analog():
    """A fixed at optical 0 degrees. Direct quadrature of the symmetric phase law.
    Assumes local access to the magnitude of projection on each intact trial.
    This is an internal model test, not an observed signal in the laboratory.
    """
    print('Analog extension, intact pairs, A=0 degrees')
    print('B        P(A+)     P(magnitude >= 1/sqrt(2))    E[magnitude^2]')
    n = 1 << 16
    for degrees in (0, 22.5, 45, 67.5):
        d = math.radians(2*degrees)
        norm = high = plus = moment = 0.0
        for k in range(n):
            t = math.tau*(k+0.5)/n
            u = math.cos(t)
            weight = (abs(u)+abs(math.cos(t-d)))/8 * math.tau/n
            norm += weight
            high += weight*(u*u >= 0.5)
            plus += weight*(u > 0)
            moment += weight*u*u
        assert abs(norm-1) < 1e-8 and abs(plus-0.5) < 1e-8
        assert abs(moment-(7+math.cos(2*d))/12) < 1e-8
        print(f'{degrees:4.1f}     {plus:.4f}           {high:.6f}                  {moment:.6f}')


def pair_mass(delta):
    """Probabilities for two signs of cos(x), cos(delta-x).
    Integrate the original displacement law exactly across sign intervals.
    The sign convention is chosen for a +cos(delta) correlation. Adding pi
    to delta recovers the anticorrelated convention.
    """
    c = math.pi/2
    cuts = sorted({0.0, math.tau, c, 3*c, (delta-c)%math.tau, (delta+c)%math.tau})
    out = dict.fromkeys(itertools.product((-1,1),repeat=2), 0.0)
    for lo, hi in zip(cuts,cuts[1:]):
        mid = (lo+hi)/2
        s = tuple(1 if math.cos(x)>0 else -1 for x in (mid,delta-mid))
        out[s] += sum(abs(math.sin(hi-u)-math.sin(lo-u)) for u in (0,delta))/8
    return out


def phase_probability(angles, signs):
    """An alternative statistical model for equatorial GHZ measurements.
    Clamp n-2 relative phases at 0 or pi with independent fair signs.
    Give the remaining pair the residual total phase and displacement law.
    The signed setting angles encode the prepared pattern. The law depends
    on settings. This is a new postulate, not a derivation of elasticity.
    One query uses O(n) arithmetic and no exponential table.
    """
    delta = -sum(angles) - math.pi*signs[:-2].count(-1)
    return pair_mass(delta)[signs[-2:]] / 2**(len(angles)-2)


def ghz():
    # Zhao et al., arXiv:quant-ph/0302137, Fig. 3. Polarization pattern HVVH.
    # Enumeration is a check only. Compare each output to the two-term formula.
    print('Equatorial GHZ, two clamped phases and two free phases')
    def check(angles):
        total = product = error = 0.0
        for s in itertools.product((-1,1),repeat=len(angles)):
            p = phase_probability(angles,s)
            expected = abs(1+math.prod(s)*cmath.exp(1j*sum(angles)))**2 / 2**(len(s)+1)
            error = max(error,abs(p-expected))
            total += p
            product += math.prod(s)*p
        assert abs(total-1) < 1e-10 and error < 1e-10
        return product, error
    correlations = []
    for axes in ('xxxx','xyxy','xxyy','xyyx'):
        angles = [s*math.pi/2*(x=='y') for s,x in zip([1,-1,-1,1],axes)]
        correlations.append(check(angles)[0])
        print(f'  {axes} {correlations[-1]:+.3f} ideal')
    v = [0.820,0.807,0.781]
    w = [1/e**2 for e in (0.011,0.011,0.012)]
    visibility = sum(a*b/c for a,b,c in zip(v,w,correlations))/sum(w)
    pred = visibility*correlations[-1]
    print(f'  fourth with fitted visibility {pred:.6f}, observed -0.789 +/- 0.012')
    # Arbitrary extra angles test the mathematical equivalence, not new data.
    err = max(check([math.sin(i+0.17*j)*math.pi for i in range(n)])[1]
              for n in range(2,9) for j in range(15))
    print(f'  max probability difference vs two-term formula, n=2..8: {err:.2g}')


if __name__ == '__main__':
    if len(sys.argv)>1:
        check_source(sys.argv[1])
    innsbruck()
    analog()
    ghz()
