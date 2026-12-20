"""02. Where the single shared phase stops working: junctions of more than two legs, and stretched strings.

Part A, junctions.  The natural extension of the challenge's picture to n systems is one junction whose legs
turn together: phases phi_1..phi_n with sum(phi_i) = c (angular momentum conserved at the junction; for n = 2
this is the mirrored string of Psi+), each end reading sgn cos(phi_i - a_i).
  * Symmetry: every measure built from |cos(phi_i - a_i)| is unchanged by phi_i -> phi_i + t_i, a_i -> a_i + t_i
    with sum t_i = 0, so <product> depends on sum(a_i) - c only; and a_i -> a_i + pi flips one result.  Hence
    f(theta + pi) = -f(theta): the GHZ sign (xyyx = -xxxx) comes for free.  Only the CONTRAST is at stake.
  * Contrast at theta = 0 for three measures, n = 2..5 (Monte Carlo, 4e6 points):
      uniform phases (no weighting: a local model with free settings): 1/2, 1/3, ... (n-fold square-wave convolution)
      the challenge's sum, sum_i |cos(phi_i - a_i)|: (2/pi)^(n-2)  (proof: the anchored leg's |cos| sgn cos is
          cos, which keeps only the first harmonic of the other legs' convolved square waves, each 8/pi^2 ...)
      the product, prod_i |cos(phi_i - a_i)| (each detector passes with probability |cos|: selection at the
          detectors, a LOCAL model that uses the detection loophole)
  * Against Zhao et al. 2003 (eval ghz-four-photons-2003): the three given products average +0.803; the asked
    one is -0.789 +- 0.012.  A measure whose contrast is kappa can at best answer -kappa (intact fraction <= 1).
Part B, a stretched string (NIST's a|HH> + b|VV>, a != b).  With one shared phase and the far end's phase a
fixed map of the near end's (the stretch tan(theta') = (b/a) tan(theta) of the director), the challenge's sum
measure (with the far piston's displacement |cos(psi - beta)| dpsi/dphi) gives singles at A that depend on B's
setting: it would signal.  They also miss the source's own singles (a^2 cos^2(alpha/2) + b^2 sin^2(alpha/2)).
So one shared phase cannot make a stretched string; C3 with each end's own displacement (modules/bell.py) is
needed, and its realization by hidden phases needs one phase per end (README, "Realization").
Run: python3 derivations/02_junctions_and_stretches.py
"""
import math

import numpy as np

GIVEN = np.array([0.820, 0.807, 0.781])
GIVEN_ERR = np.array([0.011, 0.011, 0.012])
ASKED, ASKED_ERR = -0.789, 0.012


def contrast(n, weight, m=4_000_000, seed=3):
    rng = np.random.default_rng(seed + n)
    f = rng.uniform(0.0, 2.0 * math.pi, (m, n - 1))
    f = np.hstack([f, -f.sum(axis=1)[:, None]])          # c = 0 and all a_i = 0: theta = 0
    cs = np.cos(f)
    s = np.sign(cs).prod(axis=1)
    if weight == "uniform":
        w = np.ones(m)
    elif weight == "sum":
        w = np.abs(cs).sum(axis=1)
    else:
        w = np.abs(cs).prod(axis=1) ** weight
    return float(np.sum(w * s) / np.sum(w))


def part_a():
    print("A. contrast kappa of an n-leg junction at theta = 0")
    print("   n   uniform   sum     (2/pi)^(n-2)   product")
    for n in (2, 3, 4, 5):
        print(f"   {n}   {contrast(n, 'uniform'):.4f}   {contrast(n, 'sum'):.4f}   "
              f"{(2 / math.pi) ** (n - 2):.4f}        {contrast(n, 1):.4f}")
    w = 1 / GIVEN_ERR ** 2
    mean = float(np.sum(w * GIVEN) / np.sum(w))
    print(f"   Zhao 2003: given mean {mean:+.3f}; asked {ASKED:+.3f} +- {ASKED_ERR}")
    for name, kappa in (("uniform (local)", contrast(4, "uniform")), ("sum (the challenge's measure)", contrast(4, "sum")),
                        ("product (detection selection, p = 1)", contrast(4, 1))):
        print(f"   best answer of {name:40s} {-kappa:+.3f}: {abs(-kappa - ASKED) / ASKED_ERR:5.1f} sigma from the asked value;"
              f" given products would be {kappa:+.3f}, {abs(kappa - mean) / 0.0066:5.1f} sigma below their mean")
    print("   (quantum theory and C3 with a quartic junction: kappa = 1, answer -0.803: 1.2 sigma)")


def part_b():
    print("B. a stretched string with one shared phase: P(A = +1) under the challenge's measure, vs the source")
    a_amp, b_amp = math.cos(0.3), math.sin(0.3)
    k = b_amp / a_amp
    N = 400_000
    phi = np.linspace(0.0, 2.0 * math.pi, N, endpoint=False)
    d = 2.0 * math.pi / N
    psi = 2.0 * np.arctan2(k * np.sin(phi / 2.0), np.cos(phi / 2.0))     # far phase (spin-space angle)
    dpsi = np.gradient(np.unwrap(psi), d)
    for alpha, beta in ((0.4, 1.1), (0.4, -0.7), (0.4, 2.5), (2.0, -0.7), (1.0, 1.0)):
        rho = (np.abs(np.cos(phi - alpha)) + np.abs(np.cos(psi - beta)) * dpsi) / 8.0
        pa = float(np.sum(rho[np.cos(phi - alpha) > 0]) * d)
        source = a_amp ** 2 * math.cos(alpha / 2) ** 2 + b_amp ** 2 * math.sin(alpha / 2) ** 2
        print(f"   alpha={alpha:4.1f} beta={beta:4.1f}: measure {pa:.4f}   source's singles {source:.4f}   norm {np.sum(rho) * d:.4f}")


if __name__ == "__main__":
    part_a()
    part_b()
