#!/usr/bin/env python3
"""Two tests of an accessible C4 drive margin. Run with Python 3.9+.

These are predictions for ideal intact pairs, without detector losses or noise.
They use no experimental outcomes. The analog assumption is additional to the
five binary predictions. An inaccessible hidden variable cannot be used here.

Based on physics-evals snapshot 5bb0bc7e, theories/aylott/derivations/
10_c4_margins_signalling.py (one common offset for an ideal Psi-minus pair)
and 07_c4_stretch_nist.py (the C5 principal-axis rule plus port transport).
For a stretched pair we explicitly extend the drive readout to each Lambert
draw. The original analog simulation covers Psi-minus and the GHZ junction.

NIST settings and source coefficients: https://arxiv.org/abs/1511.03189
CHSH bound: https://quantum.cloud.ibm.com/learning/en/courses/basics-of-quantum-information/entanglement-in-action/chsh-game
"""

from math import asin, atan2, cos, isclose, pi, radians, remainder, sin, sqrt

THRESHOLD = 1 / sqrt(2)


def psi_minus(steps=100_000):
    """Integrate in sin(delta), uniform by Lambert's law. Include every pair."""
    # Angles shown to the user are optical. The phase-circle angles are double.
    print("Psi-minus, equal setting probabilities and both orders")
    print("A (deg)  B (deg)  raw win    high share  high losses  recoded win")
    raw_total = recoded_total = 0
    for a in (0, 45):
        for b in (-22.5, 22.5):
            x, y = radians(2 * a), radians(2 * b)
            need_same = (a, b) == (45, -22.5)
            raw = high = high_losses = recoded = 0
            for i in range(steps):
                delta = asin(2 * (i + 0.5) / steps - 1)
                drive = abs(cos(delta))
                for first_a in (True, False):
                    for half in (0, pi):
                        phase = (x if first_a else y) + half + delta
                        phi_a = phase if first_a else phase - pi
                        phi_b = phase + pi if first_a else phase
                        bit_a = cos(phi_a - x) > 0
                        bit_b = cos(phi_b - y) > 0
                        win = (bit_a == bit_b) == need_same
                        raw += win
                        high += drive > THRESHOLD
                        high_losses += (drive > THRESHOLD) and not win
                        # Each lab uses only its own copy of the drive.
                        local_a = bit_a if drive > THRESHOLD else False
                        local_b = bit_b if drive > THRESHOLD else True
                        recoded += (local_a == local_b) == need_same
            n = 4 * steps
            print(f"{a:7}  {b:7}  {raw/n:9.5%}  {high/n:10.5%}  "
                  f"{high_losses:11}  {recoded/n:11.5%}")
            assert high_losses == 0
            raw_total += raw / (4 * n)
            recoded_total += recoded / (4 * n)
    quantum_max = (2 + sqrt(2)) / 4
    q = sin(pi / 4)
    predicted = q + (1 - q) * 3 / 4
    assert abs(raw_total - quantum_max) < 2 / steps
    assert abs(recoded_total - predicted) < 2 / steps
    print(f"Grid average     {raw_total:.6%} raw, {recoded_total:.6%} recoded")
    print(f"Exact prediction {predicted:.6%} recoded, quantum ceiling {quantum_max:.6%}")


def pass_mass(anchor, analyzer, half_width):
    """Lambert mass in the pass port with |delta| below half_width.

    Use symmetry about the anchor. For separation d in [0, pi], the pass
    interval ends at pi/2 - d. Integrate cos(delta)/2 over the intersection.
    Angles here are directors in radians, so their difference is doubled.
    """
    d = abs(remainder(2 * (anchor - analyzer), 2 * pi))
    upper = max(-half_width, min(half_width, pi / 2 - d))
    return (sin(upper) + sin(half_width)) / 2


def local_record(alice, bob):
    """P(A passes), P(A high), P(A passes AND high), P(A high | A passes).

    Both inputs are analyzer directions from horizontal in radians. Average
    the orders equally and sum over all of Bob's results. No coincidence cut.
    """
    a, b = 0.961, 0.276
    p = a**2 / (a**2 + b**2)

    def first_pass(axis, width):
        return (p * pass_mass(0, axis, width)
                + (1 - p) * pass_mass(pi / 2, axis, width))

    def alice_mass(width):
        alice_first = first_pass(alice, width)
        bob_first = 0
        for port in (bob, bob + pi / 2):
            weight = first_pass(port, pi / 2)
            anchor = atan2(b * sin(port), a * cos(port))
            bob_first += weight * pass_mass(anchor, alice, width)
        return (alice_first + bob_first) / 2

    passed = alice_mass(pi / 2)
    high = sin(pi / 4)  # identical at every anchor for either order
    both = alice_mass(pi / 4)
    return passed, high, both, both / passed


def stretched():
    print("\nIdeal stretched pairs with the NIST settings, degrees from vertical")
    print("A (deg)  B (deg)  A pass     A high     A pass & high  A high given pass")
    for x in (4.2, -25.9):
        records = []
        for y in (-4.2, 25.9):
            r = local_record(radians(90 - x), radians(90 - y))
            print(f"{x:7}  {y:7}  {r[0]:9.5%}  {r[1]:9.5%}  "
                  f"{r[2]:13.5%}  {r[3]:17.5%}")
            records.append(r)
        left, right = records
        assert isclose(left[0], right[0]) and isclose(left[1], right[1])
        assert not isclose(left[2], right[2])
    # Simple independent check. A measures H. If B measures diagonally
    # first, both transported directions guarantee H for a high drive.
    p = 0.961**2 / (0.961**2 + 0.276**2)
    for bob, expected in [(0, p), (pi / 4, (p + 1) / 2)]:
        passed, high, both, _ = local_record(0, bob)
        assert isclose(passed, p) and isclose(both / high, expected)
    print("The two marginals stay fixed. Their joint law changes.")


if __name__ == "__main__":
    psi_minus()
    stretched()
