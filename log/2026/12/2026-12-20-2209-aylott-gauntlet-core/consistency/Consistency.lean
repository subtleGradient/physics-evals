/-
Gauntlet A2 follow-up. Exact algebra in common integer mass units.
At a reference product basis every comparison mass is nonzero. Equal last-site
conditionals give one edge equation per single-sign change. No division by a
possibly zero candidate mass. Continuum geometry is a separate paper argument.
-/
namespace OrderConsistency
abbrev Cell := List Bool
abbrev Table := Cell → Int

inductive Edge : Cell → Cell → Prop
  | first (a b : Bool) (xs : Cell) : Edge (a :: xs) (b :: xs)
  | next (a : Bool) {xs ys : Cell} : Edge xs ys → Edge (a :: xs) (a :: ys)

def Ratio (P Q : Table) (x y : Cell) : Prop := P x * Q y = P y * Q x

theorem joinRatio (P Q : Table) (x y z : Cell) (middle : Q y ≠ 0)
    (left : Ratio P Q x y) (right : Ratio P Q y z) : Ratio P Q x z := by
  unfold Ratio at *
  apply Int.eq_of_mul_eq_mul_right middle
  calc
    P x * Q z * Q y = P x * Q y * Q z := by rw [Int.mul_assoc, Int.mul_comm (Q z), ← Int.mul_assoc]
    _ = P y * Q x * Q z := by rw [left]
    _ = P y * Q z * Q x := by rw [Int.mul_assoc, Int.mul_comm (Q x), ← Int.mul_assoc]
    _ = P z * Q y * Q x := by rw [right]
    _ = P z * Q x * Q y := by rw [Int.mul_assoc, Int.mul_comm (Q y), ← Int.mul_assoc]

/-- The fixed-length outcome cube is connected. Agreement along its edges
    propagates to all cell pairs, for any number of ends. -/
theorem cube (n : Nat) (P Q : Table) (support : ∀ x : Cell, x.length = n → Q x ≠ 0)
    (edges : ∀ x y : Cell, x.length = n → Edge x y → Ratio P Q x y)
    (x y : Cell) (hx : x.length = n) (hy : y.length = n) : Ratio P Q x y := by
  induction n generalizing P Q x y with
  | zero =>
    simp only [List.length_eq_zero_iff] at hx hy
    subst x; subst y; rfl
  | succ n ih =>
    cases x with
    | nil => simp at hx
    | cons a xs =>
      cases y with
      | nil => simp at hy
      | cons b ys =>
        apply joinRatio P Q _ (b :: xs) _ (support _ hx) (edges _ _ hx (.first a b xs))
        exact ih (fun t => P (b :: t)) (fun t => Q (b :: t))
          (fun _ h => support _ (congrArg Nat.succ h))
          (fun _ _ h e => edges _ _ (congrArg Nat.succ h) (.next b e))
          xs ys (Nat.succ.inj hx) (Nat.succ.inj hy)

/-- Sum the ratios against a common normalization list. -/
theorem sumRatio (P Q : Table) (x : Cell) (cells : List Cell)
    (h : ∀ y ∈ cells, Ratio P Q x y) :
    P x * (cells.map Q).sum = Q x * (cells.map P).sum := by
  induction cells with
  | nil => simp
  | cons y ys ih =>
    have h1 := h y (by simp)
    unfold Ratio at h1
    have h2 := ih (fun z hz => h z (by simp [hz]))
    simp only [List.map_cons, List.sum_cons, Int.mul_add]
    rw [h1, h2, Int.mul_comm (P y)]

theorem uniqueOnCube (n : Nat) (P Q : Table) (support : ∀ x : Cell, x.length = n → Q x ≠ 0)
    (edges : ∀ x y : Cell, x.length = n → Edge x y → Ratio P Q x y)
    (cells : List Cell) (size : ∀ y ∈ cells, y.length = n)
    (normalized : (cells.map P).sum = (cells.map Q).sum)
    (positive : (cells.map Q).sum ≠ 0) (x : Cell) (hx : x.length = n) : P x = Q x := by
  have h := sumRatio P Q x cells (fun y hy => cube n P Q support edges x y hx (size y hy))
  rw [normalized] at h
  exact Int.eq_of_mul_eq_mul_right positive h

/-- Transfer one prefix when changing the analyzer on the last leg.
    Equal totals and the edge equation fix both cells, even at a dark prefix. -/
theorem transfer (a b c d : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (total : a + b = c + d) (edge : a * d = b * c) : a = c ∧ b = d := by
  by_cases dark : c + d = 0
  · omega
  have eq : a * (c + d) = c * (c + d) := by
    conv => rhs; rw [← total]
    rw [Int.mul_add, Int.mul_add, edge, Int.mul_comm a c, Int.mul_comm b c]
  have := Int.eq_of_mul_eq_mul_right dark eq
  omega

#print axioms uniqueOnCube
#print axioms transfer
end OrderConsistency
