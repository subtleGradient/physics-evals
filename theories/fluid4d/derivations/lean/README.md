# Lean checks of the fluid derivations

Machine-checked statements of the algebraic and analytic steps that
[fluid4d](../../README.md) and its two failed predecessors,
[fluid3d-sink](../../../fluid3d-sink/README.md) and
[fluid3d-river](../../../fluid3d-river/README.md), rely on.
Lean 4.35.0 with Mathlib at the revision pinned in `lakefile.toml` (the same pin as the
Asymmetric Metric-Tensor repository, so that its offline build can be reused).

    ./check.sh              # build, then audit the axioms of every declaration
    ./check.sh --selftest   # first show that the audit rejects a hidden sorry and a hidden axiom

No theorem here uses `sorry` or any axiom beyond Lean's three (`propext`, `Classical.choice`,
`Quot.sound`). `check.sh` verifies that with Lean's own `collectAxioms` over every declaration
of the library, not only the named ones, and fails otherwise.

## Read this first: what is not here

**The central step of fluid4d is cited, not checked.** Postulates P1–P3 lead to Einstein's
equations through Lovelock's theorem (1971). Nothing in this directory proves that theorem,
uses it, or depends on it. Everything fluid4d takes over from general relativity (perihelion,
light deflection, gravitational waves, binary pulsars) is outside as well. So is the statement
in P7 that the only stable correction at the next order is ℓ²R².

What is here are the steps around that core: the algebra of the two failed drafts, what P5,
P6, P7 and P8 imply once their standard field-theory formulas are granted, the identity behind
"defects are curvature", and the kinematics of the null tests. Each theorem's docstring names
the line of the README or module that uses it and the inputs it takes for granted. The full
list of unformalized steps is [below](#not-formalized-and-why).

A checked theorem says that a conclusion follows from stated hypotheses. It does not say that
the hypotheses describe nature. The response function of P6, the pressure of P5 and the
capillarity of P8 are postulates of the model; nothing here derives them, and none of these
theorems is evidence for the model.

## How to read the statements

- All quantities are real numbers. `μ` stands for the product *GM*.
- Three Lean conventions can make a false-looking statement true: `x / 0 = 0`, `√x = 0` for
  negative `x`, and `deriv f x = 0` where `f` is not differentiable. They are handled as
  follows. Every statement that mentions `deriv` is proved from a `HasDerivAt` lemma in the same
  file, which asserts differentiability together with the value. Positivity and
  non-vanishing hypotheses are written out (`0 < r`, `c ^ 2 - v ^ 2 ≠ 0`, ...). Where a physically
  natural hypothesis turned out not to be needed for the identity, it was dropped and the
  docstring says so (`OneFluid.conservation_law`, `Galaxies.critical_acceleration_tie`).
- Statements are of three kinds, and the table says which: **exact** (an identity),
  **bound** (a two-sided inequality at finite values), **limit** (`Filter.Tendsto`). Where a
  README says "to leading order", the theorem is a bound or a limit with the correction
  written out, not an identity.
- The definitions that appear in statements are few and are plain formulas: `Galaxies.nu`,
  `OneFluid.pressure`, `Inflation.potential`, `Lorentz.qSq`, `Lorentz.anisotropy`,
  `Atom.radialLaplacian`, `Vacuum.minkowski`, `Vacuum.boost`, `Vacuum.perfectFluid`,
  `Incompatibility.leviCivita`, `inc`, `linRicci`, `linScalar`, `linEinstein`, `partial2`.
  Those that could be rigged have a theorem saying they are what their names say:
  `Vacuum.boost_preserves_minkowski`, `Incompatibility.leviCivita_spec`,
  `Incompatibility.linScalar_eq_trace`.

## Claims and theorems

Theorem names are relative to the namespace `Fluid4D`; `River.x` is in `Fluid4D/River.lean`.
The statements that carry most of the physics are in bold.

### fluid3d-sink

| claim in its README | theorem | what is proved | kind |
|---|---|---|---|
| S2: the inflow `√(2GM/r)` is "the speed of free fall from rest at infinity" | `River.inflow_is_free_fall_from_rest` | *v*²/2 − *GM*/*r* = 0 at every *r* > 0; *v* → 0 as *r* → ∞ | exact, limit |
| S3: "(v·∇)v = −GM/r², Newton's law" | **`River.inflow_acceleration_is_newton`** (derivative: `inflow_hasDerivAt`) | *v* d*v*/d*r* = −*GM*/*r*² | exact |
| S4: "light ... travels at c relative to it" | `River.river_null_rays` | the form vanishes exactly on d*r*/d*T* = *c* − *v* and −(*c* + *v*) | exact |
| table: the acoustic metric "for S2 is the Schwarzschild geometry in Painlevé–Gullstrand form" | **`River.river_form_diagonal`**, **`River.river_is_schwarzschild`**, `River.river_shift_unique`, `River.river_wrong_sign_not_diagonal`, `River.inflow_reaches_c_at_horizon` | −*c*²d*T*² + (d*r* + *v* d*T*)² with d*T* = d*t* + *v*/(*c*² − *v*²) d*r* equals −(*c*² − *v*²)d*t*² + *c*²/(*c*² − *v*²) d*r*²; for *v* = √(2*GM*/*r*) that is the Schwarzschild form; the shift is the only one that diagonalizes, sign included; *v* = *c* at *r* = 2*GM*/*c*². The *t*–*r* part only: the angular part is untouched by the substitution | exact |
| table: "perihelion advance: zero; S3 is exactly Newton's inverse-square law" | `River.inflow_acceleration_is_newton` | the acceleration only; that a Newtonian orbit does not precess is not formalized | exact |
| table: "motion through the fluid: detectable at order (v/c)²" | **`Lorentz.anisotropy_tendsto_rigid`**, `Lorentz.rigid_anisotropy_order`, `Lorentz.round_trip_parallel`, `Lorentz.round_trip_perpendicular` | for rigid rods and absolute time the two-way anisotropy is √(1 − *b*²) − (1 − *b*²), strictly between (*b*²/2)√(1 − *b*²) and *b*²/2 | limit, bound |
| table: light deflection, Shapiro delay, shadow take "the full Einstein values" | not formalized | consequence of the geometry being Schwarzschild (null geodesics); standard, long | |
| table: zero redshift, zero gyroscope precession, longitudinal waves at speed *c* | not formalized | the README asserts these from the draft's kinematics without a calculation that could be checked | |

### fluid3d-river

| claim in its README | theorem | what is proved | kind |
|---|---|---|---|
| R1: the same inflow | as above | | |
| table: "motion through the fluid: undetectable" | **`Lorentz.anisotropy_from_round_trips`**, **`Lorentz.anisotropy_vanishes_for_one_cone`**, `Lorentz.two_way_speeds`, `Lorentz.one_minus_qSq`, `Lorentz.anisotropy_as_computed`, `Lorentz.doppler_product` | from the two round trips, with matter contracted and slowed by √(1 − *b*²/*r*²), the laboratory reads two-way speeds *c q*² and *c q*, *q*² = (1 − *b*²)/(1 − *b*²/*r*²), and their difference is *c*(*q* − *q*²); it is 0 at *r* = 1; the two forms used in the code agree; the two-laser product rule. Only these two null tests; the contraction itself is assumed | exact |
| table: "the acoustic metric of the inflow ... is the Schwarzschild geometry" | `River.river_is_schwarzschild` | as above | exact |
| "does not conserve a fluid of uniform density (div v = −(3/2) v/r ≠ 0)" | **`River.inflow_divergence_negative`** (derivative: `inflow_flux_hasDerivAt`) | −(1/*r*²) d(*r*²*v*)/d*r* = −(3/2) *v*/*r* < 0 | exact |
| "a density ∝ r^(−3/2) would conserve it" | `River.steady_density_of_inflow` | equal flux ρ*r*²*v* through two spheres iff ρ *r*√*r* is the same on both | exact |
| "then the wave speed and the conformal factor of the acoustic metric are no longer constant" | not formalized | needs an equation of state the draft does not give | |
| table: Einstein values for perihelion, deflection, Shapiro, redshift, geodetic precession, shadow; longitudinal polarization | not formalized | geodesics of the Schwarzschild geometry; standard, long | |

### fluid4d

| claim | theorem | what is proved | kind |
|---|---|---|---|
| P1–P3 row: Lovelock's theorem gives Einstein's equations | **cited, not checked** | | |
| P1–P3 row: "curvature stiffness 1/κ = c⁴/8πG (a force, 4.8 × 10⁴² N)" | `Vacuum.curvature_stiffness_value` | 4.80 × 10⁴² < *c*⁴/(8π*G*) < 4.82 × 10⁴² with *c* = 299792458, *G* = 6.6743 × 10⁻¹¹ | bound |
| P1–P3 row: waves are transverse, two polarizations, speed *c*; a longitudinal mode only at the next order, massive | not formalized | linearized general relativity and its *R*² extension; cited | |
| P2 row: "A medium whose stress is proportional to its metric has no rest frame" | **`Vacuum.no_rest_frame_iff`**, `Vacuum.metric_stress_invariant`, `Vacuum.boosted_perfectFluid`, `OneFluid.ground_state_is_lambda` | a multiple of η is invariant under every Lorentz transformation; a boost leaves diag(ρ, *p*, *p*, *p*) unchanged iff ρ + *p* = 0 (otherwise the momentum density is γ²β(ρ + *p*)); the ground state of P5 has ρ + *p* = 0. Special relativity only; that the ground state of P1–P3 has this stress rests on Lovelock | exact |
| P2 row: "Motion through it is undetectable" (null tests, `modules/lorentz.py`) | `Lorentz.anisotropy_vanishes_for_one_cone`, `Lorentz.doppler_product` | the two null tests with formulas, for one light cone. That all excitations share one cone is P4, a postulate | exact |
| P4 | nothing to check | a postulate | |
| P5: "an equilibrium P′(X₀) = 0"; script 02: ρ = −*P*₀ + *P*₂*X*₀²(4ε + 3ε²), *p* = *P*₀ + *P*₂*X*₀²ε² | `OneFluid.equilibrium`, `OneFluid.energy_density`, `OneFluid.pressure_near_equilibrium` | for *P* = *P*₀ + *P*₂(*X* − *X*₀)², *X* = *X*₀(1 + ε), with *P*′ computed as a derivative | exact |
| script 02: *c*ₛ² = *P*′/(*P*′ + 2*XP*″) = ε/(2 + 3ε) | `OneFluid.sound_speed`, `OneFluid.sound_speed_is_dp_drho` | the quoted formula, and that it equals (d*p*/dε)/(dρ/dε) | exact |
| script 02: "P′(X) √X a³ = const ⇒ ε √(1+ε) = ε₁/a³" | `OneFluid.conservation_law` | the two are equivalent, ε₁ = *K*/(2*P*₂*X*₀√*X*₀) | exact |
| P5 row: "energy density ρ_Λ + ρ_m a⁻³ to relative accuracy ε/4" | **`OneFluid.excitation_scales_as_matter`** (inequality: `charge_vs_energy`) | ρ_m *a*⁻³ ≤ ρ − ρ_Λ ≤ (1 + ε/4) ρ_m *a*⁻³ with ρ_m = 4*P*₂*X*₀²ε₁, and ε ≤ ε₁/*a*³ | bound |
| P5 row: "The expansion history is that of flat ΛCDM in the limit ε → 0"; `modules/cosmology.py` | `OneFluid.matter_term_vs_lcdm` | with today's excitation energy normalized to Ω_m, the matter term at scale factor *a* agrees with Ω_m *a*⁻³ up to the factors 1 + ε₀/4 and 1 + ε/4 | bound |
| script 02, checks (1) and (3): pressureless near equilibrium, radiation-like far from it | `OneFluid.excitation_equation_of_state`, `OneFluid.far_from_equilibrium_is_radiation`, `OneFluid.charge_strictMonoOn` | *w* = ε/(4 + 3ε), 0 < *w* < ε/4, *w* < 1/3; *w* and *c*ₛ² → 1/3 as ε → ∞; ε is determined by *a* | exact, bound, limit |
| P6; `response` in `modules/medium.py`: "1 for y >> 1 (Newton), y^-1/2 for y << 1" | **`Galaxies.sqrt_mul_nu_bounds`**, `Galaxies.nu_tendsto_one_atTop`, `Galaxies.sqrt_mul_nu_tendsto_one`, `Galaxies.nu_gt_one`, `Galaxies.nu_strictAntiOn` | 1 < √*y* ν(*y*) < 1 + √*y* for all *y* > 0; ν → 1 at infinity; √*y* ν → 1 at 0⁺; ν > 1 and strictly decreasing | bound, limit |
| `boosted` in `modules/medium.py` | `Galaxies.boosted_bounds`, `Galaxies.boosted_deep_regime` | *g*_N < *g*, √(*g*_N *a*₀) < *g* < *g*_N + √(*g*_N *a*₀); *g*/√(*g*_N *a*₀) → 1 as *g*_N → 0⁺ | bound, limit |
| `excess` in `modules/medium.py`; `modules/dynamics.py`: "pulls, by g_N exp(-sqrt(g_N / a0)) well inside the crossover" | `Galaxies.excess_over_newton` | *g* − *g*_N = *g*_N e^(−√*y*)/(1 − e^(−√*y*)), between *g*_N e^(−√*y*) and that times 1 + 1/√*y* | exact, bound |
| P6 row: "the baryonic Tully–Fisher relation" | **`Galaxies.tully_fisher`**, `Galaxies.rotation_speed_bounds` | around a point mass √(*GM a*₀) < *v*² < √(*GM a*₀) + *GM*/*r* at every radius; *v*⁴ → *GM a*₀ as *r* → ∞ | bound, limit |
| P6: "a₀ = c²√(Λ/3)/2π", the coincidence *a*₀ ≈ *cH*₀/2π "written with the medium's equilibrium tension instead of the Hubble rate (a factor √(1 − Ω_m) = 0.84)"; `modules/medium.py` | `Galaxies.critical_acceleration_tie`, `Galaxies.tie_factor_value` | with Λ = 3(1 − Ω_m)*H*₀²/*c*² the tie is *c H*₀ √(1 − Ω_m)/(2π); 0.839 < √(1 − 0.295) < 0.840. The tie itself, 1/2π included, is a postulate | exact, bound |
| `modules/dynamics.py`: "The equilibrium tension of the medium pushes" | `Vacuum.tension_pushes` | Φ = −*GM*/*r* − Λ*c*²*r*²/6 gives −*GM*/*r*² + (1 − Ω_m)*H*₀² *r* | exact |
| P7; `modules/cosmology.py`: ε and η as functions of *x* = e^(√(2/3) φ) | **`Inflation.slow_roll_parameters`**, `Inflation.tilt_and_tensor_ratio` | for *V* = *V*₀(1 − e^(−√(2/3) φ))², from its derivatives; then 1 − *n*ₛ = 8(*x* + 1)/(3(*x* − 1)²), *r* = 64/(3(*x* − 1)²) | exact |
| `modules/cosmology.py`: *N* = (3/4)[(*x* − ln *x*) − (*x*_end − ln *x*_end)], *x*_end = 1 + 2/√3 | `Inflation.efolds_integral`, `Inflation.efolds_antiderivative`, `Inflation.end_of_inflation`, `Inflation.efolds_strictMonoOn` | ∫ *V*/*V*′ dφ has that value; ε = 1 exactly at *x* = 1 + 2/√3; *x* − ln *x* is strictly increasing on *x* ≥ 1, so *x*(*N*) is unique | exact |
| P7 row: "to leading order n_s = 1 − 2/N, r = 12/N²" | `Inflation.tilt_and_tensor_ratio_in_efolds`, `Inflation.tilt_and_tensor_ratio_limits` | with *N* = (3/4)*x*: 1 − *n*ₛ = (2/*N*)(1 + 3/4*N*)/(1 − 3/4*N*)², *r* = (12/*N*²)/(1 − 3/4*N*)², both above the leading terms, and *N*(1 − *n*ₛ) → 2, *N*²*r* → 12 | exact, bound, limit |
| P7 row: "at N = 55 give 0.9650 and 0.0035" | not formalized | a numerical root of *x* − ln *x* = const; the formulas it is put into are checked | |
| P8; `modules/atomic.py`: "the ground state does not flow: it is held up by the capillary pressure alone" | **`Atom.madelung_static_exponential_iff`** | for a fluid at rest with √ρ = e^(−κ*r*): −(ħ²/2*m*)∇²√ρ/√ρ − *k*/*r* = *E* at every *r* > 0 iff κ = *mk*/ħ² and *E* = −*mk*²/(2ħ²) | exact |
| `modules/atomic.py`: *E*ₙ for *n* = 2 | `Atom.madelung_static_2s` | a second static state, (1 − κ*r*) e^(−κ*r*) with κ = *mk*/(2ħ²), has *E* = −*mk*²/(2·2²ħ²) | exact |
| P8 row: "−μc²(Zα)²/2n²" for every *n* | `Atom.circular_orbit_levels`, `Atom.hydrogenic_levels` | **Bohr's circular-orbit shortcut only**: force balance and circulation *n h*/*m* give *E* = −*mk*²/(2*n*²ħ²); with *k* = *Z*αħ*c*, −*mc*²(*Z*α)²/(2*n*²). This is not a state of the Madelung fluid for any *n* (see the file header) | exact |
| script 01: "inc(e)_ij = G_ij[δ + 2e] to first order" | **`Incompatibility.incompatibility_eq_linearized_einstein`**, `Incompatibility.incompatibility_eq_linearized_einstein_field` | ε_ikl ε_jmn ∂_k∂_m e_ln equals the textbook linearized Einstein tensor of *h* = 2*e*: for every array of second derivatives with the two symmetries, and for *C*² symmetric fields on ℝ³. That the textbook expression is the linearization of the Einstein tensor is **not** proved here; the sympy script does that part | exact |
| script 01, docstring: "no defects is flat" | `Incompatibility.incompatibility_of_compatible_strain`, `Incompatibility.incompatibility_divergence_free` | a strain that derives from a displacement has zero incompatibility; the incompatibility is divergence-free. The converse (zero incompatibility implies a displacement) is not formalized | exact |
| script 03 (choice of the response function) | not formalized | a fit to data, not a derivation | |

## Not formalized, and why

1. **Lovelock's theorem** (P1–P3 imply Einstein's equations with a cosmological constant).
   Cited. A formalization needs tensor calculus on manifolds and the classification of
   divergence-free second-order tensors; far out of scope.
2. **Everything fluid4d borrows from general relativity**: the gravity and dynamics packs,
   gravitational waves and their polarizations, the Schwarzschild–de Sitter solution (only the
   Newtonian limit of its potential is differentiated, in `Vacuum.tension_pushes`).
3. **That ℓ²R² is the only stable correction at the next order, and that it is one massive
   scalar** (P7); **that R + ℓ²R² is a scalar field with the potential used in
   `Inflation.lean`**; **the slow-roll formulas** *n*ₛ = 1 − 6ε + 2η, *r* = 16ε, d*N*/dφ = *V*/*V*′.
   Cited; the file header lists them as inputs.
4. **The field theory behind P5**: that the shift-symmetry charge density in a Friedmann
   universe is *P*′(*X*)√*X*, that ρ = 2*XP*′ − *P*, that *c*ₛ² = *P*′/(*P*′ + 2*XP*″). Standard
   k-essence formulas (Scherrer 2004), taken as inputs; and the truncation of *P*(*X*) at second
   order, which is the model's "near equilibrium".
5. **P6 itself.** The form of ν and the tie of *a*₀ to Λ are postulates. The theorems say what
   follows from them.
6. **P8 beyond two static states**: the levels *n* ≥ 3 and the states with flow, that there
   are no other bound-state energies, the reduction of two bodies to the reduced mass, the
   equivalence of the Madelung equations with quantized circulation to Schrödinger's equation,
   and the size of the neglected relativistic terms, (*Z*α)².
7. **The linearization of the Einstein tensor** from Christoffel symbols (see the row for
   script 01), and the converse of the compatibility statement.
8. **Geodesics**: that the river or Schwarzschild geometry gives the Einstein values of
   perihelion advance, deflection, Shapiro delay, redshift, geodetic precession and shadow; and
   that the time shift d*T* = d*t* + *v*/(*c*² − *v*²) d*r* is the differential of a function (it is,
   because the coefficient depends on *r* only).
9. **The contraction of moving matter** in `Lorentz.lean` (rods shorter and clocks slower by
   √(1 − *b*²/*r*²)) is the meaning given to "matter is made of waves with limiting speed *r c*";
   it is assumed, and the other observables of the Lorentz pack (electron anisotropy, photon
   time of flight, Eötvös parameter, polarization content) are not formalized.
10. **Numbers**: only 4.8 × 10⁴² N and √(1 − Ω_m) = 0.84 are checked. The value of *a*₀, the numerical solution for
    *n*ₛ and *r* at *N* = 55, and every comparison with data belong to the evals, not to Lean.

## What the formalization changed

Stating the steps exactly forced these corrections, all applied by the theory's author:

1. **fluid3d-river**: "the inflow does not conserve the fluid" held only for a fluid of uniform
   density, which the draft did not state. A density ∝ *r*^(−3/2) conserves it
   (`River.steady_density_of_inflow`). The README now says so.
2. **`modules/atomic.py`**: the docstring gave "circulation *n h*/*m*" as the reason for *E*ₙ.
   That is Bohr's model. In the Madelung fluid of P8 the ground state does not flow
   (`Atom.madelung_static_exponential_iff`) and *n* is not a circulation number. The docstring
   was rewritten and P8 was added to the README.
3. **P5**: "the expansion history is that of flat ΛCDM" is a limit, not an identity. The
   excitation energy exceeds ρ_m *a*⁻³ by a factor between 1 and 1 + ε/4
   (`OneFluid.excitation_scales_as_matter`). The README now gives the accuracy.
4. **P7**: *n*ₛ = 1 − 2/*N* and *r* = 12/*N*² are leading order in 1/*N*. The exact slow-roll
   values are larger in |1 − *n*ₛ| and *r* at fixed (3/4)*x*
   (`Inflation.tilt_and_tensor_ratio_in_efolds`), and *N* is not (3/4)*x* but
   (3/4)[(*x* − ln *x*) − (*x*_end − ln *x*_end)] (`Inflation.efolds_integral`). The module now uses
   the full expressions (0.9650 and 0.0035 at *N* = 55 instead of 0.9636 and 0.0040).
5. **P7 prose** (not a Lean result; noticed while stating the inputs): relabelling invariance
   allows two quadratic invariants, *R*² and the square of the Weyl tensor. It is stability
   that selects *R*². The README now says so.
6. **A sign in the working notes**: for the *in*flow form (d*r* + *v* d*T*)² the diagonalizing
   shift is d*T* = d*t* + *v*/(*c*² − *v*²) d*r*; the opposite sign leaves a cross term
   (`River.river_shift_unique`, `River.river_wrong_sign_not_diagonal`). No README was affected.

## Files

| file | content | theorems named by `check.sh` |
|---|---|---|
| `Fluid4D/River.lean` | the river geometry; the inflow as a velocity field | 10 |
| `Fluid4D/OneFluid.lean` | P5: one fluid as Λ plus matter | 12 |
| `Fluid4D/Galaxies.lean` | P6: the response function, the acceleration law, the tie of *a*₀ | 12 |
| `Fluid4D/Inflation.lean` | P7: slow roll on the *R*² potential | 8 |
| `Fluid4D/Atom.lean` | P8: two static Madelung states; Bohr's shortcut | 4 |
| `Fluid4D/Vacuum.lean` | P2: no rest frame; the stiffness; the push of the tension | 5 |
| `Fluid4D/Lorentz.lean` | the two-way speed of light; the two-laser resonance | 10 |
| `Fluid4D/Incompatibility.lean` | script 01: incompatibility and linearized curvature | 5 |
| `Audit.lean` | the axiom audit (not part of the library) | |
| `check.sh` | build, audit, text scan; optional self-test of the audit | |

## Building

**Offline, on the machine where this was written.** `./check.sh` needs nothing else. It puts
Lean 4.35.0 on `PATH` from `~/lean-env.sh` if it is not there, and links `.lake/packages` to the
packages that the Asymmetric Metric-Tensor repository's offline setup already built
(`~/Uploads/02_asymmetric-tensor-repo/lake/packages`; override with `FLUID4D_LAKE_PACKAGES`).
Those packages are used read-only: when this repository's `tools/landrun` is present the build
runs under Landlock with write access to this directory and `/tmp` only, and `lake` completes
under that restriction, so it writes nothing there. The script checks that the linked Mathlib
is at the pinned revision. It takes the lock `/tmp/lean-heavy.lock` while Lean runs. A cold
build takes about two and a half minutes on four cores (each file imports all of Mathlib,
which costs about ten seconds per file); with everything built, about half a minute.

**With a network.** `lake exe cache get && ./check.sh`. The manifest pins every dependency.

**What `check.sh` checks** is in its header. In short: `lake build --wfail` (no errors, no
warnings); `Audit.lean`, which walks over every declaration of every `Fluid4D.*` module,
generated and private ones included, and fails if the library declares an axiom or if any
declaration depends on `sorryAx` or on an axiom outside the three; `#print axioms` for each
theorem named above; and a text scan for `sorry`, `axiom`, `native_decide` and similar.
`--selftest` plants a theorem that rests on a private `sorry`, then one that rests on a private
axiom, and requires the audit to reject each by name.

Last run:

    $ ./check.sh --selftest
    [check] sandbox: landrun; lake can write only under /home/model/physics-evals/theories/fluid4d/derivations/lean and /tmp
    [check] lean 4.35.0; Mathlib aa35a481e5f0cdb3b04a899ead15d6ca7305a624
    [check] selftest 1: audit rejects a theorem resting on: private theorem hidden : (2 : ℝ) + 2 = 5 := by sorry
    [check] selftest 2: audit rejects a theorem resting on: private axiom hidden : (2 : ℝ) + 2 = 5
    [check] Build completed successfully (9063 jobs).
    AUDIT_OK: 215 declarations (198 theorems, generated ones included) in modules Fluid4D.*; the library declares no axiom; every declaration rests on a subset of propext, Classical.choice, Quot.sound
    'Fluid4D.River.river_form_diagonal' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.River.river_shift_unique' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.River.river_wrong_sign_not_diagonal' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.River.river_is_schwarzschild' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.River.river_null_rays' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.River.inflow_reaches_c_at_horizon' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.River.inflow_is_free_fall_from_rest' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.River.inflow_acceleration_is_newton' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.River.inflow_divergence_negative' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.River.steady_density_of_inflow' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.OneFluid.equilibrium' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.OneFluid.energy_density' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.OneFluid.pressure_near_equilibrium' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.OneFluid.ground_state_is_lambda' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.OneFluid.sound_speed' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.OneFluid.sound_speed_is_dp_drho' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.OneFluid.conservation_law' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.OneFluid.excitation_scales_as_matter' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.OneFluid.matter_term_vs_lcdm' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.OneFluid.excitation_equation_of_state' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.OneFluid.far_from_equilibrium_is_radiation' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.OneFluid.charge_strictMonoOn' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Galaxies.nu_gt_one' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Galaxies.nu_strictAntiOn' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Galaxies.nu_tendsto_one_atTop' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Galaxies.sqrt_mul_nu_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Galaxies.sqrt_mul_nu_tendsto_one' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Galaxies.boosted_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Galaxies.excess_over_newton' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Galaxies.boosted_deep_regime' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Galaxies.rotation_speed_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Galaxies.tully_fisher' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Galaxies.critical_acceleration_tie' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Galaxies.tie_factor_value' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Atom.circular_orbit_levels' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Atom.hydrogenic_levels' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Atom.madelung_static_exponential_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Atom.madelung_static_2s' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Lorentz.round_trip_parallel' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Lorentz.round_trip_perpendicular' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Lorentz.two_way_speeds' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Lorentz.anisotropy_from_round_trips' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Lorentz.one_minus_qSq' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Lorentz.anisotropy_as_computed' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Lorentz.anisotropy_vanishes_for_one_cone' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Lorentz.anisotropy_tendsto_rigid' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Lorentz.rigid_anisotropy_order' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Lorentz.doppler_product' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Vacuum.boost_preserves_minkowski' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Vacuum.metric_stress_invariant' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Vacuum.no_rest_frame_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Vacuum.curvature_stiffness_value' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Vacuum.tension_pushes' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Incompatibility.leviCivita_spec' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Incompatibility.incompatibility_eq_linearized_einstein' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Incompatibility.incompatibility_eq_linearized_einstein_field' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Incompatibility.incompatibility_of_compatible_strain' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Incompatibility.incompatibility_divergence_free' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Inflation.slow_roll_parameters' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Inflation.tilt_and_tensor_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Inflation.efolds_antiderivative' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Inflation.efolds_integral' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Inflation.end_of_inflation' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Inflation.efolds_strictMonoOn' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Inflation.tilt_and_tensor_ratio_in_efolds' depends on axioms: [propext, Classical.choice, Quot.sound]
    'Fluid4D.Inflation.tilt_and_tensor_ratio_limits' depends on axioms: [propext, Classical.choice, Quot.sound]
    CHECK_OK: 66 named theorems, each on a subset of [propext, Classical.choice, Quot.sound]; no sorry; no added axiom
