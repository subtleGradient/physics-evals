/-
Exact finite-grid counterpart of the two-port midpoint argument.
The physical preparation and the circular-port argument supply the midpoint premise.
Neither is inferred from data here. Integer mass units avoid rounding and division.
-/
namespace Aylott.Midpoint

def Near (d x : Int) : Prop := -d ≤ x ∧ x ≤ d

/-- If every site's doubled discrepancy is within d of another discrepancy,
a uniform bound shrinks to d. The next site need not be distinct. -/
theorem shrink {α : Type} (D : α → Prop) (E : α → Int) (d : Int)
    (step : ∀ i, D i → ∃ j, D j ∧ Near d (2 * E i - E j))
    (m : Nat) (bound : ∀ i, D i → Near (d + m) (E i)) : ∀ i, D i → Near d (E i) := by
  induction m with
  | zero => simpa using bound
  | succ m ih =>
    apply ih
    intro i hi
    obtain ⟨j, hj, e⟩ := step i hi
    have b := bound j hj
    unfold Near at *
    constructor <;> omega

def Grid (n i : Int) : Prop := 0 ≤ i ∧ i ≤ n

/-- At every integer midpoint, twice the measured mass differs from the sum
of the endpoint masses by at most d. The mass differs from its straight
line by at most d everywhere, including grids of odd length. -/
theorem stable (n : Int) (hn : 0 < n) (f : Int → Int) (zero : f 0 = 0)
    (range : ∀ i, Grid n i → 0 ≤ f i ∧ f i ≤ f n)
    (d : Int) (hd : 0 ≤ d)
    (mid : ∀ x i y, Grid n x → Grid n i → Grid n y → x + y = 2 * i →
      Near d (2 * f i - (f x + f y))) :
    ∀ i, Grid n i → Near (n * d) (n * f i - i * f n) := by
  let E (i : Int) := n * f i - i * f n
  have h : 0 ≤ n := by omega
  have scale (x : Int) (e : Near d x) : Near (n * d) (n * x) := by
    have lo := Int.mul_le_mul_of_nonneg_left e.1 h
    rw [Int.mul_neg] at lo
    exact ⟨lo, Int.mul_le_mul_of_nonneg_left e.2 h⟩
  apply shrink (Grid n) E (n * d) _ (n * f n).toNat
  · intro i hi
    have a := range i hi
    have b := Int.mul_nonneg h a.1
    have c := Int.mul_le_mul_of_nonneg_left a.2 h
    have r : 0 ≤ f n := by omega
    have u := Int.mul_nonneg hi.1 r
    have v := Int.mul_le_mul_of_nonneg_right hi.2 r
    have w := Int.mul_nonneg h hd
    unfold E Near
    constructor <;> omega
  · intro i hi
    have left : 0 ≤ i := hi.1
    have right : i ≤ n := hi.2
    by_cases low : 2 * i ≤ n
    · have hj : Grid n (2 * i) := ⟨by omega, low⟩
      refine ⟨2 * i, hj, ?_⟩
      have e := scale _ (mid 0 i (2 * i) ⟨by omega, h⟩ hi hj (by omega))
      rw [zero, Int.zero_add, Int.mul_sub] at e
      unfold E
      rw [Int.mul_sub, Int.mul_left_comm 2 n, ← Int.mul_assoc 2 i]
      unfold Near at *
      constructor <;> omega
    · have hj : Grid n (2 * i - n) := ⟨by omega, by omega⟩
      refine ⟨2 * i - n, hj, ?_⟩
      have e := scale _ (mid (2 * i - n) i n hj hi ⟨h, by omega⟩ (by omega))
      rw [Int.mul_sub, Int.mul_add] at e
      unfold E
      rw [Int.mul_sub, Int.mul_left_comm 2 n, ← Int.mul_assoc 2 i, Int.sub_mul]
      unfold Near at *
      constructor <;> omega

/-- Exact midpoint consistency forces the endpoint ratio at every grid point. -/
theorem linear (n : Int) (hn : 0 < n) (f : Int → Int) (zero : f 0 = 0)
    (range : ∀ i, Grid n i → 0 ≤ f i ∧ f i ≤ f n)
    (mid : ∀ x i y, Grid n x → Grid n i → Grid n y → x + y = 2 * i →
      2 * f i = f x + f y) (i : Int) (hi : Grid n i) : n * f i = i * f n := by
  have e := stable n hn f zero range 0 (by omega) (by
    intro x k y hx hk hy h
    rw [mid x k y hx hk hy h]
    unfold Near
    constructor <;> omega) i hi
  unfold Near at e
  omega

/-- Complete the arbitrary-force step. For entry weights [[x,0],[y,*]],
let p,q,r be the masses of ++,+−,−+. Assume the two marginals already
follow their weight ratios (total weight n, total mass m). Alignment
eliminates q. The last split a/b on column + is then fixed when x+y > 0.
The cross-product equality remains true on a null column. -/
theorem complete {n m x y p q r a b : Int} (hm : m ≠ 0)
    (row : n * (p + q) = x * m) (col : n * (p + r) = (x + y) * m)
    (dark : q = 0) (last : a * (p + r) = p * b) : a * (x + y) = x * b := by
  rw [dark, Int.add_zero] at row
  apply Int.eq_of_mul_eq_mul_right hm
  rw [Int.mul_assoc, ← col, Int.mul_left_comm, last, ← Int.mul_assoc, row, Int.mul_right_comm]

#print axioms shrink
#print axioms stable
#print axioms linear
#print axioms complete
end Aylott.Midpoint
