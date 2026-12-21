/-
Structural laws of the medium, proved about the definitions in Aylott/Medium.lean.  Float arithmetic has no
laws Lean can use, so each law is proved for the definitions instantiated on the integers (angles on a grid),
or for the discrete parts (signs, clamping orders).  The same generic definitions run on Float.

Normalization: the plus and minus read-outs of an end split its Lambert half into two arcs that meet and
cover it, so their masses add to the half's whole mass for any antiderivative F of any density.  Half-turn:
a read-out's minus arc is its plus arc for the port turned half a turn (so each end's marginal is a half
whenever the spread is unchanged by a half-turn).  Order: the uniform average over clamping orders is
unchanged by relabelling the ends (end-swap symmetry).
-/
import Aylott.Medium

namespace Aylott.Laws
open Aylott

/-- Two adjacent arcs: their masses add. -/
theorem mass_adjacent (F : Int → Int) (a b c : Int) (hab : a ≤ b) (hbc : b ≤ c) :
    mass F (a, b) + mass F (b, c) = mass F (a, c) := by
  unfold mass
  simp only
  by_cases h1 : a < b <;> by_cases h2 : b < c <;> by_cases h3 : a < c <;> simp [h1, h2, h3] <;> try omega
  · have : b = c := by omega
    subst this; simp
  · have : a = b := by omega
    subst this; simp

/-- The plus arc of a port at offset d (0 <= d < 2q) and the minus arc (offset d - 2q, the port turned half a
turn and wrapped) tile the Lambert half [-q, q]: P(+) + P(-) is the half's whole mass. -/
theorem readouts_tile (F : Int → Int) (q d : Int) (_hq : 0 < q) (h0 : 0 ≤ d) (h1 : d < 2 * q) :
    mass F (overlap q d) + mass F (overlap q (d - 2 * q)) = mass F (-q, q) := by
  have e1 : overlap q d = (d - q, q) := by
    unfold overlap; simp only [Prod.mk.injEq]; constructor <;> omega
  have e2 : overlap q (d - 2 * q) = (-q, d - q) := by
    unfold overlap; simp only [Prod.mk.injEq]; constructor <;> omega
  rw [e1, e2, Int.add_comm]
  exact mass_adjacent F (-q) (d - q) q (by omega) (by omega)

/-- The same for an offset in the other half, -2q <= d < 0, whose minus arc is at d + 2q. -/
theorem readouts_tile' (F : Int → Int) (q d : Int) (hq : 0 < q) (h0 : -2 * q ≤ d) (h1 : d < 0) :
    mass F (overlap q d) + mass F (overlap q (d + 2 * q)) = mass F (-q, q) := by
  have := readouts_tile F q (d + 2 * q) hq (by omega) (by omega)
  rw [show d + 2 * q - 2 * q = d by omega] at this
  rw [Int.add_comm]; exact this

/-- Each arc is inside the Lambert half: a read-out never takes mass from outside its end's spread. -/
theorem overlap_inside (q d : Int) : -q ≤ (overlap q d).1 ∧ (overlap q d).2 ≤ q := by
  unfold overlap; simp only; constructor <;> omega

/-- Half-turn: the minus read-out of a port is the plus read-out of that port turned half a turn. -/
theorem minus_is_turned_plus (wrapF : Int → Int) (half anchor port : Int) :
    offsetWith wrapF half anchor port .minus = offsetWith wrapF half anchor (port + half) .plus := by
  simp only [offsetWith]; congr 1; omega

theorem Sign.flip_flip (s : Sign) : s.flip.flip = s := by cases s <;> rfl

theorem Sign.flip_ne (s : Sign) : s.flip ≠ s := by cases s <;> decide

/-- The two read-outs are the only ones, and each is the other's flip. -/
theorem Sign.both_eq (s : Sign) : Sign.both = [s, s.flip] ∨ Sign.both = [s.flip, s] := by
  cases s <;> simp [Sign.both, Sign.flip]

/-! ## Clamping orders (C4 iv) -/

theorem orders_two : orders [0, 1] = [[0, 1], [1, 0]] := by decide

/-- How many orders: n! for the strings (2!) and the four-leg junction (4!). -/
theorem orders_count_two : (orders (List.range 2)).length = 2 := by decide
theorem orders_count_four : (orders (List.range 4)).length = 2 * 3 * 4 := by decide

/-- Every order of the four-leg junction clamps each leg exactly once. -/
theorem orders_four_complete : ∀ o ∈ orders (List.range 4), o.length = 4 ∧ ∀ k < 4, k ∈ o := by decide

/-- The orders are all different, so the uniform average weighs each order once. -/
theorem orders_four_nodup : (orders (List.range 4)).Nodup := by decide

/-- End-swap symmetry: relabelling the ends maps the set of orders onto itself, so the order average does not
prefer any end.  For a string, and for every transposition of the four-leg junction's legs. -/
def relabel (a b : Nat) (k : Nat) : Nat := if k == a then b else if k == b then a else k

theorem end_swap_string :
    ∀ o ∈ orders (List.range 2), o.map (relabel 0 1) ∈ orders (List.range 2) := by decide

theorem leg_swap_junction :
    ∀ a < 4, ∀ b < 4, ∀ o ∈ orders (List.range 4), o.map (relabel a b) ∈ orders (List.range 4) := by decide

end Aylott.Laws
