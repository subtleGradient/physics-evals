import Std

/- Algebra of the midpoint test, applied to bounded response residuals.
   The real geometry, the existence of the supremum and its interpretation
   as a model constraint are separate analytical arguments. -/
namespace Midpoint

def UnitArg (t : Rat) := 0 ≤ t ∧ t ≤ 1

/-- An absolute uniform bound d on the residual immediately improves to
    d/2 + ε when each endpoint midpoint identity holds to ε. -/
theorem tighten (r : Rat → Rat) (d ε : Rat)
    (bound : ∀ t, UnitArg t → -d ≤ r t ∧ r t ≤ d)
    (mid : ∀ t, UnitArg t → ∀ k : Rat, k = 0 ∨ k = 1 →
      -ε ≤ r ((k+t)/2) - r t/2 ∧ r ((k+t)/2) - r t/2 ≤ ε)
    (x : Rat) (hx : UnitArg x) : -(d/2+ε) ≤ r x ∧ r x ≤ d/2+ε := by
  obtain ⟨k, hk, h⟩ : ∃ k : Rat, (k = 0 ∨ k = 1) ∧ UnitArg (2*x-k) := by
    unfold UnitArg at hx
    by_cases lo : 2*x ≤ 1
    · exact ⟨0, .inl rfl, by unfold UnitArg; grind⟩
    · exact ⟨1, .inr rfl, by unfold UnitArg; grind⟩
  have a := bound _ h
  have b := mid _ h _ hk
  rw [show (k + (2*x-k))/2 = x by grind] at b
  grind only

#print axioms tighten
end Midpoint
