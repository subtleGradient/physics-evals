# fluid4d: predictions written before the new evals were read

Committed on 2026-12-15 at about 19:50 PST, after the removals of P9, P10, P11 and the Dirac form of P8
(commits 2bb8929 and 7da4f2b) and before any README, data file or result of the packs `quantum`,
`electromagnetism`, `mechanics`, `thermal` and `devices`, or of the evals added tonight to the old
packs, was opened. What was known when this was written: the directory names of those evals; the
observable names of the electromagnetism pack, which one `grep` of the manifests printed; and that the
model declines all of them today (the baseline run printed only "out of scope" for them). A reviewer
(audit-4) asked for this file before any further change; it should have been written before the
removals, and was not.

The postulates it is written from are P1–P5, P7 and the one-body form of P8. P6 (the galaxy law) is
under test tonight against P5 (step 3 of the session); both outcomes are written down below before
the test is scored.

## What kind of theory this is, said plainly

P1 says there is one continuous medium whose state at a point is its metric. P4 says matter and
radiation are excitations of it. Nothing in P1–P7 is quantum. Read as written, the model is a
**local, deterministic, classical field theory**: what happens at a point depends on the fields in
its past light cone. P8 puts one piece of quantum mechanics next to it: a single matter excitation
is a flow with a compact phase, which is the one-body Schrödinger equation in Madelung's variables.
That flow is still a field in three-dimensional space, local and without spin.

Two consequences follow at once and the model cannot avoid them:

1. For two entangled particles the model is a local hidden-variable theory. Bell's theorem applies.
2. Everything that needs spin, the wave function of several particles in configuration space, or
   the quantized electromagnetic field is either answered wrongly by the one-body flow or not
   answered.

The row will answer the new evals from these statements with its own code and take the failures. It
will not postulate quantum mechanics whole in order to pass: that repair (the medium is a quantum
liquid and quantum mechanics is presupposed, as in Volovik's superfluid vacuum) is available, and
it would make every quantum cell the status quo's by assumption and none of them this model's.

## Predictions for the new evals

"Expected" is the verdict the author expects, written before the eval was read. "Kill" is the
observation that kills the postulate named.

### Quantum

| eval (id as listed) | what the postulates imply | expected | kill condition |
|---|---|---|---|
| `quantum/bell-chsh`, `bell-munich-raw`, `bell-nist-raw` | P1 + P4: a local medium. For every choice of settings the CHSH combination obeys \|S\| ≤ 2, and the Clauser–Horne (Eberhard) combination of counts is not violated. The particular classical-wave picture with Malus's law gives E(a, b) = ½ cos 2(a − b) and S = √2 at the standard angles; the row answers with the edge of what locality allows, S = 2 (and zero violation for the count inequalities). | **FAIL** wherever the experiment closed the locality loophole and measured S > 2 by more than its error | Any loophole-free S > 2 kills P4 as written ("matter and radiation are excitations of a classical medium"). This has been observed since 2015; the model is expected to be dead here. |
| `quantum/ghz-mermin` | The same: a local medium obeys Mermin's bound for three particles (2 for the three-particle Mermin operator, where quantum mechanics gives 4). | **FAIL** | the same |
| `quantum/leggett-inequality` | A local medium in which each wave has a definite polarization is inside Leggett's class, so Leggett's bound holds too. | **FAIL** | the same |
| `quantum/double-slit-electrons` | P8: the flow of one electron with momentum p has wavelength h/p and its density behind two slits has fringes of spacing λL/d. The fringe positions are the status quo's. What the model does not give is the arrival of the electron as single events: the flow's density is a continuous field. | PASS on fringe spacing, same physics as the status quo; no answer on single-event statistics | Fringes at a spacing other than (h/p)L/d would kill P8. |
| `quantum/molecule-diffraction` | No statement. That the centre of mass of a composite of many excitations diffracts as one flow with λ = h/Mv is a theorem about the wave function in configuration space, which a flow in space does not have. | declined | – |
| `quantum/delayed-choice` | A wave that takes both paths: the interference visibility depends only on the final configuration, whenever it was chosen. So the visibilities are the status quo's. But a classical wave also splits at a beam splitter: it gives coincidences between the two outputs where single photons give none. | PASS if the eval asks for visibility; **FAIL** if it asks for anticorrelation | An anticorrelation parameter below 1 for single photons kills P4 as written (observed since 1986). |
| `quantum/photoelectric-h` | P8 driven by a classical wave of frequency ν: the flow is excited only to states with E = E₀ + hν, so the maximal kinetic energy is hν − W and the slope of stopping voltage against frequency is h/e (the semiclassical result; h is consumed). | PASS, same physics as the status quo | A slope other than h/e kills P8. |
| `quantum/compton-shift` | A wave scattering from the moving flow: Δλ = (h/mc)(1 − cos θ) (Schrödinger's wave treatment of 1927 gives the quantum formula). | PASS, same physics as the status quo | A shift that depends on the wavelength or the material kills P8. |
| `quantum/stern-gerlach` | The flow has no spin. An atom whose flow has no circulation (l = 0, as the outer electron of silver) has no magnetic moment: one undeflected beam. | **FAIL** (two beams are seen) | Observed in 1922: the one-body flow is dead as an account of atoms in magnetic fields. |
| `quantum/zeeman-lande-g` | Orbital magnetism only: g = 1 for every level (the normal Zeeman effect). | **FAIL** on every level with spin; PASS on singlets | the same |
| `electromagnetism/barnett` | The same: the gyromagnetic factor of a flow is the orbital one, g = 1. | **FAIL** (about 2 is measured) | the same |
| `quantum/franck-hertz` | No statement: the excitation energy of mercury is a many-electron quantity. | declined | – |
| `quantum/quantum-hall`, `quantum-hall-universality` | No statement: a many-electron state. (The compact phase gives the flux quantum h/e for one flow; the Hall plateau needs the many-body wave function.) | declined | – |
| `quantum/photon-attenuation` | No statement. | declined | – |

### Electromagnetism, mechanics, thermal, devices

| eval | what the postulates imply | expected | kill condition |
|---|---|---|---|
| `electromagnetism/michelson-morley`, `fizeau-drag`, `sagnac-earth-rotation`, `kaufmann-1906` | P2 + P4: the ground state has no rest frame and every excitation has the same cone, so kinematics is special relativity's: no fringe shift, drag coefficient 1 − 1/n² to first order, the Sagnac phase 4A·Ω/λc, momentum mγv. | PASS, identical to the status quo (Michelson–Morley is already answered by the borrowed module; the others are answered only if the observable is one the borrowed Lorentz module has) | A measured motion through the medium kills P2. |
| `electromagnetism/hist-cathode-ray-*`, `hist-light-speed-from-units`, `charge-neutrality`, `faraday-rotation` | No statement of its own. P4 allows Maxwell's field on the medium's metric but the model has no account of charge, and optics of media is outside it. | declined | – |
| `mechanics/hist-kepler-third-law`, `hist-moon-test` | P1–P3: Einstein's equations, whose slow-motion limit is Newton's law. Periods go as a^(3/2); the Moon falls as an apple does, scaled by the inverse square. | PASS, identical to the status quo, if the borrowed gravity module has the observable; otherwise declined | A departure from the inverse square in the solar system beyond the relativistic terms kills P3. |
| `mechanics/cavendish-1798`, `boys-1895`, `newtonian-constant` | No prediction: G is the medium's curvature stiffness, a material constant that the model consumes. It predicts only that G is the same in every laboratory and at every time. | declined | Two laboratories that disagree on G beyond their errors for reasons of place or time kill P3. |
| `thermal/radiation-constants-to-electron-charge` | A classical continuous medium in equilibrium shares energy equally among its modes (Rayleigh–Jeans). It has no finite radiation constants. | declined, with that reason; if made to answer it would **FAIL** | A finite black-body spectrum kills the classical medium as a theory of radiation (observed in 1900). |
| `devices/*` | No statement. | declined | – |
| new evals in `atomic`, `nuclear`, `particle` | Out of scope, except one-electron levels by P8 (non-relativistic; strict FAIL). | declined | – |

### Gravity and cosmology (evals that exist or were announced)

| question | what the postulates imply | expected | kill condition |
|---|---|---|---|
| speed of gravitational against electromagnetic waves | P1–P3: the medium's waves are transverse and travel on the same cone as light (P4). c_gw = c exactly, at every frequency; no dispersion at second-gradient order. | PASS (GW170817), identical to general relativity | \|c_gw/c − 1\| above 10⁻¹⁵ at any frequency kills P3 or P4. |
| graviton mass | P2: the relabelling symmetry is exact, so the tensor mode is massless. The only massive mode is the scalar of P7, far too heavy to radiate. | PASS on every bound, identical to general relativity | Any measured mass of the tensor mode kills P2. |
| short-range inverse-square law | P3 + P7: the scalar of P7 adds a Yukawa term of strength 1/3 and range of the order of 10⁵ Planck lengths (fixed by the amplitude of the primordial fluctuations, which the model takes as measured). At every laboratory distance the law is the inverse square. | PASS on every bound, identical to general relativity | A Yukawa departure of gravitational strength at any range above a nanometre kills P3 and P7 together. |
| supernova time dilation | P1–P5: light curves are stretched by exactly (1 + z)¹. | PASS, identical to the status quo | An exponent other than 1 beyond the error kills the metric expansion (P1 with P5). |

## P6 against P5 (step 3), both outcomes written first

The test scored tonight: one dark component with the cosmology's two numbers, which (a) gravitates
at the cosmic ratio to visible matter and (b) responds to visible matter either by the law of
version 0.4 or by the additive law g = g_N + √(a₀ g_N) that a condensate with P ∝ X^(3/2) gives
without a choice; with light either following the extra force or blind to it.

- Expected before scoring: the additive law fails the solar-system eval by five orders of magnitude
  (known from derivations/03: 7.5 × 10⁻⁸ m/s² at Saturn). With light blind to the phonon force the
  lensing evals fail (this is the published result for superfluid dark matter). With light
  following and a cosmic-ratio halo inside the lensing radii, the accelerations rise by 5.2 g_N,
  which is small against √(a₀ g_N) far out and comparable to it near 10⁻¹² m/s²; the author knows
  that the recorded zero point of version 0.4 is low by 14–15% in speed, so **an improvement on
  the lensing evals in this variant would not be a prediction**: the sign was known.
- If no variant passes both packs, P6 is dropped and the galaxy cells with it (the row then says
  nothing about rotation curves). If one does, the row may keep it only with every galaxy eval
  listed as changed after data and the law declared as another row's.
- Whatever the outcome, nothing in version 0.4's recorded lensing result is changed.

If P6 is dropped, the model's statements about galaxies are those of a cold, gravitating dark
component: the lensing mass equals the dynamical mass (kept; P4), wide binary stars are Newtonian,
and clusters hold dark mass. If P6 is kept, wide binaries in the solar neighbourhood should show
the low-acceleration boost (a critique in the upload folder, Banik et al. 2023, reports that they
do not, at 16σ by its title and abstract; not on this board) and clusters should fall short by
about a factor of two.

## Predictions for measurements not yet made, or not on this board

Each has a number, what the status quo says, and the experiment that decides.

| | prediction | status quo | decided by | kill |
|---|---|---|---|---|
| 1 | **Primordial gravitational waves.** P7: r = 0.0035 at N = 55 (0.0030 at N = 60, 0.0042 at N = 50, 0.0058 at N = 42), tensor tilt −r/8, running of the scalar tilt −0.0006. The numbers are the module's slow-roll expressions. This is Starobinsky's prediction; the row `starobinsky-inflation` has it too. | r is a free parameter; only an upper bound is measured | B-mode polarization: LiteBIRD, CMB-S4, Simons Observatory (target sensitivities of about 10⁻³ in r) | r above 0.007 or below 0.002 kills P7 |
| 2 | **No gravitationally mediated entanglement.** P1: the medium is classical, and a classical mediator acting locally cannot entangle two masses. In a Bose–Marletto–Vedral experiment the entanglement witness stays at its separable value at every mass, distance and time. For the illustrative configuration of two 10⁻¹⁴ kg masses 200 μm apart for 2.5 s, quantized gravity gives a relative phase Gm²t/ħd = 0.79 rad; this model gives none. | perturbative quantum gravity as an effective field theory predicts the entangling phase; the status quo as scored here (general relativity with quantum matter) has no quantized gravity and does not say | table-top experiments with levitated or interfering mesoscopic masses | Observed gravity-mediated entanglement kills P1 as written. |
| 3 | **Local non-Gaussianity of the primordial fluctuations** f_NL = 5(1 − n_s)/12 = 0.015 (single-field slow roll, Maldacena's relation, from P7), no isocurvature mode, spatial curvature below 10⁻⁴. | free parameters, bounded | SPHEREx and later galaxy surveys for f_NL (target about 0.5 to 1), Euclid with the CMB for curvature (about 10⁻³) | \|f_NL\| above 1 or \|Ω_k\| above 10⁻³ kills P7's account of the early universe |
| 4 | **Dark energy does not evolve.** P5: the equilibrium tension is a constant of the medium; w = −1 up to the departure from equilibrium ε, which the matter era bounds far below 10⁻⁶. The w₀–w_a preference reported from BAO with supernovae must fade. | the same for ΛCDM; the row `w0wa-cdm` says otherwise | DESI's final data, Euclid, Rubin | w₀ ≠ −1 or w_a ≠ 0 at 5σ with the supernova calibrations reconciled kills P5 |
| 5 | **Only if P6 survives step 3:** a₀ is tied to Λ and does not change with redshift. The zero point of the baryonic Tully–Fisher relation at z = 1 is the same as today. A tie to the Hubble rate (Milgrom's cH/2π, Verlinde's cH/6) would raise speeds at fixed visible mass by H(z)/H₀ to the power ¼: 7% at z = 0.5, 15% at z = 1, 31% at z = 2 (from Ω_m = 0.295). | ΛCDM: mild evolution set by halo growth, not a sharp number | resolved rotation curves with gas masses at z = 1 to 2 (KROSS-like samples with ALMA or JWST gas masses); KROSS kinematics are in the upload folder but no eval has been built | A shift of 15% in speed at z = 1 at fixed visible mass kills the tie to Λ |

## What the author expects of this ledger

The quantum pack will kill the model's account of matter, and should: Bell tests, Stern–Gerlach,
the anomalous Zeeman effect and the gyromagnetic factor are four independent failures of "matter is
a flow of a classical medium". Gravity, the null tests and cosmology will pass as the status quo's
calculations, borrowed. Nothing on this page is a pass that only this model has.
