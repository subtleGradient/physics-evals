/-
Exact algebra for the one-stretch argument. This file proves the integer
steps after Fourier projection, not the projection or continuum analysis.
Run with lake env lean from theories/aylott. No Mathlib.
-/
namespace OneStretch

/-- The imaginary part at an oblique setting. P/M are unnormalized along/across
    weights and D/E are transported squared lengths. The common factor K is
    proportional to ab sin(2β). All denominators have been cleared. -/
theorem forcedWeight (P M D E K : Int) (nonzero : K ≠ 0)
    (cancel : K * (P * E) = K * (M * D)) :
    P * (D + E) = (P + M) * D := by
  rw [Int.mul_add, Int.add_mul, Int.eq_of_mul_eq_mul_left nonzero cancel]

/-- Remove an unchanged local-first contribution from two weighted records.
    This is also valid for signed, unnormalized counts in any fixed bin. -/
theorem isolateDriven (localPart remote baseline weight : Int) (positive : weight > 0)
    (blind : localPart + weight * remote = localPart + weight * baseline) :
    remote = baseline := by
  exact Int.eq_of_mul_eq_mul_left (by omega : weight ≠ 0) (Int.add_left_cancel blind)

/-- At the π/8 fixture gap D with cos D = −1/3, the cosine addition rule
    gives this recurrence for z n = 2 · 3^n · cos(nD). -/
def z : Nat → Int
  | 0 => 2
  | 1 => -2
  | n+2 => -2 * z (n+1) - 9 * z n

theorem residue (n : Nat) : z (n+1) % 3 = 1 := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [z]
    omega

/-- For any positive frequency n+1, equality with the first mode after
    clearing denominators is possible only for frequency one. -/
theorem noAlias (n : Nat) (same : z (n+1) = -2 * (3:Int)^n) : n = 0 := by
  have h := residue n
  cases n with
  | zero => rfl
  | succ n =>
    rw [same, Int.pow_succ] at h
    omega

#print axioms forcedWeight
#print axioms isolateDriven
#print axioms noAlias

end OneStretch
