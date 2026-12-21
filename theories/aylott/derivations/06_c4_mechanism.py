"""06. C4 as the operative mechanism: the challenge's measure, the clamp-and-transport chain, exact arcs, F32.

(a) For a two-end string the challenge's measure, integrated exactly by arcs (c4_core.arc_integral), and the
    clamp-and-transport chain averaged over the two clamping orders (c4_core.chain_joint) give the same four
    joint probabilities, for Psi- (quarter turn) and Psi+ (mirror), at random settings.  (v0.1's C3 gives them
    too; it is printed only as the reference that the new mechanism must reproduce.)
(b) The measure IS the chain: rho = 1/2 [Lambert about A's port] + 1/2 [Lambert about B's port], and each order
    alone already gives the joint law (spread between orders = 0).  The symmetric sum is the average over
    which end is clamped first.
(c) Psi+ from the same medium: the transport of a clamp through a mirror string is mu_B = pi - mu_A on the
    phase circle (through a quarter turn: mu_B = mu_A + pi).  Checked against the phasor transport dU/du_B.
(d) The derivative rule used by the fits: d P / d(angle) = (Lambert density at the breakpoint that moves) x
    (its velocity).  Checked against central differences.
(e) Float32: the arc scheme (sums of sines at breakpoints) against float64 and against brute quadrature
    (midpoint rule on N points, float32), for the correlation at Munich's settings.
(f) No signalling: under the chain each order gives one end its end-alone odds (C5), whatever the other
    settings, and all orders give one joint law; so every end's singles are blind to the other settings.
    Checked for Psi-, Psi+, the NIST stretch and the four-leg junction.
Run: python3 derivations/06_c4_mechanism.py
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "modules"))
sys.path.insert(0, str(HERE.parents[2] / "sdk" / "python"))
from c4_core import (GHZ_HVVH, PI, PSI_MINUS, PSI_PLUS, chain, chain_joint, lambert_mass, lambert_mass_dport,  # noqa: E402
                     measure_joint, ports_of, stretched, wrap, bloch, director)

rng = np.random.default_rng(6)


def part_a_b():
    from junction import STRINGS, ports, share
    print("(a,b) two-end strings: challenge's measure (arcs) vs chain (two orders) vs v0.1 C3, 200 random settings")
    for name, pats, mirror in (("psi_minus", PSI_MINUS, False), ("psi_plus", PSI_PLUS, True)):
        dev_m, dev_c3, spread = 0.0, 0.0, 0.0
        for _ in range(200):
            a, b = rng.uniform(-PI, PI, 2)                     # director angles
            joint, sp = chain_joint(pats, [ports_of(a), ports_of(b)])
            meas, norm = measure_joint(2 * a, 2 * b, mirror)
            c3 = {(s, t): share(STRINGS[name], [ports(a)[s], ports(b)[t]]) for s in (1, -1) for t in (1, -1)}
            dev_m = max(dev_m, max(abs(joint[k] - meas[k]) for k in joint), abs(norm - 8.0))
            dev_c3 = max(dev_c3, max(abs(joint[k] - c3[k]) for k in joint))
            spread = max(spread, sp)
        print(f"   {name}: |chain - measure| <= {dev_m:.1e}   |chain - C3| <= {dev_c3:.1e}   spread between orders {spread:.1e}")
    a, b = 0.35, -0.6
    one = chain(PSI_MINUS, [ports_of(a), ports_of(b)], (0, 1))
    two = chain(PSI_MINUS, [ports_of(a), ports_of(b)], (1, 0))
    print("   one order (A clamped first):", {k: round(float(v), 5) for k, v in sorted(one.items(), reverse=True)})
    print("   the other (B first):        ", {k: round(float(v), 5) for k, v in sorted(two.items(), reverse=True)})


def part_c():
    print("(c) transport of a clamp on the phase circle, from the phasor force dU/du_B = sum_r w_r <e|x_r1> x_r2")
    for name, pats, rule in (("psi_minus", PSI_MINUS, lambda m: m + PI), ("psi_plus", PSI_PLUS, lambda m: PI - m)):
        worst = 0.0
        for _ in range(100):
            th = rng.uniform(-PI, PI)
            e = director(th)
            force = sum(w * np.vdot(e, xs[0]) * xs[1] for w, xs in pats)
            bb = bloch(force)
            mu_b = math.atan2(bb[0], bb[2])                    # angle on the x-z (meridian) circle
            worst = max(worst, abs(wrap(mu_b - rule(2 * th))))
        print(f"   {name}: phase-circle anchor of B = {'mu_A + pi' if name == 'psi_minus' else 'pi - mu_A'}  (max error {worst:.1e})")


def chain_circle(psi_a, psi_b, T, Tinv, dTinv, dT=None):
    """The chain for a maximally coupled string on one circle, with derivatives in psi_a and psi_b.
    T maps a clamp's point from A's circle to B's, Tinv back; dT, dTinv their slopes (an isometry: +-1)."""
    dT = dTinv if dT is None else dT
    E = dEa = dEb = 0.0
    for s in (1, -1):
        for t in (1, -1):
            mu_a = psi_a + (0.0 if s > 0 else PI)
            mu_b = psi_b + (0.0 if t > 0 else PI)
            # A first: A's end alone (even odds), then B driven about T(mu_A)
            pa = 0.5 * (lambert_mass(0.0, psi_a, s) + lambert_mass(PI, psi_a, s))
            pb = 0.5 * (lambert_mass(0.0, psi_b, t) + lambert_mass(PI, psi_b, t))
            p1 = pa * lambert_mass(T(mu_a), psi_b, t)
            p2 = pb * lambert_mass(Tinv(mu_b), psi_a, s)
            E += 0.5 * s * t * (p1 + p2)
            # derivatives: the even odds do not move; the moving breakpoints are the ports and the anchors
            d1a = -pa * lambert_mass_dport(T(mu_a), psi_b, t) * dT
            d1b = pa * lambert_mass_dport(T(mu_a), psi_b, t)
            d2a = pb * lambert_mass_dport(Tinv(mu_b), psi_a, s)
            d2b = -pb * lambert_mass_dport(Tinv(mu_b), psi_a, s) * dTinv
            dEa += 0.5 * s * t * (d1a + d2a)
            dEb += 0.5 * s * t * (d1b + d2b)
    return E, dEa, dEb


def part_d():
    print("(d) derivative rule (density at the moving breakpoint x its velocity) vs central differences")
    for name, T, Ti, dTi in (("psi_minus", lambda m: m + PI, lambda m: m - PI, 1.0),
                             ("psi_plus", lambda m: PI - m, lambda m: PI - m, -1.0)):
        worst = 0.0
        for _ in range(200):
            a, b = rng.uniform(-PI, PI, 2)
            E, da, db = chain_circle(a, b, T, Ti, dTi)
            h = 1e-6
            fa = (chain_circle(a + h, b, T, Ti, dTi)[0] - chain_circle(a - h, b, T, Ti, dTi)[0]) / (2 * h)
            fb = (chain_circle(a, b + h, T, Ti, dTi)[0] - chain_circle(a, b - h, T, Ti, dTi)[0]) / (2 * h)
            worst = max(worst, abs(da - fa), abs(db - fb))
        print(f"   {name}: max |analytic - numeric| = {worst:.1e}")


def lm32(anchor, port, sign):
    """lambert_mass in float32 throughout."""
    f = np.float32
    pi = f(math.pi)
    d = f(port) - f(anchor) + (f(0) if sign > 0 else pi)
    d = f(np.mod(d + pi, f(2) * pi) - pi)
    lo, hi = max(-pi / f(2), d - pi / f(2)), min(pi / f(2), d + pi / f(2))
    return f(0.5) * (np.sin(hi) - np.sin(lo)) if hi > lo else f(0)


def E32(psi_a, psi_b):
    f = np.float32
    E = f(0)
    for s in (1, -1):
        for t in (1, -1):
            mu_a = f(psi_a) + (f(0) if s > 0 else f(math.pi))
            E += f(s * t) * f(0.5) * lm32(mu_a + f(math.pi), psi_b, t)
    return E


def brute32(psi_a, psi_b, n):
    phi = ((np.arange(n, dtype=np.float32) + np.float32(0.5)) * np.float32(2 * math.pi / n)).astype(np.float32)
    ca, cb = np.cos(phi - np.float32(psi_a)), np.cos(phi - np.float32(psi_b))
    rho = (np.abs(ca) + np.abs(cb)) / np.float32(8)
    return float(np.sum(rho * np.sign(ca) * -np.sign(cb), dtype=np.float32) * np.float32(2 * math.pi / n))


def part_e():
    print("(e) float32: E(alpha, beta) for Psi- at Munich's settings (spin space; phase circle angle = alpha)")
    print("    setting      float64 arcs     float32 arcs  (err)     brute f32 N=1e3 (err)   N=1e5 (err)")
    for al, be in ((0, -45), (0, 45), (90, -45), (90, 45), (0, -139.68), (12.3, 77.7)):
        a, b = math.radians(al), math.radians(be)
        e64, _, _ = chain_circle(a, b, lambda m: m + PI, lambda m: m - PI, 1.0)
        e32 = float(E32(a, b))
        q3, q5 = brute32(a, b, 1000), brute32(a, b, 100000)
        print(f"   ({al:5.1f},{be:7.2f})  {e64:+.10f}  {e32:+.8f} ({abs(e32 - e64):.0e})  {q3:+.6f} ({abs(q3 - e64):.0e})"
              f"   {q5:+.6f} ({abs(q5 - e64):.0e})")


def part_f():
    print("(f) no signalling: P(end 1 = +1) as the other ends' settings change (and the spread between orders)")
    a = 0.4
    for name, pats in (("psi_minus", PSI_MINUS), ("psi_plus", PSI_PLUS), ("NIST stretch", stretched(0.961, 0.276))):
        vals, spread = [], 0.0
        for b in (0.0, 0.3, 0.8, 1.2, 2.9):
            j, sp = chain_joint(pats, [ports_of(a), ports_of(b)])
            vals.append(j[1, 1] + j[1, -1])
            spread = max(spread, sp)
        print(f"   {name:13s} singles {[round(float(v), 12) for v in vals]}  order spread {spread:.0e}")
    vals = []
    for t in (0.0, 0.7, 1.9, -2.2):
        ports = [{+1: np.array([1, np.exp(1j * x)]) / math.sqrt(2), -1: np.array([1, -np.exp(1j * x)]) / math.sqrt(2)}
                 for x in (0.4, t, -t / 2, 1.1 * t)]
        j, _ = chain_joint(GHZ_HVVH, ports)
        vals.append(sum(p for k, p in j.items() if k[0] == 1))
    print(f"   GHZ junction  singles {[round(float(v), 12) for v in vals]}")
    print("   Why, for every order: the end clamped first reads its end-alone odds (C5), which use only its own port;")
    print("   the chain gives the same joint law in every order (06b, 07c, 08b), so that end's singles are the same")
    print("   whichever order is realised.  For a string also from the half-turn symmetry of rho (derivation 01f).")


if __name__ == "__main__":
    part_a_b()
    part_c()
    part_d()
    part_e()
    part_f()
