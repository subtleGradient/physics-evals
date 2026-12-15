"""Two-electron atoms: a Hylleraas variational calculation with relativistic and
radiative corrections, all of it run here.

Wave function.  Non-relativistic Hamiltonian of two electrons and a nucleus of charge
Z, in the coordinates s = r1 + r2, t = r1 - r2, u = r12 of Hylleraas (1929):

    psi = exp(-k s / 2) * sum c_lmn (k s)^l (k t)^(2m) (k u)^n,     l + 2m + n <= OMEGA

(161 terms for OMEGA = 10).  The matrix elements are short combinations of

    int_0^inf ds s^a e^-s int_0^s du u^b int_0^u dt t^c = (a + b + c + 2)! / ((c + 1)(b + c + 2)),

evaluated in extended precision; the linear coefficients come from the generalized
eigenvalue problem and the scale k from minimizing the energy.  For helium
E = -2.90372437 hartree; the last step in OMEGA lowers it by 2e-8.

Corrections, as expectation values with that wave function (Gauss quadrature on two
grids, exact for the polynomial integrands):

  nuclear motion   reduced-mass scaling and the mass-polarization term (mu/M) <p1.p2>
  alpha^2          Breit-Pauli Hamiltonian of a singlet S state:
                   -(1/8)<p1^4 + p2^4> + (pi Z/2)<delta(r1) + delta(r2)> + pi <delta(r12)>
                   + orbit-orbit term; p^4 and the delta functions in Drachman's
                   regularized forms, which use H psi = E psi
  alpha^3          leading radiative correction (Kabir-Salpeter, Araki, Sucher):
                   (4Z/3)[19/30 - 2 ln alpha - ln k0]<delta(r1) + delta(r2)>
                   + [164/15 + (14/3) ln alpha]<delta(r12)> - (14/3) Q,
                   Q = <P(1/r12^3)>/(4 pi).  The two-electron Bethe logarithm is replaced by
                   that of the one-electron ion, ln k0(1s) + 2 ln Z (atomic_bethe.py)
  higher orders    whatever the one-electron module gives for the ion beyond these orders
                   (higher Dirac and radiative terms, recoil, nuclear size), multiplied by
                   the ratio of the electron densities at the nucleus, atom to ion

The ionization energy is E(ion, one-electron module) - E(atom).  What is missing:
electron-electron effects of order alpha^4 and beyond, the difference between the
true and the hydrogenic Bethe logarithm, relativistic recoil.  The stated uncertainty
is the higher-order term above divided by Z (the share that electron-electron effects
typically have), combined with the basis-set convergence of the energy (difference
between OMEGA and OMEGA - 1).
"""
import math
import numpy as np
from pe_theory import Abstain
from scipy.linalg import cholesky, eigh, solve_triangular
from scipy.optimize import minimize_scalar
from scipy.special import digamma, roots_laguerre, roots_legendre

OMEGA = 10
_CACHE = {}


def _basis():
    return [(l, 2 * m, n) for l in range(OMEGA + 1) for m in range(OMEGA // 2 + 1) for n in range(OMEGA + 1)
            if l + 2 * m + n <= OMEGA]


def _matrices():
    """Overlap, potential (nuclear and electron-electron parts) and kinetic matrices at k = 1.

    With a, c, b the summed powers of s, t, u of two basis functions, every element is a short
    combination of J(a, b, c) = (a + b + c + 2)! / ((c + 1)(b + c + 2)).  Evaluated in extended
    precision and rounded once, so the matrices are the exact ones to the last bit or two.
    """
    if "matrices" in _CACHE:
        return _CACHE["matrices"]
    l, m, n = (np.array(column) for column in zip(*_basis()))
    a, c, b = l[:, None] + l[None, :], m[:, None] + m[None, :], n[:, None] + n[None, :]
    ll, mm, nn = l[:, None] * l[None, :], m[:, None] * m[None, :], n[:, None] * n[None, :]
    l_sum, n_sum = a, b
    ln = l[:, None] * n[None, :] + n[:, None] * l[None, :]
    mn = m[:, None] * n[None, :] + n[:, None] * m[None, :]
    factorial = np.cumprod(np.concatenate([[1], np.arange(1, 4 * OMEGA + 8)]).astype(np.longdouble))

    def j(da, db, dc):
        """J(a + da, b + db, c + dc); zero where a power would be negative (its coefficient vanishes there)."""
        pa, pb, pc = a + da, b + db, c + dc
        valid = (pa >= 0) & (pb >= 0) & (pc >= 0)
        total = np.where(valid, pa + pb + pc + 2, 0)
        return np.where(valid, factorial[total] / ((pc + 1) * (pb + pc + 2)), 0)

    quarter, half = np.longdouble(1) / 4, np.longdouble(1) / 2
    out = {
        "overlap": j(2, 1, 0) - j(0, 1, 2),                                # weight u (s^2 - t^2)
        "nuclear": 4 * j(1, 1, 0),                                         # 4 s u  (times Z)
        "repulsion": j(2, 0, 0) - j(0, 0, 2),                              # s^2 - t^2
        # (1/2)(|grad_1 psi|^2 + |grad_2 psi|^2) = u (s^2 - t^2)(f_s g_s + f_t g_t + f_u g_u)
        #   + s (u^2 - t^2)(f_s g_u + f_u g_s) + t (s^2 - u^2)(f_t g_u + f_u g_t)
        "kinetic": (quarter * (j(2, 1, 0) - j(0, 1, 2)) - half * l_sum * (j(1, 1, 0) - j(-1, 1, 2))
                    + ll * (j(0, 1, 0) - j(-2, 1, 2)) + mm * (j(2, 1, -2) - j(0, 1, 0)) + nn * (j(2, -1, 0) - j(0, -1, 2))
                    - half * n_sum * (j(1, 1, 0) - j(1, -1, 2)) + ln * (j(0, 1, 0) - j(0, -1, 2))
                    + mn * (j(2, -1, 0) - j(0, 1, 0))),
    }
    _CACHE["matrices"] = {name: np.asarray(value, dtype=float) for name, value in out.items()}
    return _CACHE["matrices"]


def _orthonormalized(degree_limit):
    """Kinetic and potential matrices in a basis orthonormalized by the Cholesky factor of the overlap."""
    key = ("orthonormal", degree_limit)
    if key not in _CACHE:
        matrix = _matrices()
        keep = np.array([sum(function) <= degree_limit for function in _basis()])
        pick = np.ix_(keep, keep)
        norm = 1 / np.sqrt(np.diag(matrix["overlap"])[keep])
        scale = norm[:, None] * norm[None, :]
        factor = cholesky(matrix["overlap"][pick] * scale, lower=True)

        def transform(block):
            half = solve_triangular(factor, block[pick] * scale, lower=True)
            return solve_triangular(factor, half.T, lower=True)

        back = solve_triangular(factor.T, np.eye(factor.shape[0]), lower=False) * norm[:, None]
        _CACHE[key] = (keep, transform(matrix["kinetic"]), transform(matrix["nuclear"]), transform(matrix["repulsion"]), back)
    return _CACHE[key]


def _solve(z, degree_limit):
    """Lowest state with l + 2m + n <= degree_limit: scale k, energy (hartree), coefficients in the full basis."""
    keep, kinetic, nuclear, repulsion, back = _orthonormalized(degree_limit)
    attraction = z * nuclear - repulsion

    def lowest(k):
        hamiltonian = k * k * kinetic - k * attraction
        energies, vectors = eigh((hamiltonian + hamiltonian.T) / 2, subset_by_index=[0, 0])
        return energies[0], vectors[:, 0]

    k = minimize_scalar(lambda k: lowest(k)[0], bounds=(z, 4 * z), method="bounded", options={"xatol": 1e-3 * z}).x
    energy, vector = lowest(k)
    coefficients = np.zeros(len(keep))
    coefficients[keep] = back @ vector
    return k, energy, coefficients


def _derivatives_on_grid(coefficients, s, t, u):
    """Polynomial part of psi exp(s/2) and of its first and second derivatives at the points (s, t, u)."""
    names = ("f", "s", "t", "u", "ss", "tt", "uu", "st", "su", "tu")
    out = {name: np.zeros_like(s) for name in names}
    zero = np.zeros_like(s)
    powers = [[x ** exponent for exponent in range(OMEGA + 1)] for x in (s, t, u)]

    def power(variable, exponent):
        return powers[variable][exponent] if exponent >= 0 else zero

    for c, (l, m, n) in zip(coefficients, _basis()):
        if c == 0:
            continue
        g0 = power(0, l)
        g1 = l * power(0, l - 1) - g0 / 2
        g2 = l * (l - 1) * power(0, l - 2) - l * power(0, l - 1) + g0 / 4
        a0, a1, a2 = power(1, m), m * power(1, m - 1), m * (m - 1) * power(1, m - 2)
        b0, b1, b2 = power(2, n), n * power(2, n - 1), n * (n - 1) * power(2, n - 2)
        for name, value in (("f", g0 * a0 * b0), ("s", g1 * a0 * b0), ("t", g0 * a1 * b0), ("u", g0 * a0 * b1),
                            ("ss", g2 * a0 * b0), ("tt", g0 * a2 * b0), ("uu", g0 * a0 * b2),
                            ("st", g1 * a1 * b0), ("su", g1 * a0 * b1), ("tu", g0 * a1 * b1)):
            out[name] += c * value
    return out


def _gradient_squared(d, s, t, u):
    """|grad_1 psi|^2 + |grad_2 psi|^2 in Hylleraas coordinates."""
    return (2 * (d["s"] ** 2 + d["t"] ** 2 + d["u"] ** 2)
            + 4 / (u * (s * s - t * t)) * (s * (u * u - t * t) * d["s"] * d["u"] + t * (s * s - u * u) * d["t"] * d["u"]))


def _expectation_values(z, k, energy, c):
    """Atomic-unit expectation values needed for the mass, alpha^2 and alpha^3 corrections."""
    eps = energy / k ** 2                                   # energy in the scaled coordinates
    laguerre, laguerre_w = roots_laguerre(2 * OMEGA + 4)
    legendre, legendre_w = roots_legendre(2 * OMEGA)
    unit, unit_w = (legendre + 1) / 2, legendre_w / 2

    # Grid A: s, p = u/s, q = t/u.  ds du dt = s^2 p ds dp dq; handles 1/u^2 and 1/(r1 r2).
    s, p, q = np.meshgrid(laguerre, unit, unit, indexing="ij")
    bare = laguerre_w[:, None, None] * unit_w[None, :, None] * unit_w[None, None, :]
    u, t = s * p, s * p * q
    r1, r2 = (s + t) / 2, (s - t) / 2
    d = _derivatives_on_grid(c, s, t, u)
    w = bare * s * s * p * u * (s * s - t * t)
    norm = np.sum(w * d["f"] ** 2)

    def mean(values):
        return np.sum(w * values) / norm

    psi2 = d["f"] ** 2
    potential = -z * (1 / r1 + 1 / r2) + 1 / u
    gradient = _gradient_squared(d, s, t, u)
    mean_potential = mean(potential * psi2)
    inv_u2, inv_r1r2, inv_ru = mean(psi2 / u ** 2), mean(psi2 / (r1 * r2)), mean(psi2 * (1 / r1 + 1 / r2) / u)
    # <delta(r12)>, regularized: 4 pi delta = 2 (1/u)(E - V) - (1/u)(|grad_1|^2 + |grad_2|^2)
    delta_12 = k ** 3 / (4 * math.pi) * (2 * mean((eps - potential / k) * psi2 / u) - mean(gradient / u))
    # (s + t) u Laplacian_1 psi and (s - t) u Laplacian_2 psi are polynomials:
    lap_1 = ((s + t) * u * (d["ss"] + 2 * d["st"] + d["tt"]) + 4 * u * (d["s"] + d["t"])
             + (s + t) * (u * d["uu"] + 2 * d["u"]) + 2 * (s * t + u * u) * (d["su"] + d["tu"]))
    lap_2 = ((s - t) * u * (d["ss"] - 2 * d["st"] + d["tt"]) + 4 * u * (d["s"] - d["t"])
             + (s - t) * (u * d["uu"] + 2 * d["u"]) + 2 * (u * u - s * t) * (d["su"] - d["tu"]))
    lap_lap = np.sum(bare * s * s * p * lap_1 * lap_2 / u) / norm
    # orbit-orbit: (1/2) <psi| (1/u) [grad_1.grad_2 + rhat rhat : grad_1 grad_2] |psi>
    f12, f1u, f2u = d["ss"] - d["tt"], d["su"] + d["tu"], d["su"] - d["tu"]
    cos_12 = (s * s + t * t - 2 * u * u) / (s * s - t * t)
    cos_1, cos_2 = (s * t + u * u) / ((s + t) * u), (s * t - u * u) / ((s - t) * u)
    orbit_orbit = k ** 3 / 2 * mean(d["f"] / u * ((cos_12 + cos_1 * cos_2) * f12 + 2 * cos_2 * f2u - 2 * cos_1 * f1u
                                                  - 2 * d["uu"] - 2 / u * d["u"]))
    p1p2 = -k * k * mean(d["f"] * (cos_12 * f12 + cos_2 * f2u - cos_1 * f1u - d["uu"] - 2 / u * d["u"]))
    # Araki-Sucher: principal-value <1/r12^3> = lim [ <theta(u - e)/u^3> + 4 pi (gamma + ln e) <delta(r12)> ]
    at_coalescence = _derivatives_on_grid(c, s, 0 * s, 0 * s)["f"] ** 2
    regular = np.sum(bare * s * s * (psi2 * (1 - p * p * q * q) - at_coalescence) / p)
    logarithmic, contact = 0.0, 0.0
    functions = [(value, l) for value, (l, m, n) in zip(c, _basis()) if m == 0 and n == 0 and value]
    for c_i, l_i in functions:
        for c_j, l_j in functions:
            moment = c_i * c_j * math.factorial(l_i + l_j + 2)
            contact += moment
            logarithmic += moment * digamma(l_i + l_j + 3)
    one_over_r3 = k ** 3 * (regular + logarithmic + (np.euler_gamma - math.log(k)) * contact) / norm

    # Grid B: larger radius a, r2 = a x, u = a (1 + x y).  r1 r2 u dr1 dr2 du = a^4 x^2 u da dx dy; handles 1/r^2.
    x, y, scaled = np.meshgrid(unit, legendre, laguerre, indexing="ij")
    a = scaled / (1 + x)
    r1, r2, u = a, a * x, a * (1 + x * y)
    s, t = r1 + r2, r1 - r2
    d = _derivatives_on_grid(c, s, t, u)
    w = unit_w[:, None, None] * legendre_w[None, :, None] * laguerre_w[None, None, :] / (1 + x) * a ** 4 * x ** 2 * u
    norm = np.sum(w * d["f"] ** 2)
    psi2 = d["f"] ** 2
    potential = -z * (1 / r1 + 1 / r2) + 1 / u
    inv_r2 = np.sum(w * psi2 * (1 / r1 ** 2 + 1 / r2 ** 2)) / norm
    # <delta(r1) + delta(r2)>, regularized: 4 pi delta(r1) = (4/r1)(E - V) - (2/r1)(|grad_1|^2 + |grad_2|^2)
    delta_1 = k ** 3 / (4 * math.pi) * np.sum(w * (1 / r1 + 1 / r2) * (4 * (eps - potential / k) * psi2
                                                                    - 2 * _gradient_squared(d, s, t, u))) / norm
    # <p1^4 + p2^4> = 4 <(E - V)^2> - 2 <Laplacian_1 psi | Laplacian_2 psi>
    potential_squared = z * z * (inv_r2 + 2 * inv_r1r2) - 2 * z * inv_ru + inv_u2
    p4 = k ** 4 * (4 * (eps * eps - 2 * eps * mean_potential / k + potential_squared / k ** 2) - 2 * lap_lap)
    return {"p1p2": p1p2, "delta_1": delta_1, "delta_12": delta_12, "p4": p4, "orbit_orbit": orbit_orbit,
            "one_over_r3": one_over_r3}


def ground_state(z):
    """1s^2 1S in atomic units, infinite nuclear mass: energy, expectation values, and the energy in the basis OMEGA - 1."""
    key = ("ground", round(z, 9))
    if key not in _CACHE:
        k, energy, coefficients = _solve(z, OMEGA)
        state = _expectation_values(z, k, energy, coefficients)
        state["energy"] = energy
        state["energy_smaller_basis"] = _solve(z, OMEGA - 1)[1]
        state["breit_pauli"] = (-state["p4"] / 8 + math.pi * z / 2 * state["delta_1"]
                                + math.pi * state["delta_12"] + state["orbit_orbit"])
        _CACHE[key] = state
    return _CACHE[key]


def ionization_energy(inputs, ctx, one_electron_level, bethe_logarithm):
    z = inputs["nuclear_charge"]
    if not (round(inputs["n"]) == 1 and round(inputs["l"]) == 0 and round(inputs["multiplicity"]) == 1):
        raise Abstain("only the 1s^2 1S ground level of two-electron atoms is implemented (excited levels need a larger basis)")
    constants = ctx.constants
    alpha = constants["alpha"]
    state = ground_state(z)
    nucleus_over_electron = inputs["nuclear_mass_u"] * constants["m_u"] / constants["m_e"]
    reduced = nucleus_over_electron / (1 + nucleus_over_electron)                 # mu / m_e
    bethe = bethe_logarithm(1, 0) + 2 * math.log(z)
    one_electron_log = 4 * z / 3 * (19 / 30 - 2 * math.log(alpha) - bethe)

    non_relativistic = reduced * (state["energy"] + reduced / nucleus_over_electron * state["p1p2"])
    radiative = (one_electron_log * state["delta_1"] + (164 / 15 + 14 / 3 * math.log(alpha)) * state["delta_12"]
                 - 14 / 3 * state["one_over_r3"] / (4 * math.pi))
    ion, _ = one_electron_level(1, 0, 1 / 2, dict(inputs, n=1, l=0, j=1 / 2), constants)
    ion /= alpha ** 2                                                             # m_e c^2 -> hartree
    ion_density = z ** 3 / math.pi
    ion_same_orders = reduced * (-z * z / 2 - alpha ** 2 * z ** 4 / 8 + alpha ** 3 * one_electron_log * ion_density)
    higher_orders = (ion - ion_same_orders) * state["delta_1"] / ion_density
    atom = non_relativistic + reduced * (alpha ** 2 * state["breit_pauli"] + alpha ** 3 * radiative) + higher_orders
    hartree_ev = 2 * constants["R_inf"] * constants["h"] * constants["c"] / constants["e"]
    truncation = math.hypot(higher_orders / z, state["energy_smaller_basis"] - state["energy"])
    return {"ionization_energy_ev": (ion - atom) * hartree_ev}, {"sigma": {"ionization_energy_ev": truncation * hartree_ev}}
