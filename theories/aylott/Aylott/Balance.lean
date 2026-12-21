/-
# Exact balance for the two maximal Aylott strings

Contributed by the owner, Tom Aylott. Checked by every `lake build` (imported from `Main.lean`).

What it proves, on the integer grid (the angle circle has 4q grid units; F is any integer
cumulative mass, M = mass F (-q,q)), for the ideal Psi-minus and Psi-plus strings, using the
project's overlap, mass, offsetWith and tiling theorems from `Aylott/Laws.lean`:

- `bothBalanced`: in the order-averaged joint law, every row and column is 2M² out of 4M², for
  every pair of settings, every sign, every resolution and every F: each end is half and half and neither
  distant setting enters (the antipodal half-turn symmetry does the work).
- `ordersAgree`: if F is odd (a reflection-symmetric density) the two clamping orders give the
  same joint law cell by cell, before any averaging.
- `scanJoint`: for Psi-minus with settings 0 and q+d, the ++ cell is 2M·(F d − F(−q)), i.e. the
  correlation scan reads out the cumulative hidden-phase distribution. Within this family the
  correlation curve determines the density, so the cos² curve forces the Lambert |cos| density.

Numerators are kept exact: an ordered pair has denominator 2M², the equal mixture of the two
orders 4M²; no division rounds. Scope: the integer analogue of the two orders in `stringCircle`.
It says nothing about IEEE Float equality or the generic phasor implementation, and does not
cover the stretch (non-maximal strings) or the junction (GHZ).

The `#print axioms` lines at the end are the axiom audit; each build prints that only
`propext` and `Quot.sound` are used.
-/
import Aylott.Laws

namespace Aylott.Balance
open Aylott.Laws

def wrapGrid (q x : Int) := (x + 2*q) % (4*q) - 2*q
def whole (F : Int → Int) (q : Int) := mass F (-q,q)
def arc (F : Int → Int) (q x : Int) := mass F (overlap q (wrapGrid q x))

variable (F : Int → Int) (q : Int)

/-- A half-turn exchanges complementary arcs, even at the wrap boundary. -/
theorem complement (hq : 0 < q) (x : Int) :
    arc F q x + arc F q (x + 2*q) = whole F q := by
  have lo := Int.emod_nonneg x (show 4*q ≠ 0 by omega)
  have hi := Int.emod_lt_of_pos x (show 0 < 4*q by omega)
  have turn : wrapGrid q (x + 2*q) = x % (4*q) - 2*q := by
    unfold wrapGrid
    rw [show x + 2*q + 2*q = x + 4*q by omega, Int.add_emod_right]
  unfold arc whole
  rw [turn, Int.add_comm]
  by_cases h : x % (4*q) < 2*q
  · have hw : wrapGrid q x = x % (4*q) - 2*q + 2*q := by
      unfold wrapGrid
      rw [← Int.emod_add_emod x (4*q) (2*q), Int.emod_eq_of_lt (by omega) (by omega)]
      omega
    rw [hw]
    exact readouts_tile' F q _ hq (by omega) (by omega)
  · have hw : wrapGrid q x = x % (4*q) - 2*q - 2*q := by
      unfold wrapGrid
      rw [← Int.emod_add_emod x (4*q) (2*q),
          ← Int.sub_emod_right (x % (4*q) + 2*q) (4*q),
          Int.emod_eq_of_lt (by omega) (by omega)]
      omega
    rw [hw]
    exact readouts_tile F q _ hq (by omega) (by omega)

def atPort (p : Int) : Sign → Int
  | .plus => p
  | .minus => p + 2*q

def readMass (anchor port : Int) (s : Sign) :=
  mass F (overlap q (offsetWith (wrapGrid q) (2*q) anchor port s))

theorem asArc (a p : Int) (s : Sign) :
    readMass F q a p s = arc F q (atPort q p s - a) := by
  cases s <;> simp only [readMass, offsetWith, arc, atPort, Int.add_zero]
  rw [show p - a + 2*q = p + 2*q - a by omega]

theorem bothPorts (hq : 0 < q) (a p : Int) :
    readMass F q a p .plus + readMass F q a p .minus = whole F q := by
  simp only [asArc, atPort]
  rw [show p + 2*q - a = p - a + 2*q by omega]
  exact complement F q hq _

theorem oppositeAnchors (hq : 0 < q) (a b p : Int) (s : Sign)
    (h : b = a + 2*q ∨ b = a - 2*q) :
    readMass F q a p s + readMass F q b p s = whole F q := by
  rw [asArc, asArc]
  rcases h with h | h
  · rw [Int.add_comm, show atPort q p s - a = atPort q p s - b + 2*q by omega]
    exact complement F q hq _
  · rw [show atPort q p s - b = atPort q p s - a + 2*q by omega]
    exact complement F q hq _

/-- With equal weights on opposite axes, either first sign has mass M out of 2M. -/
def first (x : Int) (s : Sign) :=
  readMass F q 0 x s + readMass F q (2*q) x s

theorem firstBalanced (hq : 0 < q) (x : Int) (s : Sign) :
    first F q x s = whole F q :=
  oppositeAnchors F q hq 0 (2*q) x s (by left; omega)

/-- Integer versions of StringKind.transport and StringKind.back. -/
def drive (k : StringKind) (reverse : Bool) (x : Int) :=
  match k with
  | .psiMinus => if reverse then x - 2*q else x + 2*q
  | .psiPlus => 2*q - x

/-- x is the first end, y the driven end. -/
def ordered (k : StringKind) (reverse : Bool) (x y : Int) (s t : Sign) :=
  first F q x s * readMass F q (drive q k reverse (atPort q x s)) y t

variable (hq : 0 < q) (k : StringKind) (rev : Bool) (x y : Int)
include hq

theorem firstMarginal (s : Sign) :
    ordered F q k rev x y s .plus + ordered F q k rev x y s .minus =
      whole F q * whole F q := by
  unfold ordered
  rw [← Int.mul_add, bothPorts F q hq, firstBalanced F q hq]

/-- Both types of transport preserve antipodal pairs, in either direction. -/
theorem drivenMarginal (t : Sign) :
    ordered F q k rev x y .plus t + ordered F q k rev x y .minus t =
      whole F q * whole F q := by
  unfold ordered
  rw [firstBalanced F q hq, firstBalanced F q hq, ← Int.mul_add]
  rw [oppositeAnchors F q hq (drive q k rev (atPort q x .plus)) (drive q k rev (atPort q x .minus)) y t (by
    cases k <;> cases rev <;> simp [drive, atPort] <;> omega)]

def joint (s t : Sign) :=
  ordered F q k false x y s t + ordered F q k true y x t s

/-- Every row and column is 2M² out of 4M². This holds for all angles,
    signs and grid resolutions, for any F. Neither distant setting enters. -/
theorem bothBalanced (s : Sign) :
    (joint F q k x y s .plus + joint F q k x y s .minus =
        2 * (whole F q * whole F q)) ∧
    (joint F q k x y .plus s + joint F q k x y .minus s =
        2 * (whole F q * whole F q)) := by
  unfold joint
  have a := firstMarginal F q hq k false x y s
  have b := drivenMarginal F q hq k true y x s
  have c := firstMarginal F q hq k true y x s
  have d := drivenMarginal F q hq k false x y s
  constructor <;> omega

/-- An odd cumulative function (the symmetry of sine) makes the readout
    even in the offset. Both endpoints at the wrap cut give the empty arc. -/
theorem reflected (odd : ∀ z, F (-z) = -F z) (z : Int) :
    arc F q (-z) = arc F q z := by
  have lo := Int.emod_nonneg (z + 2*q) (show 4*q ≠ 0 by omega)
  have hi := Int.emod_lt_of_pos (z + 2*q) (show 0 < 4*q by omega)
  have flip : wrapGrid q (-z) = wrapGrid q z ∨
              wrapGrid q (-z) = -wrapGrid q z := by
    unfold wrapGrid
    rw [show -z + 2*q = 4*q - (z + 2*q) by omega,
        ← Int.sub_emod_emod (4*q) (z + 2*q) (4*q)]
    by_cases h : (z + 2*q) % (4*q) = 0
    · left
      rw [h, Int.sub_zero, Int.emod_self]
    · right
      rw [Int.emod_eq_of_lt (by omega) (by omega)]
      omega
  unfold arc
  rcases flip with h | h
  · rw [h]
  · rw [h]
    let d := wrapGrid q z
    have mirror : overlap q (-d) = (-(overlap q d).2, -(overlap q d).1) := by
      unfold overlap
      simp only [Prod.mk.injEq]
      constructor <;> omega
    rw [mirror]
    unfold mass
    simp only [d, odd]
    split <;> split <;> omega

/-- Order equality concerns every cell of the joint law. It is stronger
    than fairness of either end and is checked before any averaging. -/
theorem ordersAgree (odd : ∀ z, F (-z) = -F z) (s t : Sign) :
    ordered F q k false x y s t = ordered F q k true y x t s := by
  unfold ordered
  rw [firstBalanced F q hq, firstBalanced F q hq, asArc, asArc]
  cases k
  · simp only [drive, Bool.false_eq_true, ↓reduceIte]
    rw [show atPort q x s - (atPort q y t - 2*q) =
          -(atPort q y t - (atPort q x s + 2*q)) by omega,
        reflected F q hq odd]
  · simp only [drive]
    rw [show atPort q x s - (2*q - atPort q y t) =
          atPort q y t - (2*q - atPort q x s) by omega]


/-- For the ideal Psi-minus string choose phase settings 0 and q+d.
    The ++ cell measures the cumulative profile from -q through d.
    M is the mass of the entire half, so dividing by 2M² gives P(++). -/
theorem scanCell (d : Int) (lo : -q ≤ d) (hi : d ≤ q) :
    ordered F q .psiMinus false 0 (q+d) .plus .plus =
      whole F q * (F d - F (-q)) := by
  unfold ordered
  rw [firstBalanced F q hq, asArc]
  simp only [drive, atPort, Bool.false_eq_true, ↓reduceIte, Int.zero_add]
  have w : wrapGrid q (q + d - 2*q) = d - q := by
    unfold wrapGrid
    rw [Int.emod_eq_of_lt (by omega) (by omega)]
    omega
  have o : overlap q (d-q) = (-q,d) := by
    unfold overlap
    simp only [Prod.mk.injEq]
    constructor <;> omega
  unfold arc
  rw [w, o]
  by_cases e : d = -q
  · subst d
    simp [mass]
  · have h : -q < d := by omega
    simp [mass, h]

/-- This relation holds for the order average if the profile is odd. -/
theorem scanJoint (odd : ∀ z, F (-z) = -F z) (d : Int) (lo : -q ≤ d) (hi : d ≤ q) :
    joint F q .psiMinus 0 (q+d) .plus .plus =
      2 * (whole F q * (F d - F (-q))) := by
  unfold joint
  rw [← ordersAgree F q hq .psiMinus 0 (q+d) odd, scanCell F q hq d lo hi]
  omega

end Aylott.Balance

#print axioms Aylott.Balance.bothBalanced
#print axioms Aylott.Balance.ordersAgree
#print axioms Aylott.Balance.scanJoint
