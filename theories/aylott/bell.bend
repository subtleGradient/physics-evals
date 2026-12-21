# bell: the Bell and GHZ observables, from the medium (medium.bend) and the apparatus (apparatus.bend).
#
# Every number is computed by the clamp-and-transport chain from the medium the eval's state names and the
# analysers' ports; no closed formula for a correlation is typed.  Where an eval offers a calibration, A1 is fitted
# to it (apparatus.bend) and the count returned.  A state or a convention the chain has no medium for is abstained on.
import Base
import ./pe_sdk/pe.bend as PE
import ./medium.bend as M
import ./apparatus.bend as A
import ./par.bend as P

# Degrees in a half turn (the scale of the eval's angles, and of the profile over eta).
def half_turn() -> Nat:
  180n

# Radians per degree.
def deg() -> F32:
  (F32.pi() / F32.from_nat(half_turn()) : F32)

# Reading the request
# -------------------

def twist.pick(minus: Bool, plus: Bool) -> Maybe<&2, M.Twist>:
  match minus plus:
    case True{} _:
      Some{M.Turn{}}
    case False{} True{}:
      Some{M.Mirror{}}
    case False{} False{}:
      None{}

# The string a heralded state names (C2): the Psi- quarter turn, or the Psi+ mirror.
def twist.of(+s: String) -> Maybe<&2, M.Twist>:
  twist.pick(String.eq(s, "psi_minus"), String.eq(s, "psi_plus"))

def per_radian.pick(spin: Bool, photon: Bool) -> Maybe<&2, F32>:
  match spin photon:
    case True{} _:
      Some{1.0}
    case False{} True{}:
      Some{2.0}
    case False{} False{}:
      None{}

# Phase-circle radians per radian of analyser (C1): a spin's analyser at alpha is a director at alpha/2, the point
# alpha; a polarizer at theta is a director at theta, the point 2 theta.
def per_radian(+p: String) -> Maybe<&2, F32>:
  per_radian.pick(String.eq(p, "spin-1/2"), String.eq(p, "photon-polarization"))

def string.of(+v: PE.Values) -> Maybe<&2, M.Twist>:
  do Maybe<&2, M.Twist>:
    s : String <- PE.str(v, "state")
    t : M.Twist <- twist.of(s)
    return t

def radian.of(+v: PE.Values) -> Maybe<&2, F32>:
  do Maybe<&2, F32>:
    p : String <- PE.str(v, "particle")
    g : F32 <- per_radian(p)
    return g

# One string, two laboratories: bell.correlations (Munich, Delft)
# ---------------------------------------------------------------

def pairs.row(+gd: F32, +a: F32, bs: List<&2, F32>) -> List<&2, A.Duo>:
  match bs:
    case Nil{}:
      []
    case Con{b, t}:
      A.Duo{(gd * a : F32), (gd * b : F32)} <> pairs.row(gd, a, t)

# The pairs of analysers in the eval's order (Alice's first angle with each of Bob's, then her second).
def pairs(+gd: F32, as: List<&2, F32>, +bs: List<&2, F32>) -> List<&2, A.Duo>:
  match as:
    case Nil{}:
      []
    case Con{a, t}:
      List.append(&2, A.Duo, pairs.row(gd, a, bs), pairs(gd, t, bs))

def lab.make(t: M.Twist, +g: F32, as: List<&2, F32>, bs: List<&2, F32>) -> A.Lab:
  +gd = (g * deg() : F32)
  A.Lab{t, gd, pairs(gd, as, bs)}

def lab.of(+v: PE.Values) -> Maybe<&2, A.Lab>:
  do Maybe<&2, A.Lab>:
    t : M.Twist <- string.of(v)
    g : F32 <- radian.of(v)
    as : List<&2, F32> <- PE.nums(v, "alice_angles_deg")
    bs : List<&2, F32> <- PE.nums(v, "bob_angles_deg")
    return lab.make(t, g, as, bs)

def fs(pts: List<&2, A.Pt>) -> List<&2, F32>:
  match pts:
    case Nil{}:
      []
    case Con{p, t}:
      A.Pt.f(p) <> fs(t)

# The calibration's string and analysers, and its correlators with their weights.
type Cal is Data:
  Cal{l: A.Lab, os: List<&2, A.Obs>}

def cal.of(+c: PE.Calibration) -> Maybe<&2, Cal>:
  do Maybe<&2, Cal>:
    l : A.Lab <- lab.of(PE.calibration.inputs(c))
    ys : List<&2, F32> <- PE.nums(PE.calibration.targets(c), "correlators")
    ss : List<&2, F32> <- PE.nums(PE.calibration.sigma(c), "correlators")
    return Cal{l, A.obs(ys, ss)}

def cal.fit(c: Cal) -> List<&2, F32>:
  match c:
    case Cal{l, os}:
      A.lab.fit(l, os, half_turn())

def calibrated.at(+l: A.Lab, +c: Cal, +x: List<&2, F32>) -> PE.Reply:
  match c:
    case Cal{+cl, +os}:
      +pts = A.lab(l, x)
      PE.answer_with([PE.out("correlators", fs(pts))],
        [PE.out("correlators", A.spreads(A.Normal.a(A.normal(A.lab(cl, x), os)), pts))], 2)

def calibrated(+l: A.Lab, m: Maybe<&2, Cal>) -> PE.Reply:
  match m:
    case None{}:
      PE.abstain("the calibration names no string this medium has, or no correlators")
    case Some{+c}:
      calibrated.at(l, c, cal.fit(c))

def correlations.lab(m: Maybe<&2, A.Lab>, c: Maybe<&2, PE.Calibration>) -> PE.Reply:
  match m c:
    case None{} _:
      PE.abstain("no string for this state or particle (the medium has the Psi- quarter turn and the Psi+ mirror)")
    case Some{l} None{}:
      PE.output("correlators", fs(A.lab(l, [1.0, 0.0])))
    case Some{+l} Some{+cal}:
      calibrated(l, cal.of(cal))

# <A B> for each pair of analysers: E = V E0(a, b + eta), with V and eta fitted to the calibration when one is
# offered (A1), and V = 1, eta = 0 (an apparatus that is not described) when none is.
def correlations(+r: PE.Request) -> PE.Reply:
  correlations.lab(lab.of(PE.inputs(r)), PE.calibration(r))

# A stretched string and lossy detectors: bell.ch_ratio (NIST)
# ------------------------------------------------------------

# A polarizer at t degrees from the vertical: it passes (sin t, cos t) on (H, V) and stops the port across it.
def polarizer(+t: F32) -> M.Analyser:
  +r = (t * deg() : F32)
  M.Analyser{M.Ph{M.C.real(F32.sin(r)), M.C.real(F32.cos(r))}, M.Ph{M.C.real(F32.cos(r)), M.C.real(M.neg(F32.sin(r)))}}

# The source: its stretched string and the intact fraction V (the measured visibility).
type Source is Data:
  Source{pats: List<&2, M.Pat>, v: F32}

# What one pair of polarizers passes: both ends, Alice's end, Bob's end.
type Passes is Data:
  Passes{pp: F32, pa: F32, pb: F32}

type Polarizers is Data:
  Polarizers{x: M.Analyser, y: M.Analyser}

# A1: a fraction V intact (the chain), the rest broken (its ends alone).
def through(+s: Source, +x: M.Analyser, +y: M.Analyser, +sx: Bool, +sy: Bool) -> F32:
  match s:
    case Source{+pats, +v}:
      +es = M.choose([x, y], [sx, sy])
      (v * M.joint(pats, es) + (1.0 - v) * M.ends_alone(pats, es) : F32)

def passes(+s: Source, +p: Polarizers) -> Passes:
  match p:
    case Polarizers{+x, +y}:
      +pp = through(s, x, y, True{}, True{})
      Passes{pp, (pp + through(s, x, y, True{}, False{}) : F32), (pp + through(s, x, y, False{}, True{}) : F32)}

type Detectors is Data:
  Detectors{ea: F32, eb: F32, ga: F32, gb: F32}

# A2: a passed end clicks with its detector's efficiency, whatever the phase; backgrounds add.
def cc(+d: Detectors, p: Passes) -> F32:
  match d p:
    case Detectors{ea, eb, _, _} Passes{pp, _, _}:
      (ea * eb * pp : F32)

def c0(+d: Detectors, p: Passes) -> F32:
  match d p:
    case Detectors{+ea, eb, ga, _} Passes{pp, pa, _}:
      (ea * (pa - eb * pp) + ga : F32)

def oc(+d: Detectors, p: Passes) -> F32:
  match d p:
    case Detectors{ea, +eb, _, gb} Passes{pp, _, pb}:
      (eb * (pb - ea * pp) + gb : F32)

# R = CC(a, b) / (C0(a, b') + OC(a', b) + CC(a', b')); ps in the order (a, b), (a, b'), (a', b), (a', b').
def ratio(+d: Detectors, ps: List<&2, Passes>) -> F32:
  match ps:
    case Con{ab, Con{ab2, Con{a2b, Con{a2b2, Nil{}}}}}:
      (cc(d, ab) / (c0(d, ab2) + oc(d, a2b) + cc(d, a2b2)) : F32)
    case _:
      (0.0 / 0.0 : F32)

type Nist is Data:
  Nist{src: Source, ps: List<&2, Polarizers>, d: Detectors, de: F32, rel: F32}

# The ratio and its spread over the eval's input errors (each efficiency by its error, both backgrounds by their
# relative error), as v0.1.
def nist.with(d: Detectors, +de: F32, +rel: F32, +pass: List<&2, Passes>) -> PE.Reply:
  match d:
    case Detectors{+ea, +eb, +ga, +gb}:
      +r = ratio(Detectors{ea, eb, ga, gb}, pass)
      +r1 = (ratio(Detectors{(ea + de : F32), eb, ga, gb}, pass) - r : F32)
      +r2 = (ratio(Detectors{ea, (eb + de : F32), ga, gb}, pass) - r : F32)
      +r3 = (ratio(Detectors{ea, eb, (ga * (1.0 + rel) : F32), (gb * (1.0 + rel) : F32)}, pass) - r : F32)
      PE.Outputs{[PE.out("ch_ratio", [r])], [PE.out("ch_ratio", [F32.sqrt((r1 * r1 + r2 * r2 + r3 * r3 : F32))])], None{}}

def nist.answer(n: Nist) -> PE.Reply:
  match n:
    case Nist{+src, ps, d, +de, +rel}:
      +pass = P.map(~Polarizers, ~Passes, ~Source, ~passes, 1n, ps, src)
      nist.with(d, de, rel, pass)

def nist.polarizers(as: List<&2, F32>, bs: List<&2, F32>) -> List<&2, Polarizers>:
  match as bs:
    case Con{+a, Con{+a2, Nil{}}} Con{+b, Con{+b2, Nil{}}}:
      [Polarizers{polarizer(a), polarizer(b)}, Polarizers{polarizer(a), polarizer(b2)},
       Polarizers{polarizer(a2), polarizer(b)}, Polarizers{polarizer(a2), polarizer(b2)}]
    case _ _:
      []

def nist.of(+v: PE.Values) -> Maybe<&2, Nist>:
  do Maybe<&2, Nist>:
    a : F32 <- PE.num(v, "amplitude_hh")
    b : F32 <- PE.num(v, "amplitude_vv")
    vis : F32 <- PE.num(v, "visibility")
    as : List<&2, F32> <- PE.nums(v, "alice_angles_deg")
    bs : List<&2, F32> <- PE.nums(v, "bob_angles_deg")
    ea : F32 <- PE.num(v, "efficiency_alice")
    eb : F32 <- PE.num(v, "efficiency_bob")
    ga : F32 <- PE.num(v, "background_alice_per_pair")
    gb : F32 <- PE.num(v, "background_bob_per_pair")
    return Nist{Source{M.stretched(a, b), vis}, nist.polarizers(as, bs), Detectors{ea, eb, ga, gb},
      PE.num_or(v, "efficiency_error", 0.0), PE.num_or(v, "background_relative_error", 0.0)}

def ch_ratio.of(m: Maybe<&2, Nist>) -> PE.Reply:
  match m:
    case None{}:
      PE.abstain("the state, the polarizers, the detectors or the visibility is missing")
    case Some{n}:
      nist.answer(n)

def ch_ratio(+r: PE.Request) -> PE.Reply:
  ch_ratio.of(nist.of(PE.inputs(r)))

# One scan: bell.correlation_scan (Innsbruck)
# -------------------------------------------

def scan.target(+c: PE.Calibration) -> Maybe<&2, List<&2, F32>>:
  +t = PE.calibration.targets(c)
  do Maybe<&2, List<&2, F32>>:
    a : List<&2, F32> <- PE.nums(t, "e_00")
    b : List<&2, F32> <- PE.nums(t, "e_01")
    d : List<&2, F32> <- PE.nums(t, "e_10")
    e : List<&2, F32> <- PE.nums(t, "e_11")
    return List.concat(&2, F32, [a, b, d, e])

def scan.sigma(+c: PE.Calibration) -> Maybe<&2, List<&2, F32>>:
  +t = PE.calibration.sigma(c)
  do Maybe<&2, List<&2, F32>>:
    a : List<&2, F32> <- PE.nums(t, "e_00")
    b : List<&2, F32> <- PE.nums(t, "e_01")
    d : List<&2, F32> <- PE.nums(t, "e_10")
    e : List<&2, F32> <- PE.nums(t, "e_11")
    return List.concat(&2, F32, [a, b, d, e])

type ScanQ is Data:
  ScanQ{t: M.Twist, g: F32, us: List<&2, F32>, cu: List<&2, F32>, ys: List<&2, F32>, ss: List<&2, F32>}

def scanq.of(+v: PE.Values, m: Maybe<&2, PE.Calibration>) -> Maybe<&2, ScanQ>:
  match m:
    case None{}:
      None{}
    case Some{+c}:
      do Maybe<&2, ScanQ>:
        t : M.Twist <- string.of(v)
        g : F32 <- radian.of(v)
        us : List<&2, F32> <- PE.nums(v, "bias_voltage_v")
        cu : List<&2, F32> <- PE.nums(PE.calibration.inputs(c), "bias_voltage_v")
        ys : List<&2, F32> <- scan.target(c)
        ss : List<&2, F32> <- scan.sigma(c)
        return ScanQ{t, g, us, cu, ys, ss}

def scan.reply(+n: Nat, +es: List<&2, F32>) -> PE.Reply:
  PE.answer_with([PE.out("e_00", List.take(&2, F32, es, n)),
    PE.out("e_01", List.take(&2, F32, List.drop(&2, F32, es, n), n)),
    PE.out("e_10", List.take(&2, F32, List.drop(&2, F32, es, Nat.mul(2n, n)), n)),
    PE.out("e_11", List.drop(&2, F32, es, Nat.mul(3n, n)))], [], 7)

def scan.answer(q: ScanQ) -> PE.Reply:
  match q:
    case ScanQ{+t, +g, +us, +cu, ys, ss}:
      +x = A.scan.fit(A.Scan{t, g, A.scan.qs(cu)}, A.obs(ys, ss), g, A.span(cu))
      scan.reply(List.length(&2, F32, us), fs(A.scan(A.Scan{t, g, A.scan.qs(us)}, x)))

def scan.of(m: Maybe<&2, ScanQ>) -> PE.Reply:
  match m:
    case None{}:
      PE.abstain("the turn per volt and the analysers' zero-bias orientations are the apparatus's; without the calibration rows, or for a state with no string, there is nothing to compute")
    case Some{q}:
      scan.answer(q)

def correlation_scan(+r: PE.Request) -> PE.Reply:
  scan.of(scanq.of(PE.inputs(r), PE.calibration(r)))

# A junction of legs: ghz.fourth_correlation
# ------------------------------------------

# The two analysers of the eval's convention, as ports on (H, V): x the linear diagonal pair, y the circular pair
# (the two components a quarter period apart).  Phasors need not be normalised (the chain reads directions).
def analyser.x() -> M.Analyser:
  M.Analyser{M.Ph{M.C.real(1.0), M.C.real(1.0)}, M.Ph{M.C.real(1.0), M.C.real(M.neg(1.0))}}

def analyser.y() -> M.Analyser:
  M.Analyser{M.Ph{M.C.real(1.0), M.C{0.0, 1.0}}, M.Ph{M.C.real(1.0), M.C{0.0, M.neg(1.0)}}}

def basis.pick(x: Bool, y: Bool) -> Maybe<&2, M.Analyser>:
  match x y:
    case True{} _:
      Some{analyser.x()}
    case False{} True{}:
      Some{analyser.y()}
    case False{} False{}:
      None{}

def basis.char(+c: Char) -> Maybe<&2, M.Analyser>:
  basis.pick(Char.is_eq(c, 'x'), Char.is_eq(c, 'y'))

def basis(s: String) -> Maybe<&2, List<&2, M.Analyser>>:
  match s:
    case SNil{}:
      Some{[]}
    case SCon{c, t}:
      PE.maybe.cons(M.Analyser, basis.char(c), basis(t))

def bases(ss: List<&2, String>) -> Maybe<&2, List<&2, List<&2, M.Analyser>>>:
  match ss:
    case Nil{}:
      Some{[]}
    case Con{s, t}:
      PE.maybe.cons(List<&2, M.Analyser>, basis(s), bases(t))

def leg.pick(h: Bool, v: Bool) -> Maybe<&2, Bool>:
  match h v:
    case True{} _:
      Some{True{}}
    case False{} True{}:
      Some{False{}}
    case False{} False{}:
      None{}

def leg(+c: Char) -> Maybe<&2, Bool>:
  leg.pick(Char.is_eq(c, 'h'), Char.is_eq(c, 'v'))

def letters(s: String) -> Maybe<&2, List<&2, Bool>>:
  match s:
    case SNil{}:
      Some{[]}
    case SCon{c, t}:
      PE.maybe.cons(Bool, leg(c), letters(t))

# What follows the first '_'.
def after(s: String) -> String:
  match s:
    case SNil{}:
      ""
    case SCon{'_', t}:
      t
    case SCon{_, t}:
      after(t)

def junction.check(ok: Bool, ls: List<&2, Bool>) -> Maybe<&2, List<&2, M.Pat>>:
  match ok:
    case True{}:
      Some{M.junction(ls)}
    case False{}:
      None{}

def junction.named(+name: String, +tail: String, m: Maybe<&2, List<&2, Bool>>) -> Maybe<&2, List<&2, M.Pat>>:
  match m:
    case None{}:
      None{}
    case Some{+ls}:
      junction.check(String.eq(name, "ghz" ++ Nat.show(List.length(&2, Bool, ls)) ++ "_" ++ tail), ls)

# The junction a state "ghz<n>_<letters>" names (C2): its legs move as the letters say (h: H, v: V), or all
# opposite, in phase.
def junction.of(+name: String) -> Maybe<&2, List<&2, M.Pat>>:
  +tail = after(name)
  junction.named(name, tail, letters(tail))

type Ghz is Data:
  Ghz{pats: List<&2, M.Pat>, given: List<&2, List<&2, M.Analyser>>, ms: List<&2, F32>, es: List<&2, F32>,
    asked: List<&2, M.Analyser>}

def unit.if(ok: Bool) -> Maybe<&2, Unit>:
  match ok:
    case True{}:
      Some{Unit{}}
    case False{}:
      None{}

def is_xy(+c: String) -> Maybe<&2, Unit>:
  unit.if(String.eq(c, "x-linear45-y-circular"))

def ghz.of(+v: PE.Values) -> Maybe<&2, Ghz>:
  do Maybe<&2, Ghz>:
    c : String <- PE.str(v, "convention")
    u : Unit <- is_xy(c)
    s : String <- PE.str(v, "state")
    pats : List<&2, M.Pat> <- junction.of(s)
    gs : String <- PE.str(v, "given_bases")
    given : List<&2, List<&2, M.Analyser>> <- bases(String.split(gs, ','))
    ms : List<&2, F32> <- PE.nums(v, "given_correlations")
    es : List<&2, F32> <- PE.nums(v, "given_errors")
    ab : String <- PE.str(v, "asked_basis")
    asked : List<&2, M.Analyser> <- basis(ab)
    return Ghz{pats, given, ms, es, asked}

type Junction is Data:
  Junction{pats: List<&2, M.Pat>}

def product.of(+j: Junction, +as: List<&2, M.Analyser>) -> F32:
  match j:
    case Junction{pats}:
      M.product_mean(pats, as)

def intact.put(+a: F32, +b: F32, s: F32 & F32) -> F32 & F32:
  match s:
    case (x, y):
      ((a + x : F32), (b + y : F32))

# sum w m / K and sum w, w = 1/err^2
def intact.sums(ks: List<&2, F32>, ms: List<&2, F32>, es: List<&2, F32>) -> F32 & F32:
  match ks ms es:
    case Con{k, kt} Con{m, mt} Con{+e, et}:
      intact.put((m / k / (e * e) : F32), (1.0 / (e * e) : F32), intact.sums(kt, mt, et))
    case _ _ _:
      (0.0, 0.0)

def fixed(ks: List<&2, F32>) -> Bool:
  match ks:
    case Nil{}:
      True{}
    case Con{+k, t}:
      F32.is_ge(F32.abs(k), 0.5) && fixed(t)

def ghz.reply(+k: F32, s: F32 & F32) -> PE.Reply:
  match s:
    case (+a, +w):
      PE.Outputs{[PE.out("correlation", [(a / w * k : F32)])],
        [PE.out("correlation", [(F32.abs(k) / F32.sqrt(w) : F32)])], None{}}

def ghz.with(ok: Bool, +k: F32, ks: List<&2, F32>, ms: List<&2, F32>, es: List<&2, F32>) -> PE.Reply:
  match ok:
    case True{}:
      ghz.reply(k, intact.sums(ks, ms, es))
    case False{}:
      PE.abstain("a given product is not fixed by this junction: it says nothing about the intact fraction")

# A1: one intact fraction V for all four products, from the three given ones weighted by their errors; the answer
# is V times the junction's product in the asked bases.  The products are computed in parallel.
def ghz.answer(g: Ghz) -> PE.Reply:
  match g:
    case Ghz{+pats, given, ms, es, asked}:
      +ks = P.map(~List<&2, M.Analyser>, ~F32, ~Junction, ~product.of, 1n, given, Junction{pats})
      ghz.with(fixed(ks), M.product_mean(pats, asked), ks, ms, es)

def ghz.of.reply(m: Maybe<&2, Ghz>) -> PE.Reply:
  match m:
    case None{}:
      PE.abstain("no junction for this state or convention")
    case Some{g}:
      ghz.answer(g)

def fourth_correlation(+r: PE.Request) -> PE.Reply:
  ghz.of.reply(ghz.of(PE.inputs(r)))
