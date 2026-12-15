import Mathlib

/-!
# The weak-field acceleration relation

Eval-owned and theory-agnostic.  Mirrors the capability that asks: where
ordinary matter alone would give the centripetal acceleration `g_bar`, what
acceleration `g_obs` is observed?  A theory with one acceleration scale `a₀`
answers with a response function `ν`:

    g_obs = ν(g_bar / a₀) · g_bar.

Two limits are named here.  They are properties a theory may claim and must
then prove; they are not imposed on every theory.

* `NewtonianLimit ν`: `ν(y) → 1` as `y → ∞` (high accelerations: `g_obs/g_bar → 1`);
* `DeepLimit ν`: `ν(y) √y → 1` as `y → 0⁺` (low accelerations:
  `g_obs / √(g_bar a₀) → 1`, flat rotation curves with `v⁴ = G M a₀`).

`observedAcceleration_div_sqrt` proves that the second limit, as stated for `ν`,
is the statement about `g_obs / √(g_bar a₀)`.
-/

namespace PhysicsEvals

open Filter Topology

/-- `g_obs = ν(g_bar / a₀) · g_bar`. -/
noncomputable def observedAcceleration (ν : ℝ → ℝ) (a₀ gbar : ℝ) : ℝ := ν (gbar / a₀) * gbar

/-- `ν → 1` at high acceleration. -/
def NewtonianLimit (ν : ℝ → ℝ) : Prop := Tendsto ν atTop (𝓝 1)

/-- `ν(y) √y → 1` at low acceleration. -/
def DeepLimit (ν : ℝ → ℝ) : Prop := Tendsto (fun y => ν y * Real.sqrt y) (𝓝[>] 0) (𝓝 1)

/-- A response with both limits. -/
structure IsWeakFieldResponse (ν : ℝ → ℝ) : Prop where
  newtonian : NewtonianLimit ν
  deep : DeepLimit ν

/-- `g_obs / √(g_bar a₀) = ν(y) √y` with `y = g_bar / a₀`. -/
theorem observedAcceleration_div_sqrt (ν : ℝ → ℝ) {a₀ gbar : ℝ} (ha : 0 < a₀) (hg : 0 < gbar) :
    observedAcceleration ν a₀ gbar / Real.sqrt (gbar * a₀)
      = ν (gbar / a₀) * Real.sqrt (gbar / a₀) := by
  unfold observedAcceleration
  have h1 : Real.sqrt (gbar * a₀) = Real.sqrt gbar * Real.sqrt a₀ := Real.sqrt_mul hg.le a₀
  have h2 : Real.sqrt (gbar / a₀) = Real.sqrt gbar / Real.sqrt a₀ := Real.sqrt_div hg.le a₀
  have h3 : gbar = Real.sqrt gbar * Real.sqrt gbar := (Real.mul_self_sqrt hg.le).symm
  have hsg : Real.sqrt gbar ≠ 0 := (Real.sqrt_pos.mpr hg).ne'
  have hsa : Real.sqrt a₀ ≠ 0 := (Real.sqrt_pos.mpr ha).ne'
  rw [h1, h2]
  field_simp
  nth_rewrite 1 [h3]
  ring

end PhysicsEvals
