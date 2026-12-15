import Mathlib

/-!
# Static, spherically symmetric line elements and their Eddington–Robertson parameters

Eval-owned and theory-agnostic.  This file mirrors the capability
`gravity.static_metric` of `spec/capabilities.d/solar.yaml`: a theory supplies
the line element outside a non-rotating point mass,

    ds² = −A(w) c² dt² + B(w) dr² + C(w) r² (dθ² + sin²θ dφ²),      w = μ / (r c²),

in its own radial coordinate `r` (areal, isotropic, harmonic, …).  The
capability returns the deviations `A − 1`, `B − 1`, `C − 1`; here the three
functions themselves are the data.

What is **defined** here: the Eddington–Robertson parameters `gamma`, `beta`
as combinations of Taylor coefficients at `w = 0`, and the observable factors
built from them.

What is **proved** here (no `sorry`, standard axioms only):

* `gamma_reparam`, `beta_reparam`: both parameters are unchanged by every
  regular change of radial coordinate `r = ρ f(μ/(ρ c²))`, `f 0 = 1`;
* `toIsotropic`: the constant shift `r = ρ + σ μ/c²`, `σ = (B′(0) − C′(0))/2`,
  brings any regular, Newtonian-normalised line element to the isotropic
  post-Newtonian form `A = 1 − 2U + 2βU² + o(U²)`, `B = C = 1 + 2γU + o(U)` with
  exactly `γ = gamma`, `β = beta`;
* `IsIsotropicPPN.gamma_eq`, `.beta_eq`: on a line element already in that form
  the definitions return the `γ`, `β` written in it.

Together these say: `gamma` and `beta` are the textbook parameters, computed
without first changing coordinates.

What is **not** proved here: that light deflection, perihelion advance, … are
the stated multiples of their general-relativistic values.  Those are the
first-post-Newtonian results for geodesics of the isotropic form, the same ones
`pe/adapters/solar.py` uses; the factors below are definitions.  See
`formal/README.md`, "Next obligations".
-/

namespace PhysicsEvals

open Filter Topology

/-- A static, spherically symmetric line element
`−A(w) c² dt² + B(w) dr² + C(w) r² dΩ²` as functions of `w = μ/(r c²)`. -/
structure StaticMetric where
  /-- minus the time–time coefficient, in units of `c²` -/
  A : ℝ → ℝ
  /-- the radial coefficient -/
  B : ℝ → ℝ
  /-- the angular coefficient, in units of `r²` -/
  C : ℝ → ℝ

namespace StaticMetric

/-- Flat at infinity (`w = 0`), and `μ` is the Kepler-measured gravitational
parameter: `A = 1 − 2w + …`, so that slow bodies far away fall with `μ/r²`. -/
structure Normalised (m : StaticMetric) : Prop where
  A0 : m.A 0 = 1
  B0 : m.B 0 = 1
  C0 : m.C 0 = 1
  A1 : HasDerivAt m.A (-2) 0

/-- Enough smoothness at `w = 0` for the Taylor coefficients below to mean
something (`deriv` of a non-differentiable function is `0` by convention, so a
claim about `gamma` or `beta` is only meaningful together with this). -/
structure Regular (m : StaticMetric) : Prop where
  A1 : ∀ᶠ w in 𝓝 (0 : ℝ), DifferentiableAt ℝ m.A w
  A2 : DifferentiableAt ℝ (deriv m.A) 0
  B1 : DifferentiableAt ℝ m.B 0
  C1 : DifferentiableAt ℝ m.C 0

/-- Eddington–Robertson `γ`: half the first Taylor coefficient of `B`. -/
noncomputable def gamma (m : StaticMetric) : ℝ := deriv m.B 0 / 2

/-- Eddington–Robertson `β`, for a `Normalised` line element:
`(A″(0)/2 + B′(0) − C′(0)) / 2`. -/
noncomputable def beta (m : StaticMetric) : ℝ :=
  (deriv (deriv m.A) 0 / 2 + deriv m.B 0 - deriv m.C 0) / 2

/-! ## Computing the parameters from derivatives -/

/-- If `f′ = f'` near `x` and `f'` has derivative `f''` at `x`, then `f″(x) = f''`. -/
theorem deriv_deriv_eq_of_eventually {f f' : ℝ → ℝ} {f'' x : ℝ}
    (h1 : ∀ᶠ y in 𝓝 x, HasDerivAt f (f' y) y) (h2 : HasDerivAt f' f'' x) :
    deriv (deriv f) x = f'' := by
  have h : deriv f =ᶠ[𝓝 x] f' := h1.mono fun y hy => hy.deriv
  rw [h.deriv_eq]
  exact h2.deriv

section compute

variable {m : StaticMetric} {A' : ℝ → ℝ} {a₂ b₁ c₁ : ℝ}

theorem regular_of_hasDerivAt
    (hA : ∀ᶠ w in 𝓝 (0 : ℝ), HasDerivAt m.A (A' w) w) (hA' : HasDerivAt A' a₂ 0)
    (hB : HasDerivAt m.B b₁ 0) (hC : HasDerivAt m.C c₁ 0) : m.Regular where
  A1 := hA.mono fun _ hw => hw.differentiableAt
  A2 := hA'.differentiableAt.congr_of_eventuallyEq (hA.mono fun _ hy => hy.deriv)
  B1 := hB.differentiableAt
  C1 := hC.differentiableAt

theorem gamma_of_hasDerivAt (hB : HasDerivAt m.B b₁ 0) : m.gamma = b₁ / 2 := by
  unfold gamma; rw [hB.deriv]

theorem beta_of_hasDerivAt
    (hA : ∀ᶠ w in 𝓝 (0 : ℝ), HasDerivAt m.A (A' w) w) (hA' : HasDerivAt A' a₂ 0)
    (hB : HasDerivAt m.B b₁ 0) (hC : HasDerivAt m.C c₁ 0) :
    m.beta = (a₂ / 2 + b₁ - c₁) / 2 := by
  unfold beta; rw [deriv_deriv_eq_of_eventually hA hA', hB.deriv, hC.deriv]

end compute

/-! ## The isotropic post-Newtonian form -/

/-- The line element is in isotropic post-Newtonian form with parameters `γ`, `β`:
`A = 1 − 2U + 2βU² + o(U²)` and `B = C = 1 + 2γU + o(U)`.  In Cartesian-like
coordinates built on an isotropic radius this is the textbook
`g₀₀ = −(1 − 2U + 2βU²)`, `g_ij = (1 + 2γU) δ_ij`. -/
structure IsIsotropicPPN (m : StaticMetric) (γ β : ℝ) : Prop where
  normalised : m.Normalised
  regular : m.Regular
  A2 : deriv (deriv m.A) 0 = 4 * β
  B1 : HasDerivAt m.B (2 * γ) 0
  C1 : HasDerivAt m.C (2 * γ) 0

theorem IsIsotropicPPN.gamma_eq {m : StaticMetric} {γ β : ℝ} (h : m.IsIsotropicPPN γ β) :
    m.gamma = γ := by
  rw [gamma_of_hasDerivAt h.B1]; ring

theorem IsIsotropicPPN.beta_eq {m : StaticMetric} {γ β : ℝ} (h : m.IsIsotropicPPN γ β) :
    m.beta = β := by
  unfold beta; rw [h.A2, h.B1.deriv, h.C1.deriv]; ring

/-! ## Changes of radial coordinate -/

/-- The same line element in a new radial coordinate `ρ` with
`r = ρ f(U)`, `U = μ/(ρ c²)`.  Then `w = μ/(r c²) = U / f(U)`,
`dr = (f(U) − U f′(U)) dρ` (lemma `hasDerivAt_radius`) and `r² = f(U)² ρ²`. -/
noncomputable def reparam (m : StaticMetric) (f : ℝ → ℝ) : StaticMetric where
  A := fun u => m.A (u / f u)
  B := fun u => m.B (u / f u) * (f u - u * deriv f u) ^ 2
  C := fun u => m.C (u / f u) * f u ^ 2

/-- `d/dρ [ρ f(ℓ/ρ)] = f(U) − U f′(U)` at `U = ℓ/ρ` (`ℓ = μ/c²`): the Jacobian used in `reparam`. -/
theorem hasDerivAt_radius {f : ℝ → ℝ} {ℓ ρ : ℝ} (hρ : ρ ≠ 0) (hf : DifferentiableAt ℝ f (ℓ / ρ)) :
    HasDerivAt (fun ρ => ρ * f (ℓ / ρ)) (f (ℓ / ρ) - ℓ / ρ * deriv f (ℓ / ρ)) ρ := by
  have h1 : HasDerivAt (fun ρ : ℝ => ℓ / ρ) (-ℓ / ρ ^ 2) ρ := by
    have := (hasDerivAt_inv hρ).const_mul ℓ
    convert this using 1
    · ext x; simp [div_eq_mul_inv]
    · field_simp
  have h2 : HasDerivAt (fun ρ : ℝ => f (ℓ / ρ)) (deriv f (ℓ / ρ) * (-ℓ / ρ ^ 2)) ρ :=
    HasDerivAt.comp ρ hf.hasDerivAt h1
  have h3 := (hasDerivAt_id' ρ).mul h2
  convert h3 using 1
  field_simp
  ring

/-- A regular change of radial coordinate that is the identity far away. -/
structure RadialChange (f : ℝ → ℝ) : Prop where
  f0 : f 0 = 1
  f1 : ∀ᶠ u in 𝓝 (0 : ℝ), DifferentiableAt ℝ f u
  f2 : DifferentiableAt ℝ (deriv f) 0

namespace RadialChange

variable {f : ℝ → ℝ}

theorem eventually_ne (hf : RadialChange f) : ∀ᶠ u in 𝓝 (0 : ℝ), f u ≠ 0 := by
  have hc : ContinuousAt f 0 := hf.f1.self_of_nhds.continuousAt
  exact hc.eventually_ne (by rw [hf.f0]; exact one_ne_zero)

/-- `w = U / f(U)` has derivative `(f − U f′)/f²` near `U = 0`. -/
theorem hasDerivAt_w (hf : RadialChange f) :
    ∀ᶠ u in 𝓝 (0 : ℝ),
      HasDerivAt (fun u => u / f u) ((f u - u * deriv f u) / f u ^ 2) u := by
  filter_upwards [hf.f1, hf.eventually_ne] with u hu hne
  have := (hasDerivAt_id' u).div hu.hasDerivAt hne
  convert this using 1
  ring

/-- The Jacobian factor `f − U f′` has derivative `0` at `U = 0`. -/
theorem hasDerivAt_jac (hf : RadialChange f) :
    HasDerivAt (fun u => f u - u * deriv f u) 0 0 := by
  have h := hf.f1.self_of_nhds.hasDerivAt.sub ((hasDerivAt_id' (0 : ℝ)).mul hf.f2.hasDerivAt)
  convert h using 1
  ring

/-- `dw/dU = (f − U f′)/f²` has derivative `−2 f′(0)` at `U = 0`. -/
theorem hasDerivAt_w' (hf : RadialChange f) :
    HasDerivAt (fun u => (f u - u * deriv f u) / f u ^ 2) (-2 * deriv f 0) 0 := by
  have hd : HasDerivAt (fun u => f u ^ 2) (2 * deriv f 0) 0 := by
    have := hf.f1.self_of_nhds.hasDerivAt.pow 2
    convert this using 1
    simp [hf.f0]
  have h := hf.hasDerivAt_jac.div hd (by simp [hf.f0])
  convert h using 1
  simp [hf.f0]

end RadialChange

section reparam

variable {m : StaticMetric} {f : ℝ → ℝ}

theorem reparam_hasDerivAt_B (hm : m.Regular) (hf : RadialChange f) :
    HasDerivAt (m.reparam f).B (deriv m.B 0) 0 := by
  have hw := hf.hasDerivAt_w.self_of_nhds
  have hB : HasDerivAt m.B (deriv m.B 0) ((fun u => u / f u) 0) := by
    simpa using hm.B1.hasDerivAt
  have h1 := HasDerivAt.comp (0 : ℝ) hB hw
  have h2 := h1.mul (hf.hasDerivAt_jac.pow 2)
  convert h2 using 1
  · rfl
  · simp [hf.f0]

theorem reparam_hasDerivAt_C (hm : m.Regular) (hn : m.Normalised) (hf : RadialChange f) :
    HasDerivAt (m.reparam f).C (deriv m.C 0 + 2 * deriv f 0) 0 := by
  have hw := hf.hasDerivAt_w.self_of_nhds
  have hC : HasDerivAt m.C (deriv m.C 0) ((fun u => u / f u) 0) := by
    simpa using hm.C1.hasDerivAt
  have h1 := HasDerivAt.comp (0 : ℝ) hC hw
  have h2 := h1.mul (hf.f1.self_of_nhds.hasDerivAt.pow 2)
  convert h2 using 1
  · rfl
  · simp [hf.f0, hn.C0]

/-- Near `U = 0` the derivative of `A(U/f(U))` is `A′(w) · dw/dU`. -/
theorem reparam_hasDerivAt_A (hm : m.Regular) (hf : RadialChange f) :
    ∀ᶠ u in 𝓝 (0 : ℝ), HasDerivAt (m.reparam f).A
      (deriv m.A (u / f u) * ((f u - u * deriv f u) / f u ^ 2)) u := by
  have hw0 : Tendsto (fun u => u / f u) (𝓝 0) (𝓝 0) := by
    have := hf.hasDerivAt_w.self_of_nhds.continuousAt
    simpa [ContinuousAt] using this
  filter_upwards [hf.hasDerivAt_w, hw0.eventually hm.A1] with u hu hA
  have h := HasDerivAt.comp u hA.hasDerivAt hu
  exact h

theorem reparam_hasDerivAt_A' (hm : m.Regular) (hn : m.Normalised) (hf : RadialChange f) :
    HasDerivAt (fun u => deriv m.A (u / f u) * ((f u - u * deriv f u) / f u ^ 2))
      (deriv (deriv m.A) 0 + 4 * deriv f 0) 0 := by
  have hw := hf.hasDerivAt_w.self_of_nhds
  have hA2 : HasDerivAt (deriv m.A) (deriv (deriv m.A) 0) ((fun u => u / f u) 0) := by
    simpa using hm.A2.hasDerivAt
  have h1 := HasDerivAt.comp (0 : ℝ) hA2 hw
  have h2 := h1.mul hf.hasDerivAt_w'
  convert h2 using 1
  · rfl
  · simp [hf.f0, hn.A1.deriv]
    ring

theorem reparam_normalised (hm : m.Regular) (hn : m.Normalised) (hf : RadialChange f) :
    (m.reparam f).Normalised where
  A0 := by simp [reparam, hn.A0]
  B0 := by simp [reparam, hn.B0, hf.f0]
  C0 := by simp [reparam, hn.C0, hf.f0]
  A1 := by
    have := (reparam_hasDerivAt_A hm hf).self_of_nhds
    convert this using 1
    simp [hf.f0, hn.A1.deriv]

theorem reparam_regular (hm : m.Regular) (hn : m.Normalised) (hf : RadialChange f) :
    (m.reparam f).Regular :=
  regular_of_hasDerivAt (reparam_hasDerivAt_A hm hf) (reparam_hasDerivAt_A' hm hn hf)
    (reparam_hasDerivAt_B hm hf) (reparam_hasDerivAt_C hm hn hf)

/-- `γ` does not depend on the choice of radial coordinate. -/
theorem gamma_reparam (hm : m.Regular) (hf : RadialChange f) :
    (m.reparam f).gamma = m.gamma := by
  rw [gamma_of_hasDerivAt (reparam_hasDerivAt_B hm hf)]; rfl

/-- `β` does not depend on the choice of radial coordinate. -/
theorem beta_reparam (hm : m.Regular) (hn : m.Normalised) (hf : RadialChange f) :
    (m.reparam f).beta = m.beta := by
  rw [beta_of_hasDerivAt (reparam_hasDerivAt_A hm hf) (reparam_hasDerivAt_A' hm hn hf)
    (reparam_hasDerivAt_B hm hf) (reparam_hasDerivAt_C hm hn hf)]
  unfold beta; ring

end reparam

/-! ## Reaching the isotropic form -/

/-- The constant radial shift, in units of `μ/c²`, that makes the spatial part
isotropic to first order: `r = ρ + σ μ/c²`, i.e. `r = ρ (1 + σ U)`. -/
noncomputable def isoShift (m : StaticMetric) : ℝ := (deriv m.B 0 - deriv m.C 0) / 2

theorem radialChange_shift (σ : ℝ) : RadialChange (fun u => 1 + σ * u) where
  f0 := by simp
  f1 := Eventually.of_forall fun u => by fun_prop
  f2 := by
    have : deriv (fun u : ℝ => 1 + σ * u) = fun _ => σ := by
      ext u; simp
    rw [this]; fun_prop

/-- **Justification of the definitions.**  After the shift `r = ρ + isoShift · μ/c²`
a regular, Newtonian-normalised line element is in isotropic post-Newtonian form,
and the `γ`, `β` that appear in it are `gamma` and `beta`. -/
theorem toIsotropic {m : StaticMetric} (hm : m.Regular) (hn : m.Normalised) :
    (m.reparam fun u => 1 + m.isoShift * u).IsIsotropicPPN m.gamma m.beta := by
  have hf := radialChange_shift m.isoShift
  have hf' : deriv (fun u : ℝ => 1 + m.isoShift * u) 0 = m.isoShift := by simp
  refine ⟨reparam_normalised hm hn hf, reparam_regular hm hn hf, ?_, ?_, ?_⟩
  · rw [deriv_deriv_eq_of_eventually (reparam_hasDerivAt_A hm hf) (reparam_hasDerivAt_A' hm hn hf),
      hf']
    unfold beta isoShift; ring
  · have := reparam_hasDerivAt_B hm hf
    convert this using 1
    unfold gamma; ring
  · have := reparam_hasDerivAt_C hm hn hf
    convert this using 1
    rw [hf']; unfold gamma isoShift; ring

/-! ## The formulas used by the harness adapter

`pe/adapters/solar.py` (`_expansion`) reads `γ` and `β` off a numerically sampled
line element with formulas that do not assume `A′(0) = −2`.  With
`dA = a₁x + a₂x² + …`, `dB = b₁x + …`, `dC = c₁x + …` it uses
`γ = −b₁/a₁` and `β = γ + (2a₂ + a₁c₁)/a₁²`.  On a Newtonian-normalised line
element these are `gamma` and `beta`. -/

/-- `−b₁/a₁`, as in `pe/adapters/solar.py`. -/
noncomputable def adapterGamma (m : StaticMetric) : ℝ := -deriv m.B 0 / deriv m.A 0

/-- `γ + (2a₂ + a₁c₁)/a₁²`, as in `pe/adapters/solar.py` (`2a₂ = A″(0)`). -/
noncomputable def adapterBeta (m : StaticMetric) : ℝ :=
  m.adapterGamma + (deriv (deriv m.A) 0 + deriv m.A 0 * deriv m.C 0) / deriv m.A 0 ^ 2

theorem adapterGamma_eq {m : StaticMetric} (hn : m.Normalised) : m.adapterGamma = m.gamma := by
  unfold adapterGamma gamma; rw [hn.A1.deriv]; ring

theorem adapterBeta_eq {m : StaticMetric} (hn : m.Normalised) : m.adapterBeta = m.beta := by
  unfold adapterBeta adapterGamma beta; rw [hn.A1.deriv]; ring

end StaticMetric

/-! ## Claims and observable factors -/

/-- What a theory claims about its line element, as rationals (so that the
claim can be printed and compared with what its implementation returns). -/
structure PPNClaim where
  gamma : ℚ
  beta : ℚ
  deriving Repr

/-- The obligation: the line element is regular and Newtonian-normalised, and
its Eddington–Robertson parameters are the claimed rationals. -/
structure StaticMetric.SatisfiesPPN (m : StaticMetric) (c : PPNClaim) : Prop where
  normalised : m.Normalised
  regular : m.Regular
  gamma_eq : m.gamma = (c.gamma : ℝ)
  beta_eq : m.beta = (c.beta : ℝ)

/-- A convenient way to discharge `SatisfiesPPN`: supply the first derivative of
`A` near `0`, its derivative at `0`, and the derivatives of `B` and `C` at `0`. -/
theorem StaticMetric.satisfiesPPN_of_hasDerivAt {m : StaticMetric} {c : PPNClaim}
    {A' : ℝ → ℝ} {a₂ b₁ c₁ : ℝ}
    (hA0 : m.A 0 = 1) (hB0 : m.B 0 = 1) (hC0 : m.C 0 = 1)
    (hA : ∀ᶠ w in 𝓝 (0 : ℝ), HasDerivAt m.A (A' w) w) (hA'0 : A' 0 = -2)
    (hA' : HasDerivAt A' a₂ 0) (hB : HasDerivAt m.B b₁ 0) (hC : HasDerivAt m.C c₁ 0)
    (hγ : b₁ / 2 = (c.gamma : ℝ)) (hβ : (a₂ / 2 + b₁ - c₁) / 2 = (c.beta : ℝ)) :
    m.SatisfiesPPN c where
  normalised := ⟨hA0, hB0, hC0, by simpa [hA'0] using hA.self_of_nhds⟩
  regular := StaticMetric.regular_of_hasDerivAt hA hA' hB hC
  gamma_eq := by rw [StaticMetric.gamma_of_hasDerivAt hB, hγ]
  beta_eq := by rw [StaticMetric.beta_of_hasDerivAt hA hA' hB hC, hβ]

/-- The three metric functions as rational functions of a rational argument.
Computable: this is what `EmitClaims.lean` evaluates and `crosscheck.py` compares
with the numbers a theory's implementation returns for `gravity.static_metric`. -/
structure RatMetric where
  A : ℚ → ℚ
  B : ℚ → ℚ
  C : ℚ → ℚ

/-- The rational functions `q` compute the line element `m` at every rational `w`. -/
def StaticMetric.ComputedBy (m : StaticMetric) (q : RatMetric) : Prop :=
  ∀ w : ℚ, m.A w = q.A w ∧ m.B w = q.B w ∧ m.C w = q.C w

section factors

variable {K : Type*} [DivisionRing K]

/-- Periapsis advance per orbit in units of `6π μ / (c² a (1 − e²))`. -/
def perihelionFactor (γ β : K) : K := (2 + 2 * γ - β) / 3

/-- Deflection of light by a mass in units of `4 μ / (c² b)`. -/
def deflectionFactor (γ : K) : K := (1 + γ) / 2

/-- Gravitational (Shapiro) time delay in units of its `γ = 1` value. -/
def shapiroFactor (γ : K) : K := (1 + γ) / 2

/-- Geodetic precession in units of `(3/2) μ v / (c² r²)`. -/
def geodeticFactor (γ : K) : K := (1 + 2 * γ) / 3

/-- Nordtvedt parameter `η = 4β − γ − 3` (for theories without preferred-frame
or preferred-location effects; otherwise further terms appear). -/
def nordtvedtEta (γ β : K) : K := 4 * β - γ - 3

end factors

/-! The factors computed in `ℚ` from a claim are the factors of the line element. -/

section cast

variable {m : StaticMetric} {c : PPNClaim}

theorem StaticMetric.SatisfiesPPN.perihelionFactor_eq (h : m.SatisfiesPPN c) :
    perihelionFactor m.gamma m.beta = ((perihelionFactor c.gamma c.beta : ℚ) : ℝ) := by
  rw [h.gamma_eq, h.beta_eq]; simp [perihelionFactor]

theorem StaticMetric.SatisfiesPPN.deflectionFactor_eq (h : m.SatisfiesPPN c) :
    deflectionFactor m.gamma = ((deflectionFactor c.gamma : ℚ) : ℝ) := by
  rw [h.gamma_eq]; simp [deflectionFactor]

theorem StaticMetric.SatisfiesPPN.shapiroFactor_eq (h : m.SatisfiesPPN c) :
    shapiroFactor m.gamma = ((shapiroFactor c.gamma : ℚ) : ℝ) := by
  rw [h.gamma_eq]; simp [shapiroFactor]

theorem StaticMetric.SatisfiesPPN.geodeticFactor_eq (h : m.SatisfiesPPN c) :
    geodeticFactor m.gamma = ((geodeticFactor c.gamma : ℚ) : ℝ) := by
  rw [h.gamma_eq]; simp [geodeticFactor]

theorem StaticMetric.SatisfiesPPN.nordtvedtEta_eq (h : m.SatisfiesPPN c) :
    nordtvedtEta m.gamma m.beta = ((nordtvedtEta c.gamma c.beta : ℚ) : ℝ) := by
  rw [h.gamma_eq, h.beta_eq]; simp [nordtvedtEta]

end cast

end PhysicsEvals
