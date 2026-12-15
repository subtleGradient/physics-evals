"""One-electron atoms in bound-state QED, at the order evaluated in this repository.

Level energy of (n, l, j) for nuclear charge Z, nuclear mass M, in units of m_e c^2
(notation of the CODATA adjustments; m_r = reduced mass, L = ln[(m_e/m_r)(Z alpha)^-2]):

  Dirac + recoil      M + m_r[f - 1] - m_r^2 [f - 1]^2 / 2(M + m_e) + Barker-Glover term,
                      f = Dirac's energy function of (n, j, Z alpha)
  relativistic recoil Salpeter term (Z alpha)^5 m_e/M, and the (Z alpha)^6 m_e/M term
  self-energy         (alpha/pi)(Z alpha)^4 / n^3 * [A41 L + A40 + A50 (Z alpha)
                      + (Z alpha)^2 (A62 L^2 + A61 L)], A40 with the Bethe logarithm
                      computed in atomic_bethe.py
  vacuum polarization the same orders (Uehling; no Wichmann-Kroll, no muonic or hadronic loops)
  two loops           (alpha/pi)^2 (Z alpha)^4 B40
  nuclear size        leading term for s states from the rms charge radius

Not included: the non-logarithmic alpha (Z alpha)^6 remainder, two-loop (Z alpha)^5 and
beyond, three loops, nuclear polarizability.  Those coefficients are numerical results
of the literature that this repository does not reproduce; their absence is the stated
uncertainty below (about 1.6 MHz on the 1s level of hydrogen, 5e-10 of the binding
energy; it grows as Z^6).  The rational coefficients that are used (139/32, 601/180,
2179/648, ...) are closed-form results of QED perturbation theory typed in here, and
are charged as literals.

The Rydberg constant and alpha are consumed as measured constants.  CODATA determined
R_inf from the hydrogen spectrum itself, so the overall scale of the hydrogen levels is
not a prediction of this module beyond the 1e-10 level; the pattern of levels is.

"""
import math
import pathlib
import sys

from pe_theory import Abstain, observable
from scipy.special import zeta

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import atomic_bethe          # noqa: E402  (same directory)

ZETA3 = float(zeta(3))
LOG2 = math.log(2)
PI = math.pi


def _kappa(l, j):
    return (-1) ** round(j - l + 1 / 2) * (j + 1 / 2)


def level_terms(n, l, j, z, nuclear_mass_u, radius_fm, constants):
    """Contributions to the level energy in units of m_e c^2, and the truncation estimate."""
    alpha = constants["alpha"]
    za = z * alpha
    big_m = nuclear_mass_u * constants["m_u"] / constants["m_e"]          # nuclear mass in electron masses
    m_r = big_m / (1 + big_m)
    compton_fm = constants["hbar"] / (constants["m_e"] * constants["c"]) * 1e15
    s_state = 1.0 if l == 0 else 0.0
    kappa = _kappa(l, j)
    k = j + 1 / 2
    f = 1 / math.sqrt(1 + za * za / (n - k + math.sqrt(k * k - za * za)) ** 2)
    bethe = atomic_bethe.bethe_logarithm(n, l)
    harmonic = sum(1 / i for i in range(1, n + 1))
    log_za = math.log(1 / (za * za))
    big_l = math.log(1 / (za * za * m_r))
    terms = {}

    terms["dirac_recoil"] = (m_r * (f - 1) - m_r ** 2 * (f - 1) ** 2 / (2 * (big_m + 1))
                             + (1 - s_state) / (kappa * (2 * l + 1)) * za ** 4 * m_r ** 3 / (2 * n ** 3 * big_m ** 2))

    a_n = -2 * (math.log(2 / n) + harmonic + 1 - 1 / (2 * n)) if l == 0 else 1 / (l * (l + 1) * (2 * l + 1))
    mass_log = 2 / (big_m ** 2 - 1) * (big_m ** 2 * math.log(1 / m_r) - math.log(big_m / m_r)) if l == 0 else 0.0
    terms["recoil_5"] = (m_r ** 3 / big_m * za ** 5 / (PI * n ** 3)
                         * (s_state * log_za / 3 - 8 / 3 * bethe - s_state / 9 - 7 / 3 * a_n - mass_log))
    d60 = 4 * LOG2 - 7 / 2 if l == 0 else (3 - l * (l + 1) / n ** 2) * 2 / ((4 * l * l - 1) * (2 * l + 3))
    terms["recoil_6"] = za ** 6 / (n ** 3 * big_m) * d60

    one_loop = alpha / PI * za ** 4 / n ** 3 * m_r ** 3
    a40 = -4 / 3 * bethe + 10 / 9 * s_state - (1 - s_state) / (2 * kappa * (2 * l + 1) * m_r)
    a50 = (139 / 32 - 2 * LOG2) * PI * s_state
    a62 = -s_state
    if l == 0:
        a61 = 4 * harmonic + 28 / 3 * LOG2 - 4 * math.log(n) - 601 / 180 - 77 / (45 * n * n)
    else:
        a61 = ((1 - 1 / n ** 2) * (2 / 15 + (1 / 3 if j < 1 else 0)) * (1 if l == 1 else 0)
               + (96 * n * n - 32 * l * (l + 1)) / (3 * n * n * (2 * l - 1) * (2 * l) * (2 * l + 1) * (2 * l + 2) * (2 * l + 3)))
    terms["self_energy"] = one_loop * (4 / 3 * s_state * big_l + a40 + a50 * za + za * za * (a62 * big_l ** 2 + a61 * big_l))
    terms["vacuum_polarization"] = one_loop * s_state * (-4 / 15 + 5 * PI / 48 * za - 2 / 15 * za * za * big_l)

    b40 = ((3 * PI ** 2 / 2 * LOG2 - 10 * PI ** 2 / 27 - 2179 / 648 - 9 / 4 * ZETA3) * s_state
           + (PI ** 2 * LOG2 / 2 - PI ** 2 / 12 - 197 / 144 - 3 / 4 * ZETA3) * (1 - s_state) / (kappa * (2 * l + 1)))
    terms["two_loop"] = (alpha / PI) ** 2 * za ** 4 / n ** 3 * m_r ** 3 * b40
    terms["nuclear_size"] = 2 / 3 * m_r ** 3 * za ** 2 / n ** 3 * (za * radius_fm / compton_fm) ** 2 * s_state

    # Truncation: the largest single alpha (Z alpha)^6 term kept stands for the remainder of that order
    # that is not kept; the two-loop term kept stands for the two-loop terms that follow it.
    missing_one_loop = one_loop * za * za * max(abs(a62) * big_l ** 2, abs(a61) * big_l)
    truncation = math.hypot(missing_one_loop, terms["two_loop"])
    return terms, truncation


def level(n, l, j, inputs, constants):
    n, l = int(round(n)), int(round(l))
    if not (n >= 1 and 0 <= l < n and j > 0 and abs(abs(j - l) - 1 / 2) < 1e-6):
        raise Abstain(f"no one-electron level with n = {n}, l = {l}, j = {j}")
    terms, truncation = level_terms(n, l, j, inputs["nuclear_charge"], inputs["nuclear_mass_u"],
                                    inputs["nuclear_charge_radius_fm"], constants)
    return sum(terms.values()), truncation


def _cm1_per_electron_mass(constants):
    """m_e c^2 / (h c) in cm^-1, through the Rydberg constant: m_e c / h = 2 R_inf / alpha^2."""
    return 2 * constants["R_inf"] / constants["alpha"] ** 2 / 100


@observable("atom.level_energy")
def level_energy(inputs, ctx):
    upper, sigma_upper = level(inputs["n"], inputs["l"], inputs["j"], inputs, ctx.constants)
    lower, sigma_lower = level(inputs["ref_n"], inputs["ref_l"], inputs["ref_j"], inputs, ctx.constants)
    scale = _cm1_per_electron_mass(ctx.constants)
    return ({"energy_cm1": (upper - lower) * scale},
            {"sigma": {"energy_cm1": math.hypot(sigma_upper, sigma_lower) * scale}})


def _ev_per_cm1(constants):
    return 100 * constants["h"] * constants["c"] / constants["e"]


@observable("atom.ionization_energy")
def ionization_energy(inputs, ctx):
    electrons = int(round(inputs["electrons"]))
    if electrons == 1:
        energy, sigma = level(inputs["n"], inputs["l"], inputs["j"], inputs, ctx.constants)
        scale = _cm1_per_electron_mass(ctx.constants) * _ev_per_cm1(ctx.constants)
        return {"ionization_energy_ev": -energy * scale}, {"sigma": {"ionization_energy_ev": sigma * scale}}
    if electrons == 2:
        import atomic_twoelectron
        return atomic_twoelectron.ionization_energy(inputs, ctx, level, atomic_bethe.bethe_logarithm)
    raise Abstain("atoms with more than two electrons are not implemented in the atomic module")
