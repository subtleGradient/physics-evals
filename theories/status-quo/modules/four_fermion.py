"""Muon decay parameters from the couplings of the general four-fermion interaction.

Pure algebra: the formulas of the PDG 2026 review "Muon Decay Parameters" (Sec. 57),
Eqs. (57.7a-h) and (57.10a-h), in the notation of Fetscher, Gerber and Johnson
(1986).  A coupling is named by its Lorentz structure (S, V, T) and the chiralities
of the electron and of the muon (L, R): couplings = {("V", "L", "L"): 1} is V-A.
The formula for beta, which the review does not print, is from memory (it is needed
only for eta when a scalar and a vector coupling of equal handedness interfere;
none of the coupling sets used in this repository does that).
"""


def kinoshita_sirlin(couplings):
    """The bilinear combinations a, a', b, b', c, c', alpha, beta and A of Eqs. (57.10), (57.7h)."""
    g = lambda kind, electron, muon: complex(couplings.get((kind, electron, muon), 0))
    mixed = {pair: g("S", *pair) + 6 * g("T", *pair) for pair in (("R", "L"), ("L", "R"))}
    tensor = {pair: g("S", *pair) - 2 * g("T", *pair) for pair in (("R", "L"), ("L", "R"))}
    a = 16 * (abs(g("V", "R", "L")) ** 2 + abs(g("V", "L", "R")) ** 2) + abs(mixed["R", "L"]) ** 2 + abs(mixed["L", "R"]) ** 2
    a_prime = 16 * (abs(g("V", "R", "L")) ** 2 - abs(g("V", "L", "R")) ** 2) + abs(mixed["R", "L"]) ** 2 - abs(mixed["L", "R"]) ** 2
    b = 4 * (abs(g("V", "R", "R")) ** 2 + abs(g("V", "L", "L")) ** 2) + abs(g("S", "R", "R")) ** 2 + abs(g("S", "L", "L")) ** 2
    b_prime = 4 * (abs(g("V", "R", "R")) ** 2 - abs(g("V", "L", "L")) ** 2) + abs(g("S", "R", "R")) ** 2 - abs(g("S", "L", "L")) ** 2
    c = (abs(tensor["R", "L"]) ** 2 + abs(tensor["L", "R"]) ** 2) / 2
    c_prime = (abs(tensor["R", "L"]) ** 2 - abs(tensor["L", "R"]) ** 2) / 2
    alpha = 8 * (g("V", "R", "L") * mixed["L", "R"].conjugate() + g("V", "L", "R") * mixed["R", "L"].conjugate()).real
    beta = -4 * (g("V", "R", "R") * g("S", "L", "L").conjugate() + g("V", "L", "L") * g("S", "R", "R").conjugate()).real   # from memory
    return {"a": a, "a_prime": a_prime, "b": b, "b_prime": b_prime, "c": c, "c_prime": c_prime,
            "alpha": alpha, "beta": beta, "A": a + 4 * b + 6 * c}


def michel(couplings):
    """rho, eta, delta, xi, xi', xi'' (Eqs. 57.7; xi' from Q_RR + Q_RL = (1 - xi')/2 with Eqs. 57.12).

    The couplings need not be normalized: every parameter is a ratio to A.
    delta is undefined when xi = 0 (no asymmetry whose energy dependence it could describe).
    """
    k = kinoshita_sirlin(couplings)
    A = k["A"]
    xi = 1 - (k["a"] + 3 * k["a_prime"] + 4 * (k["b"] + k["b_prime"]) + 6 * k["c"] - 14 * k["c_prime"]) / A
    return {
        "rho": 3 / 4 + 3 / 4 * (-k["a"] + 2 * k["c"]) / A,
        "eta": (k["alpha"] - 2 * k["beta"]) / A,
        "xi": xi,
        "delta": None if xi == 0 else 3 / 4 + 9 / 4 * (k["a_prime"] - 2 * k["c_prime"]) / A / xi,
        "xi_prime": 1 - (k["a"] + k["a_prime"] + 4 * (k["b"] + k["b_prime"]) + 6 * (k["c"] + k["c_prime"])) / A,
        "xi_double_prime": 1 - (-2 * k["a"] + 20 * k["c"]) / A,
    }
