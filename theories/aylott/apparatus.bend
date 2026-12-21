# apparatus: A1 fitted to the calibration an eval offers.  The models are C4's circle form of the string
# (medium.bend) with the apparatus's numbers in it; the fits are Levenberg-Marquardt with the analytic Jacobian of
# the moving-breakpoint rule (dE/dpsi = dlm times the velocity of the breakpoint), never finite differences.
#
#   Munich:    E = V E0(a, b + eta)                  x = (V, eta)                          profile in eta, then LM
#   Innsbruck: E_ij = c gx^i gy^j E0(u_i + k U, w_j) x = (k, u0, u1, w1, c, gx, gy)       v0.1's 384 starts, then LM
#
# A1's hold factors: a slipped end is free, so a pair's contrast is c g_i h_j (one factor per analyser); the
# factors are fitted where the calibration over-determines them (Innsbruck: 21 points per pair), and folded into
# V where it does not (Munich: one point per pair).
import Base
import ./medium.bend as M
import ./par.bend as P
import ./pe_sdk/lib/linalg/linalg.bend as LA

# Lists of numbers
# ----------------

def at(k: Nat, xs: List<&2, F32>) -> F32:
  match k xs:
    case _ Nil{}:
      0.0
    case 0n Con{h, _}:
      h
    case 1n+p Con{_, t}:
      at(p, t)

# Element by element; the shorter list counts as zeros past its end.
def vadd(xs: List<&2, F32>, ys: List<&2, F32>) -> List<&2, F32>:
  match xs ys:
    case Nil{} _:
      ys
    case Con{x, xt} Nil{}:
      x <> xt
    case Con{x, xt} Con{y, yt}:
      (x + y : F32) <> vadd(xt, yt)

def vscale(+s: F32, xs: List<&2, F32>) -> List<&2, F32>:
  match xs:
    case Nil{}:
      []
    case Con{x, t}:
      (s * x : F32) <> vscale(s, t)

def vdot(xs: List<&2, F32>, ys: List<&2, F32>) -> F32:
  match xs ys:
    case Con{x, xt} Con{y, yt}:
      (x * y + vdot(xt, yt) : F32)
    case _ _:
      0.0

def madd(xs: List<&2, List<&2, F32>>, ys: List<&2, List<&2, F32>>) -> List<&2, List<&2, F32>>:
  match xs ys:
    case Nil{} _:
      ys
    case Con{x, xt} Nil{}:
      x <> xt
    case Con{x, xt} Con{y, yt}:
      vadd(x, y) <> madd(xt, yt)

# w g g^T
def outer(+w: F32, +g: List<&2, F32>, rows: List<&2, F32>) -> List<&2, List<&2, F32>>:
  match rows:
    case Nil{}:
      []
    case Con{gi, t}:
      vscale((w * gi : F32), g) <> outer(w, g, t)

# x kept inside [lo, hi], element by element.
def clamp(xs: List<&2, F32>, lo: List<&2, F32>, hi: List<&2, F32>) -> List<&2, F32>:
  match xs lo hi:
    case Con{x, xt} Con{l, lt} Con{h, ht}:
      F32.clamp(x, l, h) <> clamp(xt, lt, ht)
    case _ _ _:
      []

def inf() -> F32:
  (1.0 / 0.0 : F32)

# Least squares
# -------------

# A prediction and its gradient in the fitted numbers.
type Pt is Data:
  Pt{f: F32, g: List<&2, F32>}

# A calibration number and its weight 1/sigma^2.
type Obs is Data:
  Obs{y: F32, w: F32}

def Pt.f(p: Pt) -> F32:
  match p:
    case Pt{f, _}:
      f

def Pt.g(p: Pt) -> List<&2, F32>:
  match p:
    case Pt{_, g}:
      g

def obs(ys: List<&2, F32>, ss: List<&2, F32>) -> List<&2, Obs>:
  match ys ss:
    case Con{y, yt} Con{+s, st}:
      Obs{y, (1.0 / (s * s) : F32)} <> obs(yt, st)
    case _ _:
      []

# chi^2 = sum w (f - y)^2
def cost(pts: List<&2, Pt>, os: List<&2, Obs>) -> F32:
  match pts os:
    case Con{Pt{f, _}, pt} Con{Obs{y, w}, ot}:
      +r = (f - y : F32)
      (w * r * r + cost(pt, ot) : F32)
    case _ _:
      0.0

# The normal equations: A = sum w g g^T and b = sum w (f - y) g.
type Normal is Data:
  Normal{a: List<&2, List<&2, F32>>, b: List<&2, F32>}

def Normal.put(+w: F32, +r: F32, +g: List<&2, F32>, n: Normal) -> Normal:
  match n:
    case Normal{a, b}:
      Normal{madd(outer(w, g, g), a), vadd(vscale((w * r : F32), g), b)}

def normal(pts: List<&2, Pt>, os: List<&2, Obs>) -> Normal:
  match pts os:
    case Con{Pt{f, g}, pt} Con{Obs{y, w}, ot}:
      Normal.put(w, (f - y : F32), g, normal(pt, ot))
    case _ _:
      Normal{[], []}

# A + lam diag(A)
def damp.row(+lam: F32, k: Nat, row: List<&2, F32>) -> List<&2, F32>:
  match k row:
    case _ Nil{}:
      []
    case 0n Con{+d, t}:
      (d + lam * d : F32) <> t
    case 1n+p Con{d, t}:
      d <> damp.row(lam, p, t)

def damp(rows: List<&2, List<&2, F32>>, +lam: F32, +k: Nat) -> List<&2, List<&2, F32>>:
  match rows:
    case Nil{}:
      []
    case Con{r, t}:
      damp.row(lam, k, r) <> damp(t, lam, 1n+k)

def solved(v: Maybe<&2, LA.Vec>) -> Maybe<&2, List<&2, F32>>:
  match v:
    case None{}:
      None{}
    case Some{LA.Vec{_, xs}}:
      Some{xs}

def solve.factor(l: Maybe<&2, LA.Mat>, b: List<&2, F32>) -> Maybe<&2, List<&2, F32>>:
  match l:
    case None{}:
      None{}
    case Some{l}:
      solved(LA.cholesky_solve(l, LA.Vec.from_list(b)))

def solve.mat(m: Maybe<&2, LA.Mat>, b: List<&2, F32>) -> Maybe<&2, List<&2, F32>>:
  match m:
    case None{}:
      None{}
    case Some{m}:
      solve.factor(LA.cholesky(m), b)

# A^-1 b for a symmetric positive definite A (Cholesky, vendored linalg); None when A is not.
def solve(rows: List<&2, List<&2, F32>>, b: List<&2, F32>) -> Maybe<&2, List<&2, F32>>:
  solve.mat(LA.Mat.from_rows(rows), b)

def step.of(m: Maybe<&2, List<&2, F32>>) -> List<&2, F32>:
  match m:
    case None{}:
      []
    case Some{xs}:
      xs

# One Levenberg-Marquardt step: (A + lam diag A) step = -b.
def step(n: Normal, +lam: F32) -> Maybe<&2, List<&2, F32>>:
  match n:
    case Normal{a, b}:
      solve(damp(a, lam, 0n), vscale(M.neg(1.0), b))

def accept(ok: Maybe<&2, List<&2, F32>>, +c1: F32, +c0: F32) -> Bool:
  match ok:
    case None{}:
      False{}
    case Some{_}:
      F32.is_le(c1, c0)

# Levenberg-Marquardt: fuel iterations, lam x 1/3 on success (not below 0.000000001), x 5 on failure, x clamped to its
# bounds.  model(m, x) is the list of predictions with their gradients.
def fit(~X: Data, ~model: @+m:X -> @+x:List<&2, F32> -> List<&2, Pt>, fuel: Nat, +m: X, +os: List<&2, Obs>,
    +lo: List<&2, F32>, +hi: List<&2, F32>, +x: List<&2, F32>, +lam: F32) -> List<&2, F32>:
  match fuel:
    case 0n:
      x
    case 1n+k:
      +pts = model(m, x)
      +st = step(normal(pts, os), lam)
      +nx = clamp(vadd(x, step.of(st)), lo, hi)
      +ok = accept(st, cost(model(m, nx), os), cost(pts, os))
      fit(~X, ~model, k, m, os, lo, hi, Bool.pick(List<&2, F32>, ok, nx, x),
        Bool.pick(F32, ok, F32.max((lam / 3.0 : F32), 0.000000001), (lam * 5.0 : F32)))

# The spread of a prediction with gradient g: sqrt(g^T A^-1 g), A the normal matrix at the fit (no damping).
def spread.of(m: Maybe<&2, List<&2, F32>>, g: List<&2, F32>) -> F32:
  match m:
    case None{}:
      M.neg(1.0)
    case Some{v}:
      F32.sqrt(vdot(v, g))

def spread(+a: List<&2, List<&2, F32>>, pt: Pt) -> F32:
  match pt:
    case Pt{_, +g}:
      spread.of(solve(a, g), g)

def spreads(+a: List<&2, List<&2, F32>>, pts: List<&2, Pt>) -> List<&2, F32>:
  match pts:
    case Nil{}:
      []
    case Con{p, t}:
      spread(a, p) <> spreads(a, t)

def Normal.a(n: Normal) -> List<&2, List<&2, F32>>:
  match n:
    case Normal{a, _}:
      a

# 0, 1, ..., n - 1
def nats(+n: Nat) -> List<&2, F32>:
  match n:
    case 0n:
      []
    case 1n+p:
      List.append(&2, F32, nats(p), [F32.from_nat(p)])

# 1, 2, ..., n
def counts(+n: Nat) -> List<&2, F32>:
  match n:
    case 0n:
      []
    case 1n+p:
      List.append(&2, F32, counts(p), [F32.from_nat(1n+p)])

# One string, two laboratories (Munich, Delft)
# --------------------------------------------

# One pair of analysers: their points on the phase circle (radians), before any turn of the second laboratory.
type Duo is Data:
  Duo{a: F32, b: F32}

# The string, the phase-circle radians per degree of the second analyser, and the pairs of analysers.
type Lab is Data:
  Lab{t: M.Twist, g: F32, pairs: List<&2, Duo>}

type LabAt is Data:
  LabAt{t: M.Twist, g: F32, v: F32, eta: F32}

def lab.point(+l: LabAt, +p: Duo) -> Pt:
  match l p:
    case LabAt{t, +g, +v, eta} Duo{a, b}:
      +e = M.string(t, a, (b + g * eta : F32))
      Pt{(v * M.E3.e(e) : F32), [M.E3.e(e), (v * M.E3.db(e) * g : F32)]}

# A1 for two laboratories: x = (V, eta), E = V E0(a, b + eta), the pairs in parallel.
def lab(+l: Lab, +x: List<&2, F32>) -> List<&2, Pt>:
  match l:
    case Lab{t, g, pairs}:
      P.map(~Duo, ~Pt, ~LabAt, ~lab.point, 1n, pairs, LabAt{t, g, at(0n, x), at(1n, x)})

# The profile: V enters linearly, so for each eta it is sum w y E0 / sum w E0^2 (in [0, 1]).
type Prof is Data:
  Prof{cost: F32, v: F32, eta: F32}

type Profile is Data:
  Profile{l: Lab, os: List<&2, Obs>}

def prof.sums.put(+a: F32, +b: F32, s: F32 & F32) -> F32 & F32:
  match s:
    case (x, y):
      ((a + x : F32), (b + y : F32))

def prof.sums(pts: List<&2, Pt>, os: List<&2, Obs>) -> F32 & F32:
  match pts os:
    case Con{Pt{+f, _}, pt} Con{Obs{+y, +w}, ot}:
      prof.sums.put((w * y * f : F32), (w * f * f : F32), prof.sums(pt, ot))
    case _ _:
      (0.0, 0.0)

def prof.v(s: F32 & F32) -> F32:
  match s:
    case (a, b):
      F32.clamp((a / b : F32), 0.0, 1.0)

def prof.at(+p: Profile, +eta: F32) -> Prof:
  match p:
    case Profile{+l, +os}:
      +v = prof.v(prof.sums(lab(l, [1.0, eta]), os))
      Prof{cost(lab(l, [v, eta]), os), v, eta}

def Prof.cost(p: Prof) -> F32:
  match p:
    case Prof{c, _, _}:
      c

def prof.best(ps: List<&2, Prof>, +best: Prof) -> Prof:
  match ps:
    case Nil{}:
      best
    case Con{+p, t}:
      prof.best(t, Bool.pick(Prof, F32.is_lt(Prof.cost(p), Prof.cost(best)), p, best))

def prof.first(ps: List<&2, Prof>) -> Prof:
  match ps:
    case Nil{}:
      Prof{inf(), 1.0, 0.0}
    case Con{p, t}:
      prof.best(t, p)

def shift(+n: F32, xs: List<&2, F32>) -> List<&2, F32>:
  match xs:
    case Nil{}:
      []
    case Con{x, t}:
      (x - n : F32) <> shift(n, t)

# eta = -n, ..., n - 1 (degrees), ascending.
def grid(+n: Nat) -> List<&2, F32>:
  shift(F32.from_nat(n), nats(Nat.double(n)))

def lab.fit.from(+l: Lab, +os: List<&2, Obs>, p: Prof) -> List<&2, F32>:
  match p:
    case Prof{_, v, eta}:
      fit(~Lab, ~lab, 50n, l, os, [0.0, M.neg(inf())], [1.0, inf()], [v, eta], 0.001)

# The fit for two laboratories: the profile over whole degrees of eta in a half turn either way, in parallel,
# then LM (50 iterations) from its best point.  Answers (V, eta).
def lab.fit(+l: Lab, +os: List<&2, Obs>, +half_turn: Nat) -> List<&2, F32>:
  lab.fit.from(l, os, prof.first(P.map(~F32, ~Prof, ~Profile, ~prof.at, 4n, grid(half_turn), Profile{l, os})))

# One scan (Innsbruck)
# --------------------

# One point of the scan: which analyser at each station (i, j) and the voltage.
type Q is Data:
  Q{i: Bool, j: Bool, u: F32}

# The string, the phase-circle radians per radian of analyser, and the points, pair by pair.
type Scan is Data:
  Scan{t: M.Twist, g: F32, qs: List<&2, Q>}

type ScanAt is Data:
  ScanAt{t: M.Twist, g: F32, x: List<&2, F32>}

def on(i: Bool, +x: F32) -> F32:
  Bool.pick(F32, i, x, 0.0)

def factor(i: Bool, +x: F32) -> F32:
  Bool.pick(F32, i, x, 1.0)

def scan.point(+s: ScanAt, +q: Q) -> Pt:
  match s q:
    case ScanAt{t, +g, +x} Q{+i, +j, +u}:
      +k = at(0n, x)
      +ua = Bool.pick(F32, i, at(2n, x), at(1n, x))
      +w = on(j, at(3n, x))
      +c = at(4n, x)
      +fx = factor(i, at(5n, x))
      +fy = factor(j, at(6n, x))
      +con = (c * fx * fy : F32)
      +e = M.string(t, (g * (ua + k * u) : F32), (g * w : F32))
      +ee = M.E3.e(e)
      +da = (con * M.E3.da(e) * g : F32)
      Pt{(con * ee : F32),
         [(da * u : F32), on(Bool.not(i), da), on(i, da), on(j, (con * M.E3.db(e) * g : F32)),
          (fx * fy * ee : F32), on(i, (c * fy * ee : F32)), on(j, (c * fx * ee : F32))]}

# A1 for a scan: x = (k, u0, u1, w1, c, gx, gy), the points in parallel.
def scan(+s: Scan, +x: List<&2, F32>) -> List<&2, Pt>:
  match s:
    case Scan{t, g, qs}:
      P.map(~Q, ~Pt, ~ScanAt, ~scan.point, 4n, qs, ScanAt{t, g, x})

def scan.qs.pair(+i: Bool, +j: Bool, us: List<&2, F32>) -> List<&2, Q>:
  match us:
    case Nil{}:
      []
    case Con{u, t}:
      Q{i, j, u} <> scan.qs.pair(i, j, t)

# The points pair by pair: (0, 0), (0, 1), (1, 0), (1, 1).
def scan.qs(+us: List<&2, F32>) -> List<&2, Q>:
  List.concat(&2, Q, [scan.qs.pair(False{}, False{}, us), scan.qs.pair(False{}, True{}, us),
    scan.qs.pair(True{}, False{}, us), scan.qs.pair(True{}, True{}, us)])

type Fitting is Data:
  Fitting{s: Scan, os: List<&2, Obs>}

def start.cost(+f: Fitting, +x: List<&2, F32>) -> F32:
  match f:
    case Fitting{s, os}:
      cost(scan(s, x), os)

type Start is Data:
  Start{cost: F32, x: List<&2, F32>}

def start.of(+f: Fitting, +x: List<&2, F32>) -> Start:
  Start{start.cost(f, x), x}

def Start.cost(s: Start) -> F32:
  match s:
    case Start{c, _}:
      c

def start.best(ss: List<&2, Start>, +best: Start) -> Start:
  match ss:
    case Nil{}:
      best
    case Con{+s, t}:
      start.best(t, Bool.pick(Start, F32.is_lt(Start.cost(s), Start.cost(best)), s, best))

def start.x(s: Start) -> List<&2, F32>:
  match s:
    case Start{_, x}:
      x

def start.first(ss: List<&2, Start>) -> List<&2, F32>:
  match ss:
    case Nil{}:
      []
    case Con{s, t}:
      start.x(start.best(t, s))

def starts.w(+k: F32, +u0: F32, +du: F32, ws: List<&2, F32>) -> List<&2, List<&2, F32>>:
  match ws:
    case Nil{}:
      []
    case Con{w, t}:
      [k, u0, (u0 + du : F32), w, 0.9, 1.0, 1.0] <> starts.w(k, u0, du, t)

def starts.du(+k: F32, +u0: F32, dus: List<&2, F32>, +q: F32) -> List<&2, List<&2, F32>>:
  match dus:
    case Nil{}:
      []
    case Con{du, t}:
      List.append(&2, List<&2, F32>, starts.w(k, u0, du, [q, M.neg(q)]), starts.du(k, u0, t, q))

def starts.u0(+k: F32, us: List<&2, F32>, +q: F32) -> List<&2, List<&2, F32>>:
  match us:
    case Nil{}:
      []
    case Con{m, t}:
      List.append(&2, List<&2, F32>, starts.du(k, (m * q / 2.0 : F32), [q, M.neg(q)], q), starts.u0(k, t, q))

def starts.k(ts: List<&2, F32>, +turn: F32, +q: F32) -> List<&2, List<&2, F32>>:
  match ts:
    case Nil{}:
      []
    case Con{n, t}:
      List.append(&2, List<&2, F32>, starts.u0((n * turn : F32), nats(8n), q), starts.k(t, turn, q))

# v0.1's starts: the analyser turns 1/4, 2/4, ..., 3 times over the span of voltages (k), the first analyser of
# station 1 at eighths of a turn (u0), the second a quarter turn either side (u1), the second of station 2 a
# quarter turn either side (w1), contrast 0.9, hold factors 1.
def starts(+g: F32, +span: F32) -> List<&2, List<&2, F32>>:
  +q = (M.pi() / g : F32)
  starts.k(counts(Nat.mul(3n, 4n)), (M.pi() / (g * span) : F32), q)

def span.go(us: List<&2, F32>, +lo: F32, +hi: F32) -> F32:
  match us:
    case Nil{}:
      (hi - lo : F32)
    case Con{+u, t}:
      span.go(t, F32.min(lo, u), F32.max(hi, u))

def span(us: List<&2, F32>) -> F32:
  span.go(us, inf(), M.neg(inf()))

# The fit for a scan: every start costed in parallel, then LM (200 iterations) from the best.
def scan.fit(+s: Scan, +os: List<&2, Obs>, +g: F32, +span: F32) -> List<&2, F32>:
  +best = start.first(P.map(~List<&2, F32>, ~Start, ~Fitting, ~start.of, 5n, starts(g, span), Fitting{s, os}))
  +inf_ = inf()
  fit(~Scan, ~scan, 200n, s, os, [M.neg(inf_), M.neg(inf_), M.neg(inf_), M.neg(inf_), 0.0, 0.0, 0.0],
    [inf_, inf_, inf_, inf_, 1.0, 2.0, 2.0], best, 0.001)
