"""K-alpha X-ray lines of a heavy atom: Dirac orbitals in a Thomas-Fermi potential (evals/atomic/xray-k-lines).

What the consensus computes for these lines is a relativistic self-consistent field (Dirac-Fock) with the
Breit interaction, QED and nuclear-size corrections.  That is not done here.  This module is its oldest
ancestor, with the same two ingredients and no fitted number:

S   Screening by the statistical model of the atom (Thomas 1927, Fermi 1928).  The Z electrons are a degenerate
    gas in their own field; the potential energy of an electron at distance r from the nucleus is
        V(r) = -(e^2 / 4 pi epsilon_0 r) [1 + (Z - 1) chi(r / b)],     b = (1/2)(3 pi / 4)^(2/3) a_0 / Z^(1/3),
    where chi solves  chi'' = chi^(3/2) / sqrt(x),  chi(0) = 1,  chi(infinity) = 0  (solved below, once), and
    the factor (Z - 1)/Z on the cloud removes the electron's action on itself (Fermi and Amaldi 1934).
D   The Dirac equation of one electron in V(r), solved numerically for the 1s1/2, 2p1/2 and 2p3/2 orbitals.

    K-alpha-1  =  e(2p3/2) - e(1s1/2),        splitting  =  e(2p3/2) - e(2p1/2)

taking the energy of a vacancy to be minus the orbital energy (the other orbitals are not allowed to relax).

Left out, and large compared with the measurements: exchange and correlation, the shell structure of the
density, relaxation around the vacancy, the Breit interaction, radiative corrections, the size of the nucleus.
The stated uncertainty is the change of the answer when the self-interaction factor (Z - 1)/Z is dropped: the
one ambiguity of the statistical model that can be computed inside it.  It is not an estimate of the rest.
"""
import math

from pe_theory import Abstain, observable

_SCREENING = None          # (step in w = sqrt(x), [chi at w = 0, step, 2 step, ...], x beyond which chi ~ x^-3)
_CACHE = {}


def thomas_fermi_screening():
    """chi(x) of the neutral Thomas-Fermi atom on a grid in w = sqrt(x).

    In w the equation is regular:  d chi / dw = 2 w p,  dp/dw = 2 chi^(3/2),  p = d chi / dx.  The initial slope
    p(0) is found by bisection: too steep and chi crosses zero, too shallow and chi turns upward."""
    global _SCREENING
    if _SCREENING is not None:
        return _SCREENING
    step, count = 0.01, 1200                          # out to x = 144

    def run(slope):
        chi, p, values = 1.0, slope, [1.0]
        for index in range(count):
            w = index * step
            k1c, k1p = 2 * w * p, 2 * chi ** 1.5
            c2, p2 = chi + 0.5 * step * k1c, p + 0.5 * step * k1p
            if c2 <= 0:
                return "crossed", values
            k2c, k2p = 2 * (w + 0.5 * step) * p2, 2 * c2 ** 1.5
            c3, p3 = chi + 0.5 * step * k2c, p + 0.5 * step * k2p
            if c3 <= 0:
                return "crossed", values
            k3c, k3p = 2 * (w + 0.5 * step) * p3, 2 * c3 ** 1.5
            c4, p4 = chi + step * k3c, p + step * k3p
            if c4 <= 0:
                return "crossed", values
            k4c, k4p = 2 * (w + step) * p4, 2 * c4 ** 1.5
            chi += step * (k1c + 2 * k2c + 2 * k3c + k4c) / 6
            p += step * (k1p + 2 * k2p + 2 * k3p + k4p) / 6
            if chi <= 0:
                return "crossed", values
            if p > 0:
                return "turned", values
            values.append(chi)
        return "end", values

    low, high = -2.0, -1.0                            # crossed at low, turned at high
    for _ in range(200):
        middle = 0.5 * (low + high)
        outcome, _ = run(middle)
        if outcome == "crossed":
            low = middle
        else:
            high = middle
        if high - low < 1e-15:
            break
    _, below = run(low)
    _, above = run(high)
    # The two bracketing solutions agree until the instability of the equation separates them; keep that part.
    agree = 0
    while agree < min(len(below), len(above)) - 1 and abs(below[agree] - above[agree]) < 1e-6 * above[agree]:
        agree += 1
    values = [0.5 * (a + b) for a, b in zip(below[:agree], above[:agree])]
    _SCREENING = (step, values, ((agree - 1) * step) ** 2)
    return _SCREENING


def screening(x):
    step, values, x_last = thomas_fermi_screening()
    if x >= x_last:
        return values[-1] * (x_last / x) ** 3         # the large-x form of the neutral atom, chi ~ 144 / x^3
    position = math.sqrt(x) / step
    index = int(position)
    fraction = position - index
    return values[index] * (1 - fraction) + values[index + 1] * fraction


def orbital_energy(nuclear_charge, alpha, kappa, self_interaction_removed=True):
    """Lowest bound state of the Dirac equation with angular number kappa (-1: 1s1/2, +1: 2p1/2, -2: 2p3/2) in the
    Thomas-Fermi potential.  Returns the binding energy in units of m c^2 (positive).

    Units hbar = c = m = 1.  With the large and small radial functions G, F and x = ln r,
        dG/dx = -kappa G + (r (W + 1) + alpha Z_eff(r)) F,     dF/dx = kappa F - (r (W - 1) + alpha Z_eff(r)) G,
    where W is the total energy and V = -alpha Z_eff / r.  The lowest state of each kappa has no node in G: if W is
    too high G crosses zero, if too low G turns away from the axis beyond the classical turning point."""
    key = (nuclear_charge, alpha, kappa, self_interaction_removed)
    if key in _CACHE:
        return _CACHE[key]
    z = float(nuclear_charge)
    z_alpha = z * alpha
    if abs(kappa) <= z_alpha:
        raise Abstain("Z alpha exceeds |kappa|: no bound solution for a point nucleus")
    length = 0.5 * (0.75 * math.pi) ** (2.0 / 3.0) / (alpha * z ** (1.0 / 3.0))       # b, in units of hbar / m c
    cloud = z - 1.0 if self_interaction_removed else z
    core = z - cloud
    h = 0.01
    x_start, x_stop = math.log(1.0e-6), math.log(60.0 / (alpha * z ** (1.0 / 3.0)))
    steps = int((x_stop - x_start) / h)
    radii = [math.exp(x_start + 0.5 * h * i) for i in range(2 * steps + 1)]          # grid and half-grid points
    charge = [alpha * (core + cloud * screening(r / length)) for r in radii]
    gamma = math.sqrt(kappa * kappa - z_alpha * z_alpha)

    def too_high(w):
        g, f = 1.0, (gamma + kappa) / z_alpha
        up, down = w + 1.0, w - 1.0
        for i in range(steps):
            r0, r1, r2 = radii[2 * i], radii[2 * i + 1], radii[2 * i + 2]
            q0, q1, q2 = charge[2 * i], charge[2 * i + 1], charge[2 * i + 2]
            a0, b0 = r0 * up + q0, r0 * down + q0
            a1, b1 = r1 * up + q1, r1 * down + q1
            a2, b2 = r2 * up + q2, r2 * down + q2
            k1g, k1f = -kappa * g + a0 * f, kappa * f - b0 * g
            g2, f2 = g + 0.5 * h * k1g, f + 0.5 * h * k1f
            k2g, k2f = -kappa * g2 + a1 * f2, kappa * f2 - b1 * g2
            g3, f3 = g + 0.5 * h * k2g, f + 0.5 * h * k2f
            k3g, k3f = -kappa * g3 + a1 * f3, kappa * f3 - b1 * g3
            g4, f4 = g + h * k3g, f + h * k3f
            k4g, k4f = -kappa * g4 + a2 * f4, kappa * f4 - b2 * g4
            slope = (k1g + 2 * k2g + 2 * k3g + k4g) / 6
            g += h * slope
            f += h * (k1f + 2 * k2f + 2 * k3f + k4f) / 6
            if g <= 0.0:
                return True                            # a node: the trial energy is above the eigenvalue
            if b2 < 0.0 and slope > 0.0:
                return False                           # growing in the forbidden region: below the eigenvalue
            if g > 1.0e200:
                g, f = g * 1.0e-200, f * 1.0e-200
        return False

    low, high = math.sqrt(1.0 - min(z_alpha, 0.999) ** 2) - 0.05, 1.0 - 1.0e-12
    for _ in range(60):
        middle = 0.5 * (low + high)
        if too_high(middle):
            high = middle
        else:
            low = middle
    _CACHE[key] = 1.0 - 0.5 * (low + high)
    return _CACHE[key]


@observable("atom.k_alpha_xray")
def k_alpha(inputs, ctx):
    c = ctx.constants
    rest_ev = c["m_e"] * c["c"] ** 2 / c["e"]
    z, alpha = inputs["nuclear_charge"], c["alpha"]
    if z < 10:
        raise Abstain("the statistical model of the atom is not used below neon: too few electrons for a degenerate gas, and no filled 2p shell")

    def lines(removed):
        s, p1, p3 = (orbital_energy(z, alpha, kappa, removed) for kappa in (-1, 1, -2))
        return rest_ev * (s - p3), rest_ev * (p1 - p3)

    line, splitting = lines(True)
    line_bare, splitting_bare = lines(False)
    outputs, sigma = {}, {}
    if "k_alpha1_ev" in ctx.outputs:
        outputs["k_alpha1_ev"], sigma["k_alpha1_ev"] = line, abs(line - line_bare)
    if "k_alpha_splitting_ev" in ctx.outputs:
        outputs["k_alpha_splitting_ev"], sigma["k_alpha_splitting_ev"] = splitting, abs(splitting - splitting_bare)
    return outputs, {"sigma": sigma}
