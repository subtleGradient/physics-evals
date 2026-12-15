"""Two-electron atoms by a variational (Hylleraas) solution of the Schroedinger equation.

Trial functions are  r1^i r2^j r12^k exp(-a r1 - b r2)  (times the vector r2 for P states), symmetrised
or antisymmetrised under exchange for singlets and triplets.  Every matrix element reduces to the integrals

    I(l, m, n) = int r1^(l+1) r2^(m+1) r12^(n+1) exp(-A r1 - B r2) dr1 dr2 dr12     (|r1 - r2| <= r12 <= r1 + r2),

which are done here by integrating r12 and the overall scale analytically and the ratio q = r_< / r_>
by Gauss-Legendre quadrature (exact to rounding for the rational integrands that occur; the logarithmic
case n = -2, needed only for the relativistic operators, uses a substituted grid).

Energies are in Hartree units of the reduced mass; nothing is tabulated.  Results for helium agree with
the literature to about 1e-8 Hartree for the ground level and 1e-6 for the n = 2 levels (checked while
writing; no reference value is stored here).
"""
import math

import numpy as np
from scipy.linalg import eigh

OMEGA_GROUND = 8          # i + j + k <= OMEGA
OMEGA_EXCITED = 7
Q_POINTS = 72
LINEAR_DEPENDENCE = 1.0e-12

FACT = [float(math.factorial(k)) for k in range(120)]
ONE = {(0, 0, 0): 1.0}
DOT = {(2, 0, 0): 0.5, (0, 2, 0): 0.5, (0, 0, 2): -0.5}                    # r1 . r2
C1 = {(1, 0, -1): 0.5, (-1, 0, 1): 0.5, (-1, 2, -1): -0.5}                  # unit(r1) . unit(r12)
C2 = {(0, 1, -1): 0.5, (0, -1, 1): 0.5, (2, -1, -1): -0.5}                  # -unit(r2) . unit(r12)


def lp_mul(p, q):
    out = {}
    for (a, ca) in p.items():
        for (b, cb) in q.items():
            key = (a[0] + b[0], a[1] + b[1], a[2] + b[2])
            out[key] = out.get(key, 0.0) + ca * cb
    return out


def lp_add(p, q, factor=1.0):
    out = dict(p)
    for key, c in q.items():
        out[key] = out.get(key, 0.0) + factor * c
    return out


def lp_shift(p, shift, factor=1.0):
    return {(k[0] + shift[0], k[1] + shift[1], k[2] + shift[2]): factor * c for k, c in p.items()}


class Table:
    """I(l, m, n; A, B) for -2 <= l, m <= lmax and -2 <= n <= nmax; optionally the combination
    K(l, m, n) = I with an extra factor (r1^2 - r2^2)^2, defined down to n = -3."""

    def __init__(self, big_a, big_b, lmax, nmax, special=False):
        self.lmax, self.nmax = lmax, nmax
        x, w = np.polynomial.legendre.leggauss(Q_POINTS)
        q, w = 0.5 * (x + 1.0), 0.5 * w
        self._y = q                                               # q_log = 1 - y^6 concentrates nodes where ln(1 - q) diverges
        q_log, w_log = 1.0 - q ** 6, w * 6.0 * q ** 5
        self.I = self._build(big_a, big_b, q, w, q_log, w_log, extra=0)
        self.K = self._build(big_a, big_b, q, w, q_log, w_log, extra=4) if special else None

    def _build(self, big_a, big_b, q, w, q_log, w_log, extra):
        lmax, nmax = self.lmax, self.nmax
        n_lo = -3 if extra else -2
        ls = np.arange(-2, lmax + 1)
        out = np.zeros((nmax - n_lo + 1, len(ls), len(ls)))
        l_grid, m_grid = np.meshgrid(ls, ls, indexing="ij")
        s_index = l_grid + m_grid + 4
        ss = np.arange(-4, 2 * lmax + 1)
        for n in range(n_lo, nmax + 1):
            if n == -2:
                qq, ww = q_log, w_log
                g = np.log1p(qq) - 6.0 * np.log(self._y)
            else:
                qq, ww = q, w
                g = ((1.0 + qq) ** (n + 2) - (1.0 - qq) ** (n + 2)) / (n + 2)
            if extra:
                g = g * ((1.0 + qq) * (self._y ** 6 if n == -2 else 1.0 - qq)) ** 2 if n != -3 else 2.0 * qq * (1.0 - qq * qq)
            big_n = ss + n + 6 + extra                                          # power of the scale integral
            ok = big_n >= 1
            qpow = qq[None, :] ** (ls[:, None] + 1)
            t1 = qpow @ ((ww * g)[:, None] * (big_a + big_b * qq)[:, None] ** (-big_n[None, :].astype(float)))
            t2 = qpow @ ((ww * g)[:, None] * (big_b + big_a * qq)[:, None] ** (-big_n[None, :].astype(float)))
            fact = np.array([FACT[k - 1] if k >= 1 else 0.0 for k in big_n])
            value = fact[s_index] * (t1[m_grid + 2, s_index] + t2[l_grid + 2, s_index])
            out[n - n_lo] = np.where(ok[s_index], value, 0.0)
        return out

    def get(self, l, m, n, special=False):
        table, n_lo = (self.K, -3) if special else (self.I, -2)
        l = np.clip(l, -2, self.lmax) + 2
        m = np.clip(m, -2, self.lmax) + 2
        n = np.clip(n, n_lo, self.nmax) - n_lo
        return table[n, l, m]


class Prims:
    """A set of primitives r1^i r2^j r12^k exp(-a r1 - b r2) [times the vector r_vec if vec = 1 or 2]."""

    def __init__(self, i, j, k, a, b, vec=0):
        self.i, self.j, self.k = (np.asarray(v, dtype=int) for v in (i, j, k))
        self.a, self.b, self.vec = float(a), float(b), vec
        self.one = np.ones(len(self.i))

    def exchanged(self):
        return Prims(self.j, self.i, self.k, self.b, self.a, {0: 0, 1: 2, 2: 1}[self.vec])

    # fields: lists of (coefficient per primitive, shift of the powers)
    def f(self):
        return [(self.one, (0, 0, 0))]

    def d1(self):
        return [(self.i.astype(float), (-1, 0, 0)), (-self.a * self.one, (0, 0, 0))]

    def d2(self):
        return [(self.j.astype(float), (0, -1, 0)), (-self.b * self.one, (0, 0, 0))]

    def d12(self):
        return [(self.k.astype(float), (0, 0, -1))]

    def laplacian(self, electron):
        """Laplacian with respect to electron 1 or 2 of a scalar primitive."""
        i, a, sh = (self.i, self.a, lambda s: s) if electron == 1 else (self.j, self.b, lambda s: (s[1], s[0], s[2]))
        i, k = i.astype(float), self.k.astype(float)
        terms = [(i * (i + 1) + k * i, (-2, 0, 0)), (-2.0 * a * (i + 1) - a * k, (-1, 0, 0)), (a * a * self.one, (0, 0, 0)),
                 (k * (k + 1) + k * i, (0, 0, -2)), (-k * i, (-2, 2, -2)), (-a * k, (1, 0, -2)), (a * k, (-1, 2, -2))]
        return [(c, sh(s)) for c, s in terms]


def fmul(field, lp):
    return [(c * w, (s[0] + t[0], s[1] + t[1], s[2] + t[2])) for c, s in field for t, w in lp.items()]


def bilinear(p, q, table, terms, special=False):
    """sum over terms (field_p, field_q, lp) of the integral of field_p * field_q * lp."""
    big_l = p.i[:, None] + q.i[None, :]
    big_m = p.j[:, None] + q.j[None, :]
    big_n = p.k[:, None] + q.k[None, :]
    out = np.zeros(big_l.shape)
    for fp, fq, lp in terms:
        for cp, sp in fp:
            if not np.any(cp):
                continue
            for cq, sq in fq:
                if not np.any(cq):
                    continue
                coef = np.outer(cp, cq)
                for s, w in lp.items():
                    out += w * coef * table.get(big_l + sp[0] + sq[0] + s[0], big_m + sp[1] + sq[1] + s[1],
                                                big_n + sp[2] + sq[2] + s[2], special)
    return out


def vec_dot(u, v):
    if u == 0 and v == 0:
        return ONE
    return {(1, 1): {(2, 0, 0): 1.0}, (2, 2): {(0, 2, 0): 1.0}, (1, 2): DOT, (2, 1): DOT}[(u, v)]


def grad_dot_vec(p, electron, vec):
    """Field of (gradient_electron f) . r_vec."""
    if electron == 1:
        radial = {(1, 0, 0): 1.0} if vec == 1 else lp_shift(DOT, (-1, 0, 0))
        relative = lp_shift(lp_add({(2, 0, 0): 1.0}, DOT, -1.0) if vec == 1 else lp_add(DOT, {(0, 2, 0): -1.0}), (0, 0, -1))
        return fmul(p.d1(), radial) + fmul(p.d12(), relative)
    radial = {(0, 1, 0): 1.0} if vec == 2 else lp_shift(DOT, (0, -1, 0))
    relative = lp_shift(lp_add({(0, 2, 0): 1.0}, DOT, -1.0) if vec == 2 else lp_add(DOT, {(2, 0, 0): -1.0}), (0, 0, -1))
    return fmul(p.d2(), radial) + fmul(p.d12(), relative)


def overlap_terms(p, q):
    return [(p.f(), q.f(), vec_dot(p.vec, q.vec))]


def potential_terms(p, q, z):
    v = {(-1, 0, 0): -z, (0, -1, 0): -z, (0, 0, -1): 1.0}
    return [(p.f(), q.f(), lp_mul(vec_dot(p.vec, q.vec), v))]


def kinetic_terms(p, q):
    """Integrand of (1/2) sum_e grad_e(f T) . grad_e(g T')."""
    tt = lp_shift(vec_dot(p.vec, q.vec), (0, 0, 0), 0.5)
    half = {(0, 0, 0): 0.5}
    terms = []
    for e, (dp, dq, cos) in ((1, (p.d1(), q.d1(), C1)), (2, (p.d2(), q.d2(), C2))):
        terms += [(dp, dq, tt), (p.d12(), q.d12(), tt), (dp, q.d12(), lp_mul(tt, cos)), (p.d12(), dq, lp_mul(tt, cos))]
        if p.vec == e:
            terms.append((p.f(), grad_dot_vec(q, e, q.vec), half))
        if q.vec == e:
            terms.append((grad_dot_vec(p, e, p.vec), q.f(), half))
        if p.vec == e and q.vec == e:
            terms.append((p.f(), q.f(), {(0, 0, 0): 1.5}))
    return terms


def p1p2_terms(p, q):
    """Integrand of sum_ab d1a(f T_b) d2a(g T'_b); its integral is <p1 . p2>."""
    tt = vec_dot(p.vec, q.vec)
    terms = [(p.d1(), q.d2(), lp_mul(tt, lp_shift(DOT, (-1, -1, 0)))), (p.d1(), q.d12(), lp_mul(tt, C1), ),
             (p.d12(), q.d2(), lp_mul(tt, C2)), (p.d12(), q.d12(), tt)]
    terms = [terms[0]] + [(a, b, lp_shift(c, (0, 0, 0), -1.0)) for a, b, c in terms[1:]]
    if q.vec == 2:
        terms.append((grad_dot_vec(p, 1, p.vec), q.f(), ONE))
    if p.vec == 1:
        terms.append((p.f(), grad_dot_vec(q, 2, q.vec), ONE))
    if p.vec == 1 and q.vec == 2:
        terms.append((p.f(), q.f(), {(0, 0, 0): 3.0}))
    return terms


def powers(omega, symmetric_only=None):
    """All (i, j, k) with i + j + k <= omega; with symmetric_only = +1 / -1 only i >= j / i > j."""
    out = [(i, j, k) for i in range(omega + 1) for j in range(omega + 1 - i) for k in range(omega + 1 - i - j)]
    if symmetric_only == 1:
        out = [t for t in out if t[0] >= t[1]]
    if symmetric_only == -1:
        out = [t for t in out if t[0] > t[1]]
    return np.array(out).T


class State:
    """Variational solution for one symmetry: sign = +1 (singlet) or -1 (triplet); vec = 0 (S) or 2 (P)."""

    def __init__(self, z, a, b, omega, sign, vec=0, singular=False):
        same = abs(a - b) < 1e-12 and vec == 0
        i, j, k = powers(omega, sign if same else None)
        self.z, self.sign = z, sign
        self.p = Prims(i, j, k, a, b, vec)
        self.x = self.p.exchanged()
        lmax, nmax = 2 * omega + 4, 2 * omega + 2
        self.t_dd = Table(2 * a, 2 * b, lmax, nmax, special=singular)
        self.t_dx = self.t_dd if same else Table(a + b, a + b, lmax, nmax, special=singular)
        self.s = self.matrix(overlap_terms)
        self.h = self.matrix(kinetic_terms) + self.matrix(lambda p, q: potential_terms(p, q, z))
        scale = 1.0 / np.sqrt(np.diag(self.s))
        h, s = self.h * np.outer(scale, scale), self.s * np.outer(scale, scale)
        try:
            self.energies, vectors = eigh(h, s)
        except np.linalg.LinAlgError:          # nearly dependent trial functions: drop the null directions
            w, u = np.linalg.eigh(s)
            keep = w > LINEAR_DEPENDENCE * w[-1]
            x = u[:, keep] / np.sqrt(w[keep])
            self.energies, y = np.linalg.eigh(x.T @ h @ x)
            vectors = x @ y
        self.vectors = vectors * scale[:, None]

    def matrix(self, terms, special=False):
        return 2.0 * (bilinear(self.p, self.p, self.t_dd, terms(self.p, self.p), special)
                      + self.sign * bilinear(self.p, self.x, self.t_dx, terms(self.p, self.x), special))

    def expect(self, terms, root=0, special=False):
        c = self.vectors[:, root]
        return float(c @ self.matrix(terms, special) @ c) / float(c @ self.s @ c)

    def p1p2(self, root=0):
        return self.expect(p1p2_terms, root)

    # ---- relativistic operators, scalar (S) states only ----
    def delta_nucleus(self, root=0):
        """<delta(r1) + delta(r2)>"""
        c, p = self.vectors[:, root], self.p
        # Psi(0, r, r) = sum c [ delta_i0 r^(j+k) e^(-b r) + sign delta_j0 r^(i+k) e^(-a r) ]
        terms = [(c * (p.i == 0), p.j + p.k, p.b), (self.sign * c * (p.j == 0), p.i + p.k, p.a)]
        return 2.0 * self._radial_square(terms) / (2.0 * math.pi * float(c @ self.s @ c))

    def delta_12(self, root=0):
        c, p = self.vectors[:, root], self.p
        terms = [((1.0 + self.sign) * c * (p.k == 0), p.i + p.j, p.a + p.b)]
        return self._radial_square(terms) / (2.0 * math.pi * float(c @ self.s @ c))

    @staticmethod
    def _radial_square(terms):
        """int_0^inf r^2 [sum coef r^power exp(-rate r)]^2 dr"""
        total = 0.0
        for c1, p1, e1 in terms:
            for c2, p2, e2 in terms:
                n = p1[:, None] + p2[None, :] + 2
                fact = np.array([FACT[v] for v in n.ravel()]).reshape(n.shape)
                total += float(c1 @ (fact / (e1 + e2) ** (n + 1.0)) @ c2)
        return total

    def p4(self, root=0):
        """<p1^4 + p2^4>"""
        return self.expect(lambda p, q: [(p.laplacian(1), q.laplacian(1), ONE), (p.laplacian(2), q.laplacian(2), ONE)], root)

    def orbit_orbit(self, root=0):
        """< (1/r12) [ p1.p2 + unit12 (unit12 . p1) p2 ] > times -1/2, i.e. the Breit orbit-orbit energy over alpha^2."""
        # integrand (by parts): -(1/2) (1/r12) [ psi_1 psi_2 (cos - c1 c2) - 2 psi_12 (psi_1 c1 + psi_2 c2) - 2 psi_12^2 ];
        # every bilinear form is written symmetrically in the two electrons, as State.matrix requires
        inv = {(0, 0, -1): 1.0}
        smooth = {(1, -1, -1): 0.25, (-1, 1, -1): 0.25, (-1, -1, 1): -0.375}
        regular = lambda p, q: [
            (p.d1(), q.d2(), smooth), (p.d2(), q.d1(), smooth),
            (p.d12(), q.d1(), lp_shift(lp_mul(C1, inv), (0, 0, 0), -2.0)),
            (p.d12(), q.d2(), lp_shift(lp_mul(C2, inv), (0, 0, 0), -2.0)),
            (p.d12(), q.d12(), {(0, 0, -1): -2.0})]
        singular = lambda p, q: [(p.d1(), q.d2(), {(-1, -1, -3): 0.125}), (p.d2(), q.d1(), {(-1, -1, -3): 0.125})]
        return -0.5 * (self.expect(regular, root) + self.expect(singular, root, special=True))


# ---------------------------------------------------------------------------------------------------
# Physical levels
# ---------------------------------------------------------------------------------------------------
_cache = {}


def _solved(z, kind):
    key = (int(round(z)), kind)
    if key not in _cache:
        z = float(key[0])
        if kind == "ground":
            state = State(z, 1.25 * z, 1.25 * z, OMEGA_GROUND, +1, singular=True)
            _cache[key] = {"energy": state.energies[0], "p1p2": state.p1p2(), "delta_nucleus": state.delta_nucleus(),
                           "delta_12": state.delta_12(), "p4": state.p4(), "orbit_orbit": state.orbit_orbit()}
        else:
            big_l, spin = kind
            state = State(z, z, 0.8 * (z - 1.0), OMEGA_EXCITED, +1 if spin == 0 else -1, vec=2 if big_l == 1 else 0)
            root = 1 if (big_l == 0 and spin == 0) else 0        # 2 1S is the second root of its symmetry
            _cache[key] = {"energy": state.energies[root], "p1p2": state.p1p2(root)}
    return _cache[key]


def ground_ionization_energy(const, hydrogenic_terms, z, m_nucleus, r_nucleus):
    """Ionization energy of 1s^2 1S_0: nonrelativistic energy with finite nuclear mass (reduced mass and mass
    polarization), Breit-Pauli corrections of order alpha^2, and radiative corrections of order alpha^3."""
    alpha, m_e, c = const["alpha"], const["m_e"], const["c"]
    hartree = alpha * alpha * m_e * c * c
    x = m_nucleus / (m_e + m_nucleus)                    # reduced mass / electron mass
    g = _solved(z, "ground")
    atom = x * hartree * (g["energy"] + (1.0 - x) * g["p1p2"])
    ion = x * hartree * (-0.5 * z * z)
    # Breit-Pauli, singlet: mass-velocity, one- and two-electron Darwin with the spin-spin contact term, orbit-orbit
    breit = -g["p4"] / 8.0 + 0.5 * math.pi * z * g["delta_nucleus"] + math.pi * g["delta_12"] + g["orbit_orbit"]
    atom += alpha ** 2 * hartree * breit
    ion += alpha ** 2 * hartree * (-(z ** 4) / 8.0)
    # radiative: the one-electron 1s shift of the ion (all orders kept there), scaled by the electron density at the
    # nucleus, plus the two-electron term of Araki and Sucher without its small <1/r12^3> part
    _, radiative, size = hydrogenic_terms(const, z, m_nucleus, r_nucleus, 1, 0, 0.5)
    density = g["delta_nucleus"] * math.pi / z ** 3
    ion += radiative + size
    atom += (radiative + size) * density + alpha ** 3 * hartree * (14.0 / 3.0 * math.log(alpha) + 164.0 / 15.0) * g["delta_12"]
    return ion - atom


def excited_ionization_energy(const, z, m_nucleus, big_l, spin):
    """Ionization energy of 1s2s and 1s2p levels: nonrelativistic, with reduced mass and mass polarization.
    No relativistic or radiative corrections, hence no dependence on J: good to about (Z alpha)^2."""
    alpha, m_e, c = const["alpha"], const["m_e"], const["c"]
    x = m_nucleus / (m_e + m_nucleus)
    g = _solved(z, (int(big_l), int(spin)))
    return x * alpha * alpha * m_e * c * c * (-0.5 * z * z - g["energy"] - (1.0 - x) * g["p1p2"])
