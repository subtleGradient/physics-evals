# aylott: the laws.  Each is an open claim that PROOF.bend must prove (bend PROOF.bend).  They hold the structure
# of the mechanism in place; numbers (F32 arithmetic is opaque to proofs) are runtime checks in PROOF.bend's main,
# labelled CHECK, never called proofs.
import Base
import ./medium.bend as M
import ./par.bend as P

# The half-turn (no signalling, part 1)
# --------------------------------------

# LAW: turning an analyser a quarter turn of its director (half a turn of the phase circle) swaps its ports.
law half_turn_swaps_ports:
  for a: M.Analyser
  for s: Bool
  {M.port(M.turn(a), s) == M.port(a, Bool.not(s)) : M.Ph}

# LAW: turning end k's analyser half a turn flips end k's result and nothing else: the ends pass the same ports.
law half_turn_flips_one_result:
  for k: Nat
  for as: List<&2, M.Analyser>
  for ss: List<&2, Bool>
  {M.choose(M.turn.at(k, as), ss) == M.choose(as, M.flip.at(k, ss)) : List<&2, M.Ph>}

# LAW: so in every clamping order the chain gives the turned analyser's results the flipped probabilities ...
law half_turn_in_every_order:
  for -order: List<&2, Nat>
  for -pats: List<&2, M.Pat>
  for k: Nat
  for as: List<&2, M.Analyser>
  for ss: List<&2, Bool>
  {M.chain(order, pats, M.choose(M.turn.at(k, as), ss)) == M.chain(order, pats, M.choose(as, M.flip.at(k, ss))) : F32}

# LAW: ... and so does the mixture over orders (C4 iv) and the broken medium (A1).
law half_turn_in_the_mixture:
  for -pats: List<&2, M.Pat>
  for k: Nat
  for as: List<&2, M.Analyser>
  for ss: List<&2, Bool>
  {M.joint(pats, M.choose(M.turn.at(k, as), ss)) == M.joint(pats, M.choose(as, M.flip.at(k, ss))) : F32}

law half_turn_broken:
  for -pats: List<&2, M.Pat>
  for k: Nat
  for as: List<&2, M.Analyser>
  for ss: List<&2, Bool>
  {M.ends_alone(pats, M.choose(M.turn.at(k, as), ss)) == M.ends_alone(pats, M.choose(as, M.flip.at(k, ss))) : F32}

# Psi+ is Psi- in a mirror
# ------------------------

# LAW: the Psi+ string is the Psi- string with its second end seen in a mirror (H kept, V reversed).
law psi_plus_is_a_mirror:
  {M.psi_plus() == M.mirror(1n, M.psi_minus()) : List<&2, M.Pat>}

# LAW: on the circle the same: the mirror's transport is the quarter turn's, reflected at the second end ...
law mirror_carries_reflected:
  for m: F32
  {M.carry(M.Mirror{}, m) == M.reflect(M.carry(M.Turn{}, m)) : F32}

law mirror_carries_back_reflected:
  for m: F32
  {M.carry_back(M.Mirror{}, m) == M.carry_back(M.Turn{}, M.reflect(m)) : F32}

# LAW: ... and reverses the breakpoint's velocity.
law mirror_reverses_slope:
  {M.slope(M.Mirror{}) == M.neg(M.slope(M.Turn{})) : F32}

# The orders of clamping (C4 iv)
# ------------------------------

# LAW: two ends are clamped in both orders, each once: the measure is symmetric in the ends.
law two_ends_both_orders:
  {M.orders(2n) == [[0n, 1n], [1n, 0n]] : List<&2, List<&2, Nat>>}

# LAW: three and four ends are clamped in 3! and 4! orders.
law three_ends_six_orders:
  {List.length(&2, List<&2, Nat>, M.orders(3n)) == Nat.mul(3n, 2n) : Nat}

law four_ends_all_orders:
  {List.length(&2, List<&2, Nat>, M.orders(4n)) == Nat.mul(4n, Nat.mul(3n, 2n)) : Nat}

# LAW: four ends give 2^4 lists of results.
law four_ends_all_results:
  {List.length(&2, List<&2, Bool>, M.results(4n)) == Nat.pow(2n, 4n) : Nat}

# Parallel evaluation changes nothing
# -----------------------------------

# LAW: weaving the two halves of a deal gives the list back.
law weave_undoes_deal:
  for -A: Data
  for xs: List<&2, A>
  {P.undeal(A, P.deal(A, xs)) == xs : List<&2, A>}

# LAW: the parallel map is the sequential map, at any depth.
law parallel_map_is_map:
  for ~A: Data
  for ~B: Data
  for ~X: Data
  for ~f: @+x:X -> @+a:A -> B
  for depth: Nat
  for +xs: List<&2, A>
  for +x: X
  {P.map(~A, ~B, ~X, ~f, depth, xs, x) == P.map.seq(~A, ~B, ~X, ~f, xs, x) : List<&2, B>}
