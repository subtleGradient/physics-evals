# medium: the medium (C1), its coupling patterns (C2), the clamp-and-transport chain (C4) and the end alone (C5).
#
# Nothing here squares a coupling amplitude and nothing types a correlation formula.  Every probability is the
# integral of a projected-displacement (Lambert) density over the arc on which a sign read-out takes its value:
# the density is piecewise +-cos, so each integral is a difference of sines at breakpoints (lm below), exact and
# accurate in F32.  derivations/C4_DESIGN.md is the specification; derivations/06-11 check it.
#
# Angles.  A director (the analyser's axis, headless) at angle theta is the point 2 theta of the phase circle.  A
# spin's analyser at alpha in spin space is a director at alpha/2.  In general an end's displacement is a phasor
# (h, v) on the basis (H, V), and its point on the phase sphere is its Bloch vector.
import Base
import ./par.bend as P

# Numbers
# -------

def pi() -> F32:
  F32.pi()

def quarter() -> F32:
  (F32.pi() / 2.0 : F32)

def neg(+x: F32) -> F32:
  (0.0 - x : F32)

# +1 or -1 for a result.
def sign(s: Bool) -> F32:
  Bool.pick(F32, s, 1.0, neg(1.0))

# The half-turn of the phase circle that turns a + read-out into a -.
def flip(s: Bool) -> F32:
  Bool.pick(F32, s, 0.0, F32.pi())

# An angle to [-pi, pi); one already there is kept as it is (no rounding).
def wrap(+x: F32) -> F32:
  +tau = (2.0 * pi() : F32)
  Bool.pick(F32, F32.is_ge(x, neg(pi())) && F32.is_lt(x, pi()), x,
    (F32.mod((F32.mod((x + pi() : F32), tau) + tau : F32), tau) - pi() : F32))

# The one primitive (C4 ii, i)
# ----------------------------

# Mass of the Lambert half about `anchor` (density cos(phi - anchor)/2 on |phi - anchor| < pi/2) on the arc where
# the end reads s, i.e. where sign(s) cos(phi - port) > 0.  The arc [lo, hi] lies between the breakpoints anchor +-
# pi/2 and port +- pi/2; the integral of the density over it is (sin hi - sin lo)/2, measured from the anchor.
def lm(+anchor: F32, +port: F32, s: Bool) -> F32:
  +h = quarter()
  +d = wrap((port - anchor + flip(s) : F32))
  +lo = F32.max(neg(h), (d - h : F32))
  +hi = F32.min(h, (d + h : F32))
  Bool.pick(F32, F32.is_gt(hi, lo), (0.5 * (F32.sin(hi) - F32.sin(lo)) : F32), 0.0)

# d lm / d port (Leibniz): the density at the breakpoint that moves with the port.
def dlm(+anchor: F32, +port: F32, s: Bool) -> F32:
  +h = quarter()
  +d = wrap((port - anchor + flip(s) : F32))
  Bool.pick(F32, F32.is_ge(d, 0.0), neg((0.5 * F32.cos((d - h : F32)) : F32)), (0.5 * F32.cos((d + h : F32)) : F32))

# Phasors (C1)
# ------------

type C is Data:
  C{re: F32, im: F32}

def C.re(a: C) -> F32:
  match a:
    case C{r, _}:
      r

def C.im(a: C) -> F32:
  match a:
    case C{_, i}:
      i

def C.real(x: F32) -> C:
  C{x, 0.0}

def C.add(a: C, b: C) -> C:
  match a b:
    case C{ar, ai} C{br, bi}:
      C{(ar + br : F32), (ai + bi : F32)}

def C.mul(a: C, b: C) -> C:
  match a b:
    case C{+ar, +ai} C{+br, +bi}:
      C{(ar * br - ai * bi : F32), (ar * bi + ai * br : F32)}

# conj(a) b
def C.cmul(a: C, b: C) -> C:
  match a b:
    case C{+ar, +ai} C{+br, +bi}:
      C{(ar * br + ai * bi : F32), (ar * bi - ai * br : F32)}

def C.abs2(a: C) -> F32:
  match a:
    case C{+r, +i}:
      (r * r + i * i : F32)

# The displacement of one end, on the basis (H, V).
type Ph is Data:
  Ph{h: C, v: C}

def H() -> Ph:
  Ph{C.real(1.0), C.real(0.0)}

def V() -> Ph:
  Ph{C.real(0.0), C.real(1.0)}

def Ph.zero() -> Ph:
  Ph{C.real(0.0), C.real(0.0)}

def Ph.add(a: Ph, b: Ph) -> Ph:
  match a b:
    case Ph{ah, av} Ph{bh, bv}:
      Ph{C.add(ah, bh), C.add(av, bv)}

def Ph.scale(+w: C, x: Ph) -> Ph:
  match x:
    case Ph{h, v}:
      Ph{C.mul(w, h), C.mul(w, v)}

# <e|x>
def Ph.dot(e: Ph, x: Ph) -> C:
  match e x:
    case Ph{eh, ev} Ph{xh, xv}:
      C.add(C.cmul(eh, xh), C.cmul(ev, xv))

def Ph.norm2(x: Ph) -> F32:
  match x:
    case Ph{h, v}:
      (C.abs2(h) + C.abs2(v) : F32)

# The same displacement seen in a mirror that keeps H and reverses V.
def Ph.mirror(x: Ph) -> Ph:
  match x:
    case Ph{h, v}:
      Ph{h, C.mul(C.real(neg(1.0)), v)}

# A real director at angle d from H, and the one across it.
def director(+d: F32) -> Ph:
  Ph{C.real(F32.cos(d)), C.real(F32.sin(d))}

# The phase sphere
# ----------------

type P3 is Data:
  P3{x: F32, y: F32, z: F32}

# The Bloch (Hopf) point of a phasor, not normalised: (2 Re h*v, 2 Im h*v, |h|^2 - |v|^2).
def bloch(u: Ph) -> P3:
  match u:
    case Ph{+h, +v}:
      +hv = C.cmul(h, v)
      P3{(2.0 * C.re(hv) : F32), (2.0 * C.im(hv) : F32), (C.abs2(h) - C.abs2(v) : F32)}

def P3.angle(a: P3, b: P3) -> F32:
  match a b:
    case P3{+ax, +ay, +az} P3{+bx, +by, +bz}:
      +cx = (ay * bz - az * by : F32)
      +cy = (az * bx - ax * bz : F32)
      +cz = (ax * by - ay * bx : F32)
      F32.atan2(F32.sqrt((cx * cx + cy * cy + cz * cz : F32)), (ax * bx + ay * by + az * bz : F32))

# The great-circle angle between the points of two phasors (scale-free, so phasors need not be normalised).
def sphere_angle(u: Ph, e: Ph) -> F32:
  P3.angle(bloch(u), bloch(e))

# The share of a Lambert half about the point of u that an end reads + on port e (lemma 01(d): on the great
# circle through both points, so one circle integral serves the sphere).
def read(u: Ph, e: Ph) -> F32:
  lm(0.0, sphere_angle(u, e), True{})

# Analysers (C1)
# --------------

# A clamp with two perpendicular ports: along (+1) and across (-1).
type Analyser is Data:
  Analyser{along: Ph, across: Ph}

def port(a: Analyser, s: Bool) -> Ph:
  match a s:
    case Analyser{along, _} True{}:
      along
    case Analyser{_, across} False{}:
      across

# The analyser turned a quarter turn of its director (half a turn of the phase circle): its ports swap.
def turn(a: Analyser) -> Analyser:
  match a:
    case Analyser{along, across}:
      Analyser{across, along}

# The analyser whose point on the phase circle is psi (a real director at psi/2).
def analyser(+psi: F32) -> Analyser:
  +d = (psi / 2.0 : F32)
  Analyser{director(d), director((d + quarter() : F32))}

# The port each end passes, given the results.
def choose(as: List<&2, Analyser>, ss: List<&2, Bool>) -> List<&2, Ph>:
  match as ss:
    case Con{a, at} Con{s, st}:
      port(a, s) <> choose(at, st)
    case _ _:
      []

# The analyser of end k turned (LAWS.bend: half_turn_*).
def turn.at(k: Nat, as: List<&2, Analyser>) -> List<&2, Analyser>:
  match k as:
    case _ Nil{}:
      []
    case 0n Con{a, t}:
      turn(a) <> t
    case 1n+p Con{a, t}:
      a <> turn.at(p, t)

# The result of end k flipped.
def flip.at(k: Nat, ss: List<&2, Bool>) -> List<&2, Bool>:
  match k ss:
    case _ Nil{}:
      []
    case 0n Con{s, t}:
      Bool.not(s) <> t
    case 1n+p Con{s, t}:
      s <> flip.at(p, t)

# Coupling patterns (C2)
# ----------------------

# One product pattern of the coupling energy: U = sum_r w_r prod_k <u_k | x_rk>.
type Pat is Data:
  Pat{w: C, xs: List<&2, Ph>}

def nth(k: Nat, xs: List<&2, Ph>) -> Ph:
  match k xs:
    case _ Nil{}:
      Ph.zero()
    case 0n Con{h, _}:
      h
    case 1n+p Con{_, t}:
      nth(p, t)

def mirror.at(k: Nat, xs: List<&2, Ph>) -> List<&2, Ph>:
  match k xs:
    case _ Nil{}:
      []
    case 0n Con{h, t}:
      Ph.mirror(h) <> t
    case 1n+p Con{h, t}:
      h <> mirror.at(p, t)

# The medium with end k seen in a mirror.
def mirror(+k: Nat, pats: List<&2, Pat>) -> List<&2, Pat>:
  match pats:
    case Nil{}:
      []
    case Con{Pat{w, xs}, t}:
      Pat{w, mirror.at(k, xs)} <> mirror(k, t)

# A string whose gradient is a quarter turn of the director: Psi-.
def psi_minus() -> List<&2, Pat>:
  [Pat{C.real(1.0), [H(), V()]}, Pat{C.real(neg(1.0)), [V(), H()]}]

# The same string with its second end in a mirror: Psi+ (LAWS.bend: psi_plus_is_a_mirror).
def psi_plus() -> List<&2, Pat>:
  mirror(1n, psi_minus())

# A string stretched by a along H and b along V: a|HH> + b|VV> (NIST).
def stretched(+a: F32, +b: F32) -> List<&2, Pat>:
  [Pat{C.real(a), [H(), H()]}, Pat{C.real(b), [V(), V()]}]

def legs.put(+l: Bool, p: List<&2, Ph> & List<&2, Ph>) -> List<&2, Ph> & List<&2, Ph>:
  match p:
    case (a, b):
      (Bool.pick(Ph, l, H(), V()) <> a, Bool.pick(Ph, l, V(), H()) <> b)

# A junction whose legs move together as the letters say (h: H, v: V), or all opposite, in phase.
def legs(letters: List<&2, Bool>) -> List<&2, Ph> & List<&2, Ph>:
  match letters:
    case Nil{}:
      ([], [])
    case Con{l, t}:
      legs.put(l, legs(t))

def junction.of(p: List<&2, Ph> & List<&2, Ph>) -> List<&2, Pat>:
  match p:
    case (a, b):
      [Pat{C.real(1.0), a}, Pat{C.real(1.0), b}]

def junction(letters: List<&2, Bool>) -> List<&2, Pat>:
  junction.of(legs(letters))

# The chain (C4 iii, C5)
# ----------------------

def weight.legs(xs: List<&2, Ph>) -> F32:
  match xs:
    case Nil{}:
      1.0
    case Con{h, t}:
      (Ph.norm2(h) * weight.legs(t) : F32)

def Pat.weight(p: Pat) -> F32:
  match p:
    case Pat{w, xs}:
      (C.abs2(w) * weight.legs(xs) : F32)

def total(pats: List<&2, Pat>) -> F32:
  match pats:
    case Nil{}:
      0.0
    case Con{p, t}:
      (Pat.weight(p) + total(t) : F32)

def Pat.xs(p: Pat) -> List<&2, Ph>:
  match p:
    case Pat{_, xs}:
      xs

def alone.go(pats: List<&2, Pat>, +k: Nat, +e: Ph) -> F32:
  match pats:
    case Nil{}:
      0.0
    case Con{+p, t}:
      (Pat.weight(p) * read(nth(k, Pat.xs(p)), e) + alone.go(t, k, e) : F32)

# C5: an end clamped while another is free lies on one of the medium's principal axes at that end (the legs of
# its patterns), Lambert about it, with the axis's share of the coupling energy as its odds.
def alone(+pats: List<&2, Pat>, +k: Nat, +e: Ph) -> F32:
  (alone.go(pats, k, e) / total(pats) : F32)

# The clamp at port e of end k becomes a boundary of the medium: each pattern takes the factor <e|x_rk>.
def clamp(pats: List<&2, Pat>, +k: Nat, +e: Ph) -> List<&2, Pat>:
  match pats:
    case Nil{}:
      []
    case Con{Pat{w, +xs}, t}:
      Pat{C.mul(w, Ph.dot(e, nth(k, xs))), xs} <> clamp(t, k, e)

# The generalised force dU/du_k at the clamps: the anchor of the last, driven end.
def force(pats: List<&2, Pat>, +k: Nat) -> Ph:
  match pats:
    case Nil{}:
      Ph.zero()
    case Con{Pat{w, xs}, t}:
      Ph.add(Ph.scale(w, nth(k, xs)), force(t, k))

# The probability that the ends pass the ports es when they are clamped in this order: each end but the last is
# alone (C5) and then clamped; the last is driven about the force of the clamps (C4 iii).
def chain(order: List<&2, Nat>, +pats: List<&2, Pat>, +es: List<&2, Ph>) -> F32:
  match order:
    case Nil{}:
      1.0
    case Con{k, Nil{}}:
      read(force(pats, k), nth(k, es))
    case Con{+k, rest}:
      (alone(pats, k, nth(k, es)) * chain(rest, clamp(pats, k, nth(k, es)), es) : F32)

# Orders of clamping
# ------------------

def range.go(n: Nat, +k: Nat) -> List<&2, Nat>:
  match n:
    case 0n:
      []
    case 1n+p:
      k <> range.go(p, 1n+k)

def range(n: Nat) -> List<&2, Nat>:
  range.go(n, 0n)

def conses(+h: Nat, yss: List<&2, List<&2, Nat>>) -> List<&2, List<&2, Nat>>:
  match yss:
    case Nil{}:
      []
    case Con{ys, t}:
      (h <> ys) <> conses(h, t)

def inserts(+x: Nat, ys: List<&2, Nat>) -> List<&2, List<&2, Nat>>:
  match ys:
    case Nil{}:
      [[x]]
    case Con{+h, +t}:
      (x <> h <> t) <> conses(h, inserts(x, t))

def inserts.all(+x: Nat, yss: List<&2, List<&2, Nat>>) -> List<&2, List<&2, Nat>>:
  match yss:
    case Nil{}:
      []
    case Con{ys, t}:
      List.append(&2, List<&2, Nat>, inserts(x, ys), inserts.all(x, t))

def perms(xs: List<&2, Nat>) -> List<&2, List<&2, Nat>>:
  match xs:
    case Nil{}:
      [[]]
    case Con{+h, t}:
      inserts.all(h, perms(t))

# Every order of clamping n ends, each once (C4 iv: no end and no frame is preferred).
def orders(n: Nat) -> List<&2, List<&2, Nat>>:
  perms(range(n))

# The medium and the ports its ends pass.
type Med is Data:
  Med{pats: List<&2, Pat>, es: List<&2, Ph>}

def chain.of(+m: Med, +order: List<&2, Nat>) -> F32:
  match m:
    case Med{pats, es}:
      chain(order, pats, es)

def count(xs: List<&2, List<&2, Nat>>) -> F32:
  F32.from_nat(List.length(&2, List<&2, Nat>, xs))

# C4 (iv): the chain averaged uniformly over every order of clamping, the orders in parallel.
def joint(+pats: List<&2, Pat>, +es: List<&2, Ph>) -> F32:
  +os = orders(List.length(&2, Ph, es))
  (P.sum(~List<&2, Nat>, ~Med, ~chain.of, 2n, os, Med{pats, es}) / count(os) : F32)

def ends_alone.go(ks: List<&2, Nat>, +pats: List<&2, Pat>, +es: List<&2, Ph>) -> F32:
  match ks:
    case Nil{}:
      1.0
    case Con{+k, t}:
      (alone(pats, k, nth(k, es)) * ends_alone.go(t, pats, es) : F32)

# A1: a broken medium is its ends alone, each on its own C5 law, independently.
def ends_alone(+pats: List<&2, Pat>, +es: List<&2, Ph>) -> F32:
  ends_alone.go(range(List.length(&2, Ph, es)), pats, es)

# Results
# -------

def results.cons(+s: Bool, rss: List<&2, List<&2, Bool>>) -> List<&2, List<&2, Bool>>:
  match rss:
    case Nil{}:
      []
    case Con{rs, t}:
      (s <> rs) <> results.cons(s, t)

# Every list of n results.
def results(n: Nat) -> List<&2, List<&2, Bool>>:
  match n:
    case 0n:
      [[]]
    case 1n+p:
      +rs = results(p)
      List.append(&2, List<&2, Bool>, results.cons(True{}, rs), results.cons(False{}, rs))

# The product of the results, +-1.
def product(ss: List<&2, Bool>) -> F32:
  match ss:
    case Nil{}:
      1.0
    case Con{s, t}:
      (sign(s) * product(t) : F32)

type Setup is Data:
  Setup{pats: List<&2, Pat>, as: List<&2, Analyser>}

def product.term(+u: Setup, +ss: List<&2, Bool>) -> F32:
  match u:
    case Setup{pats, as}:
      (product(ss) * joint(pats, choose(as, ss)) : F32)

# <the product of the n results> of an intact medium, the result lists in parallel.
def product_mean(+pats: List<&2, Pat>, +as: List<&2, Analyser>) -> F32:
  P.sum(~List<&2, Bool>, ~Setup, ~product.term, 2n, results(List.length(&2, Analyser, as)), Setup{pats, as})

# The circle form of a maximally coupled string (C4 on its meridian, with derivatives)
# -------------------------------------------------------------------------------------
#
# On the meridian of one experiment the transport of a clamp at the point mu through the string is an isometry:
# the Psi- quarter turn carries mu to mu + pi; Psi+ is the same string with its second end in a mirror (mu -> -mu).
# Both orders of clamping are run; each probability is lm, each derivative dlm times the velocity of the moving
# breakpoint (the transport's slope, +-1).  LAWS.bend and PROOF.bend check it against the chain above.

type Twist is Data:
  Turn{}
  Mirror{}

# The mirror on the second end's meridian.
def reflect(+m: F32) -> F32:
  neg(m)

# The quarter turn carries the point mu to mu + pi, both ways round.
def turn.carry(+m: F32) -> F32:
  (m + pi() : F32)

def turn.carry_back(+m: F32) -> F32:
  (m - pi() : F32)

# The anchor of the second end when the first is clamped at mu.
def carry(t: Twist, +m: F32) -> F32:
  match t:
    case Turn{}:
      turn.carry(m)
    case Mirror{}:
      reflect(turn.carry(m))

# The anchor of the first end when the second is clamped at mu.
def carry_back(t: Twist, +m: F32) -> F32:
  match t:
    case Turn{}:
      turn.carry_back(m)
    case Mirror{}:
      turn.carry_back(reflect(m))

# d carry / d mu: +1 for the turn, and the mirror reverses it.
def slope(t: Twist) -> F32:
  match t:
    case Turn{}:
      1.0
    case Mirror{}:
      neg(1.0)

def twist.medium(t: Twist) -> List<&2, Pat>:
  match t:
    case Turn{}:
      psi_minus()
    case Mirror{}:
      psi_plus()

# <A B> and its derivatives in the two phase points.
type E3 is Data:
  E3{e: F32, da: F32, db: F32}

def E3.add(a: E3, b: E3) -> E3:
  match a b:
    case E3{ae, aa, ab} E3{be, ba, bb}:
      E3{(ae + be : F32), (aa + ba : F32), (ab + bb : F32)}

def E3.e(a: E3) -> F32:
  match a:
    case E3{e, _, _}:
      e

def E3.da(a: E3) -> F32:
  match a:
    case E3{_, d, _}:
      d

def E3.db(a: E3) -> F32:
  match a:
    case E3{_, _, d}:
      d

# An end alone on a maximally coupled string: its two principal axes (the points 0 and pi) with even shares.
def alone.circle(+psi: F32, +s: Bool) -> F32:
  (0.5 * (lm(0.0, psi, s) + lm(pi(), psi, s)) : F32)

def alone.circle.d(+psi: F32, +s: Bool) -> F32:
  (0.5 * (dlm(0.0, psi, s) + dlm(pi(), psi, s)) : F32)

# The results (s, u) of both orders of clamping, weighted by s u / 2.
def circle.term(+t: Twist, +a: F32, +b: F32, +s: Bool, +u: Bool) -> E3:
  +k = (0.5 * sign(s) * sign(u) : F32)
  +sl = slope(t)
  +pa = alone.circle(a, s)
  +dpa = alone.circle.d(a, s)
  +pb = alone.circle(b, u)
  +dpb = alone.circle.d(b, u)
  +l1 = lm(carry(t, (a + flip(s) : F32)), b, u)
  +dl1 = dlm(carry(t, (a + flip(s) : F32)), b, u)
  +l2 = lm(carry_back(t, (b + flip(u) : F32)), a, s)
  +dl2 = dlm(carry_back(t, (b + flip(u) : F32)), a, s)
  E3{(k * (pa * l1 + pb * l2) : F32),
     (k * (dpa * l1 - pa * dl1 * sl + pb * dl2) : F32),
     (k * (pa * dl1 + dpb * l2 - pb * dl2 * sl) : F32)}

# <A B> for a maximally coupled string with its ends' analysers at the phase points a and b.
def string(+t: Twist, +a: F32, +b: F32) -> E3:
  E3.add(E3.add(circle.term(t, a, b, True{}, True{}), circle.term(t, a, b, True{}, False{})),
         E3.add(circle.term(t, a, b, False{}, True{}), circle.term(t, a, b, False{}, False{})))
