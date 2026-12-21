# aylott: the proofs of LAWS.bend.  `bend PROOF.bend` checks them, then runs main: the numerical CHECKs, which
# are tests of F32 arithmetic at chosen points, not proofs.
import Base
import ./medium.bend as M
import ./par.bend as P
import ./LAWS.bend as Laws

# The half-turn
# -------------

def Laws.half_turn_swaps_ports(a, s):
  match a s:
    case M.Analyser{_, _} True{}:
      {==}
    case M.Analyser{_, _} False{}:
      {==}

def Laws.half_turn_flips_one_result(k, as, ss):
  match k as ss:
    case _ Nil{} _:
      {==}
    case 0n Con{_, _} Nil{}:
      {==}
    case 0n Con{+a, +t} Con{+s, +st}:
      %Laws.half_turn_swaps_ports(a, s) : {M.port(M.turn(a), s) <> M.choose(t, st) == _ <> M.choose(t, st) : List<&2, M.Ph>}
      {==}
    case 1n+p Con{_, _} Nil{}:
      {==}
    case 1n+p Con{+a, t} Con{+s, st}:
      %Laws.half_turn_flips_one_result(p, t, st) : {M.port(a, s) <> M.choose(M.turn.at(p, t), st) == M.port(a, s) <> _ : List<&2, M.Ph>}
      {==}

def Laws.half_turn_in_every_order(order, pats, k, as, ss):
  Equal.cong(List<&2, M.Ph>, F32, es => M.chain(order, pats, es), M.choose(M.turn.at(k, as), ss),
    M.choose(as, M.flip.at(k, ss)), Laws.half_turn_flips_one_result(k, as, ss))

def Laws.half_turn_in_the_mixture(pats, k, as, ss):
  Equal.cong(List<&2, M.Ph>, F32, es => M.joint(pats, es), M.choose(M.turn.at(k, as), ss),
    M.choose(as, M.flip.at(k, ss)), Laws.half_turn_flips_one_result(k, as, ss))

def Laws.half_turn_broken(pats, k, as, ss):
  Equal.cong(List<&2, M.Ph>, F32, es => M.ends_alone(pats, es), M.choose(M.turn.at(k, as), ss),
    M.choose(as, M.flip.at(k, ss)), Laws.half_turn_flips_one_result(k, as, ss))

# The mirror
# ----------

def Laws.psi_plus_is_a_mirror():
  {==}

def Laws.mirror_carries_reflected(m):
  {==}

def Laws.mirror_carries_back_reflected(m):
  {==}

def Laws.mirror_reverses_slope():
  {==}

# The orders, by computation
# --------------------------

def Laws.two_ends_both_orders():
  {==}

def Laws.three_ends_six_orders():
  {==}

def Laws.four_ends_all_orders():
  {==}

def Laws.four_ends_all_results():
  {==}

# Parallel evaluation
# -------------------

def weave_cons(-A: Data, a: List<&2, A>, -h: A, b: List<&2, A>) -> {P.weave(A, h <> a, b) == h <> P.weave(A, b, a) : List<&2, A>}:
  match a b:
    case Nil{} Nil{}:
      {==}
    case Nil{} Con{_, _}:
      {==}
    case Con{_, _} Nil{}:
      {==}
    case Con{a0, at} Con{b0, bt}:
      %weave_cons(A, at, a0, bt) : {h <> b0 <> P.weave(A, a0 <> at, bt) == h <> b0 <> _ : List<&2, A>}
      {==}

def undeal_put(-A: Data, -h: A, two: P.Two<A>) -> {P.undeal(A, P.deal.put(A, h, two)) == h <> P.undeal(A, two) : List<&2, A>}:
  match two:
    case P.Two{l, r}:
      weave_cons(A, r, h, l)

def Laws.weave_undoes_deal(A, xs):
  match xs:
    case Nil{}:
      {==}
    case Con{+h, +t}:
      %Laws.weave_undoes_deal(A, t) : {P.undeal(A, P.deal.put(A, h, P.deal(A, t))) == h <> _ : List<&2, A>}
      undeal_put(A, h, P.deal(A, t))

def deal_back(-A: Data, +xs: List<&2, A>) -> {xs == P.undeal(A, P.deal(A, xs)) : List<&2, A>}:
  Equal.sym(List<&2, A>, P.undeal(A, P.deal(A, xs)), xs, Laws.weave_undoes_deal(A, xs))

def map_weave(~A: Data, ~B: Data, ~X: Data, ~f: @+x:X -> @+a:A -> B, l: List<&2, A>, r: List<&2, A>, +x: X)
    -> {P.map.seq(~A, ~B, ~X, ~f, P.weave(A, l, r), x) == P.weave(B, P.map.seq(~A, ~B, ~X, ~f, l, x), P.map.seq(~A, ~B, ~X, ~f, r, x)) : List<&2, B>}:
  match l r:
    case Nil{} _:
      {==}
    case Con{_, _} Nil{}:
      {==}
    case Con{+a, ta} Con{+b, tb}:
      %map_weave(~A, ~B, ~X, ~f, ta, tb, x) : {f(x, a) <> f(x, b) <> P.map.seq(~A, ~B, ~X, ~f, P.weave(A, ta, tb), x) == f(x, a) <> f(x, b) <> _ : List<&2, B>}
      {==}

def map_go(~A: Data, ~B: Data, ~X: Data, ~f: @+x:X -> @+a:A -> B, +depth: Nat, two: P.Two<A>, +x: X)
    -> {P.map.seq(~A, ~B, ~X, ~f, P.undeal(A, two), x) == P.map.go(~A, ~B, ~X, ~f, depth, two, x) : List<&2, B>}:
  match depth two:
    case 0n P.Two{l, r}:
      map_weave(~A, ~B, ~X, ~f, l, r, x)
    case 1n+d P.Two{+l, +r}:
      %map_go(~A, ~B, ~X, ~f, d, P.deal(A, l), x) : {P.map.seq(~A, ~B, ~X, ~f, P.weave(A, l, r), x) == P.weave(B, _, P.map.go(~A, ~B, ~X, ~f, d, P.deal(A, r), x)) : List<&2, B>}
      %map_go(~A, ~B, ~X, ~f, d, P.deal(A, r), x) : {P.map.seq(~A, ~B, ~X, ~f, P.weave(A, l, r), x) == P.weave(B, P.map.seq(~A, ~B, ~X, ~f, P.undeal(A, P.deal(A, l)), x), _) : List<&2, B>}
      %deal_back(A, l) : {P.map.seq(~A, ~B, ~X, ~f, P.weave(A, l, r), x) == P.weave(B, P.map.seq(~A, ~B, ~X, ~f, _, x), P.map.seq(~A, ~B, ~X, ~f, P.undeal(A, P.deal(A, r)), x)) : List<&2, B>}
      %deal_back(A, r) : {P.map.seq(~A, ~B, ~X, ~f, P.weave(A, l, r), x) == P.weave(B, P.map.seq(~A, ~B, ~X, ~f, l, x), P.map.seq(~A, ~B, ~X, ~f, _, x)) : List<&2, B>}
      map_weave(~A, ~B, ~X, ~f, l, r, x)

def Laws.parallel_map_is_map(A, B, X, f, depth, xs, x):
  %map_go(~A, ~B, ~X, ~f, depth, P.deal(A, xs), x) : {_ == P.map.seq(~A, ~B, ~X, ~f, xs, x) : List<&2, B>}
  %deal_back(A, xs) : {P.map.seq(~A, ~B, ~X, ~f, _, x) == P.map.seq(~A, ~B, ~X, ~f, xs, x) : List<&2, B>}
  {==}

# CHECKS (numerical, F32, at chosen points: tests, not proofs)
# =============================================================
#
#   circle      the circle form (fits) equals the phasor chain, Psi- and Psi+, on a grid of settings
#   orders      every clamping order gives the same joint law: string, stretch (at the energy share) and junction
#   singles     an end's singles are blind to the other ends' settings (no signalling): string, stretch, junction
#   end swap    a string with its ends swapped gives the same joint law with the results swapped
#   slope       the moving-breakpoint derivatives equal central differences
#   junction    the four-photon junction's products are +-1 in the eval's bases
#
# Each prints its worst error and its tolerance; main stops with an error if one fails.

def grid() -> List<&2, F32>:
  [M.neg(3.0), M.neg(2.0), M.neg(0.7), 0.0, 0.3, 1.0, 2.0, 3.0]

def worst.row(~f: @+a:F32 -> @+b:F32 -> F32, +a: F32, bs: List<&2, F32>) -> F32:
  match bs:
    case Nil{}:
      0.0
    case Con{+b, t}:
      F32.max(F32.abs(f(a, b)), worst.row(~f, a, t))

# The worst of f over a grid of pairs.
def worst(~f: @+a:F32 -> @+b:F32 -> F32, as: List<&2, F32>, +bs: List<&2, F32>) -> F32:
  match as:
    case Nil{}:
      0.0
    case Con{+a, t}:
      F32.max(worst.row(~f, a, bs), worst(~f, t, bs))

def chainE(+pats: List<&2, M.Pat>, +a: F32, +b: F32) -> F32:
  M.product_mean(pats, [M.analyser(a), M.analyser(b)])

def circle.minus(+a: F32, +b: F32) -> F32:
  (M.E3.e(M.string(M.Turn{}, a, b)) - chainE(M.psi_minus(), a, b) : F32)

def circle.plus(+a: F32, +b: F32) -> F32:
  (M.E3.e(M.string(M.Mirror{}, a, b)) - chainE(M.psi_plus(), a, b) : F32)

def stretch() -> List<&2, M.Pat>:
  M.stretched(0.9, 0.3)

# The largest gap between one order's chain and the mixture, over the results of two ends.
def orders.gap(+pats: List<&2, M.Pat>, +a: M.Analyser, +b: M.Analyser, rs: List<&2, List<&2, Bool>>) -> F32:
  match rs:
    case Nil{}:
      0.0
    case Con{+r, t}:
      +es = M.choose([a, b], r)
      F32.max(F32.max(F32.abs((M.chain([0n, 1n], pats, es) - M.joint(pats, es) : F32)),
                      F32.abs((M.chain([1n, 0n], pats, es) - M.joint(pats, es) : F32))),
              orders.gap(pats, a, b, t))

def orders.minus(+a: F32, +b: F32) -> F32:
  orders.gap(M.psi_minus(), M.analyser(a), M.analyser(b), M.results(2n))

def orders.stretch(+a: F32, +b: F32) -> F32:
  orders.gap(stretch(), M.analyser(a), M.analyser(b), M.results(2n))

# Alice's singles (+) with Bob at b, against Bob at 0.
def single(+pats: List<&2, M.Pat>, +a: F32, +b: F32) -> F32:
  (M.joint(pats, M.choose([M.analyser(a), M.analyser(b)], [True{}, True{}]))
    + M.joint(pats, M.choose([M.analyser(a), M.analyser(b)], [True{}, False{}])) : F32)

def singles.stretch(+a: F32, +b: F32) -> F32:
  (single(stretch(), a, b) - single(stretch(), a, 0.0) : F32)

def singles.minus(+a: F32, +b: F32) -> F32:
  (single(M.psi_minus(), a, b) - 0.5 : F32)

# A leg's analyser on the equator of the phase sphere at phi: ports (1, e^{i phi}) and (1, -e^{i phi}).
def equator(+phi: F32) -> M.Analyser:
  M.Analyser{M.Ph{M.C.real(1.0), M.C{F32.cos(phi), F32.sin(phi)}},
             M.Ph{M.C.real(1.0), M.C{M.neg(F32.cos(phi)), M.neg(F32.sin(phi))}}}

def hvvh() -> List<&2, M.Pat>:
  M.junction([True{}, False{}, False{}, True{}])

def legs(+a: F32, +b: F32) -> List<&2, M.Analyser>:
  [equator(a), equator(b), equator((a + b : F32)), equator((a - b : F32))]

def junction.orders.gap(+as: List<&2, M.Analyser>, os: List<&2, List<&2, Nat>>, +es: List<&2, M.Ph>) -> F32:
  match os:
    case Nil{}:
      0.0
    case Con{o, t}:
      F32.max(F32.abs((M.chain(o, hvvh(), es) - M.joint(hvvh(), es) : F32)), junction.orders.gap(as, t, es))

def junction.orders(+a: F32, +b: F32) -> F32:
  junction.orders.gap(legs(a, b), M.orders(4n), M.choose(legs(a, b), [True{}, False{}, True{}, True{}]))

# Leg 0's singles (+), summed over the other legs' results, with legs 1-3 moved.
def junction.single(+as: List<&2, M.Analyser>, rs: List<&2, List<&2, Bool>>) -> F32:
  match rs:
    case Nil{}:
      0.0
    case Con{r, t}:
      (M.joint(hvvh(), M.choose(as, True{} <> r)) + junction.single(as, t) : F32)

def junction.singles(+a: F32, +b: F32) -> F32:
  (junction.single(legs(a, b), M.results(3n)) - 0.5 : F32)

def swap(pats: List<&2, M.Pat>) -> List<&2, M.Pat>:
  match pats:
    case Nil{}:
      []
    case Con{M.Pat{w, +xs}, t}:
      M.Pat{w, [M.nth(1n, xs), M.nth(0n, xs)]} <> swap(t)

def swap.gap(+pats: List<&2, M.Pat>, +a: F32, +b: F32, rs: List<&2, List<&2, Bool>>) -> F32:
  match rs:
    case Nil{}:
      0.0
    case Con{Con{+s, Con{+u, Nil{}}}, t}:
      F32.max(F32.abs((M.joint(pats, M.choose([M.analyser(a), M.analyser(b)], [s, u]))
        - M.joint(swap(pats), M.choose([M.analyser(b), M.analyser(a)], [u, s])) : F32)), swap.gap(pats, a, b, t))
    case Con{_, t}:
      swap.gap(pats, a, b, t)

def swap.stretch(+a: F32, +b: F32) -> F32:
  swap.gap(stretch(), a, b, M.results(2n))

def swap.plus(+a: F32, +b: F32) -> F32:
  swap.gap(M.psi_plus(), a, b, M.results(2n))

def h() -> F32:
  0.001

# Relative error of the analytic derivative against a central difference.
def slope.err(+d: F32, +plus: F32, +minus: F32) -> F32:
  ((d - (plus - minus) / (2.0 * h())) / (1.0 + F32.abs(d)) : F32)

def slope.a(+a: F32, +b: F32) -> F32:
  slope.err(M.E3.da(M.string(M.Mirror{}, a, b)), M.E3.e(M.string(M.Mirror{}, (a + h() : F32), b)),
    M.E3.e(M.string(M.Mirror{}, (a - h() : F32), b)))

def slope.b(+a: F32, +b: F32) -> F32:
  slope.err(M.E3.db(M.string(M.Turn{}, a, b)), M.E3.e(M.string(M.Turn{}, a, (b + h() : F32))),
    M.E3.e(M.string(M.Turn{}, a, (b - h() : F32))))

def x() -> M.Analyser:
  equator(0.0)

def y() -> M.Analyser:
  equator((F32.pi() / 2.0 : F32))

def junction.products() -> F32:
  F32.max(F32.max(F32.abs((M.product_mean(hvvh(), [x(), x(), x(), x()]) - 1.0 : F32)),
                  F32.abs((M.product_mean(hvvh(), [x(), y(), x(), y()]) - 1.0 : F32))),
          F32.max(F32.abs((M.product_mean(hvvh(), [x(), x(), y(), y()]) - 1.0 : F32)),
                  F32.abs((M.product_mean(hvvh(), [x(), y(), y(), x()]) + 1.0 : F32))))

type Check is Data:
  Check{name: String, err: F32, tol: F32}

def check.ok(c: Check) -> Bool:
  match c:
    case Check{_, e, t}:
      F32.is_le(F32.abs(e), t)

def check.line(+c: Check) -> String:
  match c:
    case Check{n, e, t}:
      "CHECK " ++ n ++ ": worst " ++ F32.show(F32.abs(e)) ++ " (tolerance " ++ F32.show(t) ++ ") "
        ++ Bool.pick(String, check.ok(c), "ok", "FAILS")

def checks() -> List<&2, Check>:
  +tight = {0.000001 : F32}
  [Check{"circle = chain, Psi-", worst(~circle.minus, grid(), grid()), tight},
   Check{"circle = chain, Psi+", worst(~circle.plus, grid(), grid()), tight},
   Check{"orders agree, Psi-", worst(~orders.minus, grid(), grid()), tight},
   Check{"orders agree, stretch 0.9:0.3 (C5 energy share)", worst(~orders.stretch, grid(), grid()), tight},
   Check{"orders agree, junction hvvh (all 4! orders)", worst(~junction.orders, grid(), grid()), tight},
   Check{"singles blind to the far setting, Psi- (= 1/2)", worst(~singles.minus, grid(), grid()), tight},
   Check{"singles blind to the far setting, stretch", worst(~singles.stretch, grid(), grid()), tight},
   Check{"singles blind to the other legs, junction (= 1/2)", worst(~junction.singles, grid(), grid()), tight},
   Check{"end swap, stretch", worst(~swap.stretch, grid(), grid()), tight},
   Check{"end swap, Psi+", worst(~swap.plus, grid(), grid()), tight},
   Check{"moving-breakpoint slope, d/da Psi+ (relative)", worst(~slope.a, grid(), grid()), 0.001},
   Check{"moving-breakpoint slope, d/db Psi- (relative)", worst(~slope.b, grid(), grid()), 0.001},
   Check{"junction products +1 +1 +1 -1 (xxxx xyxy xxyy xyyx)", junction.products(), tight}]

def all_ok(cs: List<&2, Check>) -> Bool:
  match cs:
    case Nil{}:
      True{}
    case Con{c, t}:
      check.ok(c) && all_ok(t)

def lines(cs: List<&2, Check>) -> String:
  match cs:
    case Nil{}:
      ""
    case Con{c, t}:
      check.line(c) ++ "\n" ++ lines(t)

def verdict(ok: Bool) -> IO(Unit):
  match ok:
    case True{}:
      IO.print("ALL CHECKS PASS (numerical checks, not proofs)")
    case False{}:
      IO.die(Unit, 1, "SOME CHECKS FAIL")

def main() -> IO(Unit):
  +cs = checks()
  do IO<Unit>:
    IO.print(lines(cs))
    verdict(all_ok(cs))
