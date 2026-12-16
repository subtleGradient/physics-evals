# 0004 — a continuum model, built by invalidation

The owner asked for a fresh continuum-mechanics model, independent of the
Asymmetric Metric-Tensor model, and for a process in which such a model is not
dismissed at the first failed test or excused from it. This entry is the record of
the attempt. The three versions are all on the board and stay there.

## Draft 1 — `fluid3d-sink`: the oldest idea

A classical fluid in absolute space and time. Masses are sinks; the fluid flows in
at the speed of free fall; bodies are carried by the flow; light is a wave of the
fluid. Nothing is fitted.

What the suite said:

- **It gets light right.** A wave in that inflow follows the Schwarzschild geometry
  exactly (the acoustic metric of the flow is Schwarzschild in Painlevé–Gullstrand
  form), so light deflection, the Shapiro delay and the black-hole shadow come out
  at the Einstein values. This is a real result of a 19th-century picture.
- **It gets matter wrong.** No perihelion advance (the force is exactly Newton's),
  no gravitational redshift, no gyroscope precession.
- **Motion through the fluid is detectable**: light-speed anisotropy, missing time
  dilation, anisotropic electron kinetics, each by more than 10⁷σ, and a
  preferred-frame effect in gravity itself (α₂ = 1 against a bound of 2 × 10⁻⁹).
- **Its waves are longitudinal**: the polarization data exclude that at 9σ.

## Draft 2 — `fluid3d-river`: make matter out of the same waves

One change: all matter is bound states of waves of the fluid, with one speed. Then
rods contract and clocks slow by calculation (Lorentz, Bell), and everything
follows the acoustic metric.

- Every static test of gravity now passes: Mercury at 42.98″, redshift, geodetic
  precession. Every kinematic null test passes, with the right response to the
  eval's symmetry-breaking handle. α₂ = 0.
- **Still longitudinal waves** (9σ). No equation for a rotating or a changing
  inflow: it abstains on frame dragging and on the binary pulsars. And two defects
  no eval is needed for: the inflow does not conserve a fluid of uniform density,
  and nothing says why the inflow has that profile.

## Version 3 — `fluid4d`: stop treating the medium as a 3D fluid in a container

The failures of draft 2 are all failures of dynamics, and they have one cure. Let
the medium's state be its own internal metric (P1), let it have no reference
configuration in four dimensions (P2), and let its action depend on at most second
gradients with second-order equations (P3). Lovelock's theorem then leaves one
action: Einstein's, with a cosmological term. The medium has two material
constants, a curvature stiffness c⁴/8πG and an equilibrium tension Λ.

This is the uncomfortable finding of the exercise, stated plainly: **the
continuum model that survives the gravity and Lorentz packs is general
relativity, read as the constitutive theory of a four-dimensional fluid.** The
reading is not empty. It answers "why is motion through the medium undetectable"
with a material symmetry; its waves are transverse because the only dynamical
variable is the metric; it evades the Weinberg–Witten obstruction the way GR
does. But every gravity, dynamics and Lorentz cell of `fluid4d` is GR's
calculation, borrowed and flagged as borrowed, and passes or fails with GR.

Where the medium adds something of its own:

| postulate | what it adds | what the suite says |
|---|---|---|
| P5: the medium's elements are conserved, so it has an excitation pressure P(X) with an equilibrium | one fluid is both the cosmological constant and pressureless matter; the expansion is ΛCDM's | same scores as the status quo with the same two fitted numbers, **including its 3.9σ tension with the Cepheid distance ladder**. No gain. |
| P6: critical response at low stress, ν(y) = 1/(1 − e^(−√y)), with a₀ = c²√(Λ/3)/2π | galaxy dynamics and lensing with no number per galaxy and no number of its own | rotation curves: same as MOND with a fitted a₀, ahead of the status quo's parameter-free halo, but the PASS is marginal (median 1.82 against an edge of 2; TENSION on the holdout). Weak-lensing acceleration relation: PASS (marginal) at χ²/dof 1.54 where the status-quo halo fails at 4.6. Solar system: about e^(−850) of extra pull at Saturn, PASS. |
| P7: the next gradient order, ℓ²R² | inflation with a tilt fixed by the number N of e-folds (1 − 2/N to leading order; N postulated at 55 ± 5) | 0.9650 ± 0.0031 against 0.9649 ± 0.0042, where ΛCDM fits the number |
| P8: matter excitations are second-gradient (Madelung) flows | the levels of hydrogen | five digits of ten. No spin, no relativity: abstains on fine structure, the Lamb shift and helium. |

## What was chosen with the data, and what it cost

- The form of ν was chosen among four candidates on the dev split, with the
  solar-system bound as the second criterion (`theories/fluid4d/derivations/03_choose_constitutive_law.py`).
  "Additive" and "simple" laws leave 10⁻⁷ and 10⁻¹⁰ m/s² of extra pull at Saturn
  against a bound of 10⁻¹⁴ and are dead; "standard" fits rotation curves worse.
  The survivor is the empirical fitting function of McGaugh, Lelli & Schombert
  (2016). On rotation curves, therefore, the model's only success is the absence
  of per-galaxy numbers.
- The tie a₀ = c²√(Λ/3)/2π was *not* chosen by the data: a₀ = cH₀/2π (the
  Asymmetric Metric-Tensor model's value) and a free a₀ both fit slightly better
  (χ²/dof 4.69 against 4.75 on the dev split; the binned relation prefers 1.1 × 10⁻¹⁰
  to 0.89 × 10⁻¹⁰). I kept the tie the model's postulates motivate and let it show.
- The independent review caught my Tully–Fisher module reading the eval's inputs
  more favourably than MOND's did. With the same reading MOND is slightly ahead
  (1.13 against 1.20).

## What the exercise says about the owner's hypothesis

1. The cheap invalidations of "the vacuum is a fluid" are real and sharp: drafts 1
   and 2 die on them in minutes. They are also specific. They kill a medium with a
   detectable rest frame and a medium whose waves are longitudinal. They do not
   kill the idea of a medium.
2. The way through them is narrow, and on the other side is Einstein's theory.
   A continuum model does not get to keep a three-dimensional fluid's intuitions
   about pressure waves and flow in a container.
3. What a continuum picture can then claim for itself lies in the dark sector
   (P5, P6), in the early universe (P7) and in what the medium's defects and
   excitations are (P8 and everything the model abstains on). In the dark sector it
   is competitive today with fewer numbers than the status quo, on evals whose
   verdicts are marginal. In the quantum sector it has nothing of its own yet.
4. The abstentions are the backlog, in order of cheapness: spin (a medium with
   orientation: fine structure), two electrons (a flow in six dimensions), nuclei
   (drops of what?), charges and the particle spectrum (defects of what symmetry?).
   Each has an eval waiting.

## After the independent review

The reviewer's findings on this model, all accepted (details in `review/REPORT.md` and
`theories/fluid4d/README.md`, "Known failures and gaps"):

- P5 and P6 contradict each other as implemented: the excitation is cold dark matter in
  the cosmology cells and exerts no gravity in the galaxy cells. The model passes
  cosmology as ΛCDM and galaxies as MOND, and no single set of equations does both.
- The first table of the scoreboard counted borrowed cells as the model's own. It now
  compares answers with the status quo's: 28 of the model's 31 answers are identical to
  it at the precision of the data, and of the three that differ two do better (both
  marginally, against an approximate recipe) and one the same. The 63% closeness is
  printed next to that.
- The response law is `fitted`, not `postulated` (it was selected with the data), and
  carries the same ten-bit charge as in `mond`. The tie to Λ shares its coincidence and
  its unexplained 1/2π with the Asymmetric Metric-Tensor model's a₀.
- The galaxy verdicts are marginal, and one of them moves with another pack's fit.
- The P7 module was refined from the leading order (0.9636) to the full slow-roll
  value (0.9650) after its first score. Both pass; the change is recorded here.
