/-
Structural laws of the medium. The arc identities use the definitions in Aylott/Medium.lean at integer
grid angles. The chain argument uses integer weights and exact conditional probabilities as fractions.
These theorems do not certify Float execution.

Normalization: the plus and minus read-outs tile the Lambert half. Half-turn: a port's minus read-out
is its plus read-out after a half turn. Order: whenever each local split has the conditional weight
ratio, multiplying along any path gives the same leaf odds, including zeros.
-/
import Aylott.Medium

namespace Aylott.Laws
open Aylott

/-- Two adjacent arcs: their masses add. -/
theorem mass_adjacent (F : Int → Int) (a b c : Int) (hab : a ≤ b) (hbc : b ≤ c) :
    mass F (a, b) + mass F (b, c) = mass F (a, c) := by
  by_cases h : a = b <;> by_cases k : b = c <;> simp [mass, h, k]
  simp [show a < b by omega, show b < c by omega, show a < c by omega]
  omega

/-- The plus arc of a port at offset d (0 <= d < 2q) and the minus arc (offset d - 2q, the port turned half a
turn and wrapped) tile the Lambert half [-q, q]: P(+) + P(-) is the half's whole mass. -/
theorem readouts_tile (F : Int → Int) (q d : Int) (_hq : 0 < q) (h0 : 0 ≤ d) (h1 : d < 2 * q) :
    mass F (overlap q d) + mass F (overlap q (d - 2 * q)) = mass F (-q, q) := by
  have e1 : overlap q d = (d - q, q) := by
    simp only [overlap, Prod.mk.injEq]; constructor <;> omega
  have e2 : overlap q (d - 2 * q) = (-q, d - q) := by
    simp only [overlap, Prod.mk.injEq]; constructor <;> omega
  rw [e1, e2, Int.add_comm]
  exact mass_adjacent F _ _ _ (by omega) (by omega)

/-- The same for an offset in the other half, -2q <= d < 0, whose minus arc is at d + 2q. -/
theorem readouts_tile' (F : Int → Int) (q d : Int) (hq : 0 < q) (h0 : -2 * q ≤ d) (h1 : d < 0) :
    mass F (overlap q d) + mass F (overlap q (d + 2 * q)) = mass F (-q, q) := by
  simpa [Int.add_comm] using readouts_tile F q (d + 2 * q) hq (by omega) (by omega)

/-- Each arc is inside the Lambert half: a read-out never takes mass from outside its end's spread. -/
theorem overlap_inside (q d : Int) : -q ≤ (overlap q d).1 ∧ (overlap q d).2 ≤ q := by
  simp only [overlap]; constructor <;> omega

/-- Half-turn: the minus read-out of a port is the plus read-out of that port turned half a turn. -/
theorem minus_is_turned_plus (wrapF : Int → Int) (half anchor port : Int) :
    offsetWith wrapF half anchor port .minus = offsetWith wrapF half anchor (port + half) .plus := by
  simp only [offsetWith]; congr 1; omega

theorem Sign.flip_flip (s : Sign) : s.flip.flip = s := by cases s <;> rfl

theorem Sign.flip_ne (s : Sign) : s.flip ≠ s := by cases s <;> decide

/-- The two read-outs are the only ones, and each is the other's flip. -/
theorem Sign.both_eq (s : Sign) : Sign.both = [s, s.flip] ∨ Sign.both = [s.flip, s] := by
  cases s <;> simp [Sign.both, Sign.flip]

/-! ## Clamping paths -/

/-- A path from weight x to weight y accumulating a fraction p/q. Each step
contributes a/b. These algebraic identities need no probability bounds on the
fractions. At a dark prefix a zero child is compatible with any split. -/
inductive Path : Int → Int → Int → Int → Prop where
  | done (x) : Path x x 1 1
  | step {x y z a b p q} : 0 < b → x * a = y * b → Path y z p q → Path x z (a * p) (b * q)

theorem Path.telescope {x y p q} (h : Path x y p q) : x * p = y * q := by
  induction h with
  | done => rfl
  | step _ e _ ih => rw [← Int.mul_assoc, e, Int.mul_right_comm, ih, Int.mul_right_comm, Int.mul_assoc]

/-- Common initial and final weights force equal probabilities across orders.
The local ratio and common endpoints are hypotheses supplied by the geometry. -/
theorem Path.sameLeaf {x y p q r s} (hx : x ≠ 0) (a : Path x y p q) (b : Path x y r s) :
    p * s = r * q := by
  apply Int.eq_of_mul_eq_mul_left hx
  rw [← Int.mul_assoc, a.telescope, Int.mul_right_comm, ← b.telescope, Int.mul_assoc]

end Aylott.Laws
