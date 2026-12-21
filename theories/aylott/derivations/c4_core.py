"""c4_core: the C4-only mechanism, as exact arc integrals.  Shared by derivations 06-10 (not run by the theory).

Nothing here squares a coupling amplitude and nothing types a correlation formula.  Every probability is the
integral of a projected-displacement (Lambert) density over the arc of the circle on which a sign read-out
takes a given value.  The density is piecewise |cos|, so on each arc between breakpoints it is +-cos and its
integral is a difference of sines at the breakpoints: exact, and accurate in float32.

Angles.  A director (a headless direction, the analyser's axis) at angle theta is the point 2*theta of the
phase circle (the challenge's doubled angle).  In general a port is a phasor e in C^2 and its point on the
phase sphere is its Bloch (Hopf) vector; on the great circle of one experiment this is the doubled angle.

The medium (C2) is a sum of product patterns,  U(u_1..u_n) = sum_r w_r prod_k <u_k | x_rk>,  stored as
[(w_r, [x_r1, ..., x_rn])]: a string is its gradient F written as F = sum_r w_r x_r1 x_r2^T (two patterns);
the four-photon junction is two patterns.  Storage is linear in the number of legs.

The clamp-and-transport chain (C4 as run).  The analysers clamp the ends in some order.  An end clamped while
another end is still free reads the sign of its phase, which lies (Lambert-distributed) about one of the
medium's principal axes at that end, chosen with the axis's share (C5).  Its port then becomes a boundary
of the medium: the patterns' weights take the factor <e|x_rk> (the clamp contracts the coupling).  The last
end is driven by the coupling: its anchor is the direction of the generalised force dU/du_last at the
clamps, and it reads the sign of a phase Lambert-distributed about that anchor.  The order is averaged
uniformly over all orders (no end and no frame is preferred).  For two ends of a maximally coupled string
this is exactly the challenge's measure rho(phi) = (|cos(phi - 2a)| + |cos(phi - 2b)|)/8 (derivation 06).
"""
import itertools
import math

import numpy as np

PI = math.pi
H = np.array([1.0, 0.0], dtype=complex)
V = np.array([0.0, 1.0], dtype=complex)


def wrap(x):
    """Angle to (-pi, pi]."""
    y = math.fmod(x + PI, 2.0 * PI)
    if y <= 0.0:
        y += 2.0 * PI
    return y - PI


# ---- the one primitive: a Lambert half read by a sign -------------------------------------------------------

def lambert_mass(anchor, port, sign=+1, sin=math.sin):
    """Mass of the Lambert half anchored at `anchor` (density cos(phi - anchor)/2 on |phi - anchor| < pi/2)
    on the arc where sign * cos(phi - port) > 0.  Breakpoints anchor +- pi/2 and port +- pi/2; the integral of
    cos over the overlap arc [lo, hi] is sin(hi - anchor) - sin(lo - anchor)."""
    d = wrap(port - anchor + (0.0 if sign > 0 else PI))
    lo, hi = max(-PI / 2, d - PI / 2), min(PI / 2, d + PI / 2)
    return 0.5 * (sin(hi) - sin(lo)) if hi > lo else 0.0


def lambert_mass_dport(anchor, port, sign=+1, cos=math.cos):
    """d(lambert_mass)/d(port): the density at the breakpoint that moves with the port (Leibniz rule)."""
    d = wrap(port - anchor + (0.0 if sign > 0 else PI))
    if d >= 0.0:
        return -0.5 * cos(d - PI / 2)        # the lower end of the overlap moves
    return 0.5 * cos(d + PI / 2)             # the upper end moves


# ---- the challenge's measure, integrated by arcs (for checking that the chain is the same thing) ------------

def arc_integral(centres, readouts, n_terms_weight=None):
    """Integral over [0, 2pi) of  sum_k |cos(phi - c_k)| * prod_m sgn cos(phi - d_m)  (readouts: list of d_m),
    exactly: on each arc between consecutive breakpoints every sign is constant."""
    bps = sorted({wrap(c + s * PI / 2) % (2 * PI) for c in centres for s in (1, -1)} |
                 {wrap(d + s * PI / 2) % (2 * PI) for d in readouts for s in (1, -1)})
    bps = bps + [bps[0] + 2 * PI]
    total = 0.0
    for u, v in zip(bps[:-1], bps[1:]):
        if v - u <= 0.0:
            continue
        mid = 0.5 * (u + v)
        r = 1.0
        for d in readouts:
            r *= 1.0 if math.cos(mid - d) > 0 else -1.0
        for c in centres:
            s = 1.0 if math.cos(mid - c) > 0 else -1.0
            total += r * s * (math.sin(v - c) - math.sin(u - c))
    return total


def measure_joint(psi_a, psi_b, mirror=False):
    """{(A, B): P} under rho = (|cos(phi - psi_a)| + |cos(g phi - psi_b)|)/8, A = sgn cos(phi - psi_a),
    B = -sgn cos(g phi - psi_b), g = identity (Psi-) or the mirror phi -> -phi (Psi+).  Each joint probability
    is the measure of the set where the two signs take the values: (1 + A s_a)(1 + B s_b)/4 expanded into
    arc integrals of products of signs."""
    gb = -psi_b if mirror else psi_b                     # the mirror: g phi - psi_b = -(phi + psi_b) -> sign of cos(phi + psi_b)
    centres = [psi_a, gb]
    norm = arc_integral(centres, [])                     # = 8
    ea = arc_integral(centres, [psi_a]) / norm
    eb = -arc_integral(centres, [gb]) / norm
    eab = -arc_integral(centres, [psi_a, gb]) / norm
    return {(s, t): (1 + s * ea + t * eb + s * t * eab) / 4 for s in (1, -1) for t in (1, -1)}, norm


# ---- phasors and the phase sphere ---------------------------------------------------------------------------

def bloch(u):
    h, v = complex(u[0]), complex(u[1])
    n = abs(h) ** 2 + abs(v) ** 2
    return np.array([2 * (h.conjugate() * v).real, 2 * (h.conjugate() * v).imag, abs(h) ** 2 - abs(v) ** 2]) / n


def sphere_angle(u, e):
    """Angle on the phase sphere between the points of phasors u and e (the great circle through both is the
    circle on which the Lambert half about u is read by e: derivation 01(d) shows circle and sphere agree)."""
    a, b = bloch(u), bloch(e)
    return math.atan2(float(np.linalg.norm(np.cross(a, b))), float(a @ b))


def lambert_read(anchor_phasor, port_phasor):
    """Probability that an end whose phase is Lambert-distributed about `anchor` reads + on `port`."""
    return lambert_mass(0.0, sphere_angle(anchor_phasor, port_phasor), +1)


def director(theta):
    return np.array([math.cos(theta), math.sin(theta)], dtype=complex)


def ports_of(theta):
    """The two ports of an analyser at director angle theta: along (+1) and across (-1)."""
    return {+1: director(theta), -1: director(theta + PI / 2)}


# ---- media (C2) read off the state the eval names -----------------------------------------------------------

def string(F):
    """A string from its 2x2 gradient: its patterns are F's singular terms (principal axes at each end)."""
    U, s, Vh = np.linalg.svd(np.asarray(F, dtype=complex))
    return [(s[r], [U[:, r], Vh[r, :].conj()]) for r in range(2)]


R2 = 1 / math.sqrt(2.0)
PSI_MINUS = [(R2, [H, V]), (-R2, [V, H])]          # F = (H V^T - V H^T)/sqrt2: a quarter turn
PSI_PLUS = [(R2, [H, V]), (R2, [V, H])]            # a mirror


def stretched(a, b):
    n = math.hypot(a, b)
    return [(a / n, [H, H]), (b / n, [V, V])]


GHZ_HVVH = [(R2, [H, V, V, H]), (R2, [V, H, H, V])]


# ---- the clamp-and-transport chain --------------------------------------------------------------------------

def shares(patterns):
    w = np.array([abs(p[0]) ** 2 * np.prod([np.vdot(x, x).real for x in p[1]]) for p in patterns])
    return w / w.sum()


def chain(patterns, ports, order):
    """Joint law {signs: P} for one clamping order.  ports[k] = {+1: e, -1: e_perp} (phasors)."""
    n = len(ports)
    out = {}

    def step(j, pats, prob, signs):
        if prob == 0.0:
            return
        k = order[j]
        if j == n - 1:                                       # the driven end: anchor = dU/du_k at the clamps
            anchor = sum(w * xs[k] for w, xs in pats)
            for s in (1, -1):
                key = dict(signs)
                key[k] = s
                out[tuple(key[i] for i in range(n))] = out.get(tuple(key[i] for i in range(n)), 0.0) + \
                    prob * lambert_read(anchor, ports[k][s])
            return
        sh = shares(pats)                                    # C5: the end alone, on a principal axis
        for s in (1, -1):
            e = ports[k][s]
            p = sum(sh[r] * lambert_read(pats[r][1][k], e) for r in range(len(pats)))
            new = [(w * np.vdot(e, xs[k]), xs) for w, xs in pats]   # the clamp contracts the coupling
            step(j + 1, new, prob * p, signs + [(k, s)])

    step(0, patterns, 1.0, [])
    return out


def chain_joint(patterns, ports, orders=None):
    """C4: the chain averaged over every clamping order.  Also returns the largest spread between orders."""
    n = len(ports)
    orders = list(itertools.permutations(range(n))) if orders is None else orders
    joints = [chain(patterns, ports, o) for o in orders]
    keys = sorted(joints[0])
    mean = {k: sum(j[k] for j in joints) / len(joints) for k in keys}
    spread = max(abs(j[k] - mean[k]) for j in joints for k in keys)
    return mean, spread


def ends_alone(patterns, ports):
    """A1, a broken medium: the coupling is lost and each end is alone (C5 at each end, independently)."""
    n = len(ports)
    sh = shares(patterns)
    single = [{s: sum(sh[r] * lambert_read(patterns[r][1][k], ports[k][s]) for r in range(len(patterns)))
               for s in (1, -1)} for k in range(n)]
    return {signs: math.prod(single[k][signs[k]] for k in range(n)) for signs in itertools.product((1, -1), repeat=n)}


def product_mean(joint):
    return sum(math.prod(k) * p for k, p in joint.items())


# ---- the circle form for a maximally coupled string, vectorised, in any float type (Bend: F32) ---------------
# On the circle of one experiment the transport of a clamp mu through the string is an isometry:
#   psi_minus (quarter turn of the director): T(mu) = mu + pi;  psi_plus (mirror): T(mu) = pi - mu.

TRANSPORT = {"psi_minus": (lambda m, pi: m + pi, lambda m, pi: m - pi, 1.0),
             "psi_plus": (lambda m, pi: pi - m, lambda m, pi: pi - m, -1.0)}


def lm_vec(anchor, port, sign, dt=np.float64):
    """lambert_mass and its port-derivative, elementwise, computed in dtype dt throughout."""
    pi, half = dt(math.pi), dt(0.5)
    d = port - anchor + (dt(0) if sign > 0 else pi)
    d = np.mod(d + pi, dt(2) * pi) - pi
    lo, hi = np.maximum(-pi / dt(2), d - pi / dt(2)), np.minimum(pi / dt(2), d + pi / dt(2))
    m = np.where(hi > lo, half * (np.sin(hi) - np.sin(lo)), dt(0)).astype(dt)
    dm = np.where(d >= 0, -half * np.cos(d - pi / dt(2)), half * np.cos(d + pi / dt(2))).astype(dt)
    return m, dm


def string_circle(psi_a, psi_b, kind="psi_minus", dt=np.float64):
    """E = <A B> for a maximally coupled string and dE/dpsi_a, dE/dpsi_b: the chain over both clamping orders,
    each probability an exact arc integral, the derivatives by the moving-breakpoint rule."""
    T, Ti, slope = TRANSPORT[kind]
    pi = dt(math.pi)
    psi_a, psi_b = np.asarray(psi_a, dtype=dt), np.asarray(psi_b, dtype=dt)
    E = np.zeros(np.broadcast(psi_a, psi_b).shape, dtype=dt)
    dA, dB = E.copy(), E.copy()
    half = dt(0.5)
    for s in (1, -1):
        mu_a = psi_a + (dt(0) if s > 0 else pi)
        a0, da0 = lm_vec(dt(0), psi_a, s, dt)              # A alone: its two (arbitrary) principal axes, even shares
        a1, da1 = lm_vec(pi, psi_a, s, dt)
        pa, dpa = half * (a0 + a1), half * (da0 + da1)
        for t in (1, -1):
            mu_b = psi_b + (dt(0) if t > 0 else pi)
            b0, db0 = lm_vec(dt(0), psi_b, t, dt)
            b1, db1 = lm_vec(pi, psi_b, t, dt)
            pb, dpb = half * (b0 + b1), half * (db0 + db1)
            L1, dL1 = lm_vec(T(mu_a, pi), psi_b, t, dt)    # A first: B driven about T(mu_A)
            L2, dL2 = lm_vec(Ti(mu_b, pi), psi_a, s, dt)   # B first: A driven about T^-1(mu_B)
            st = dt(s * t) * half
            E = E + st * (pa * L1 + pb * L2)
            dA = dA + st * (dpa * L1 - pa * dL1 * dt(slope) + pb * dL2)
            dB = dB + st * (pa * dL1 + dpb * L2 - pb * dL2 * dt(slope))
    return E, dA, dB
