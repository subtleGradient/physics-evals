# fluid4d: predictions written before the new evals were read

Committed on 2026-12-15 at 19:44 PST (commit e572966; the addendum on the variant grid at 19:45, commit 75d9847; the corrections marked FL1 and FL4 a few minutes later), after the removals of P9, P10, P11 and the Dirac form of P8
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
| `quantum/photoelectric-h` | *As first written:* P8 driven by a classical wave gives the slope h/e; expected PASS. **Corrected after review (FL1), before the eval was opened:** that answer needs the electromagnetic field coupled to the charge of the flow, which was P9 and was removed tonight. The row has no account of charge. | declined | – |
| `quantum/compton-shift` | *As first written:* a wave scattering from the moving flow gives Compton's formula; expected PASS. **Corrected after review (FL1):** the same objection, and P8 is non-relativistic, so the formula would hold to first order only. | declined | – |
| `quantum/stern-gerlach` | The flow has no spin. An atom whose flow has no circulation (l = 0, as the outer electron of silver) has no magnetic moment: one undeflected beam. | **FAIL** (two beams are seen) | Observed in 1922: the one-body flow is dead as an account of atoms in magnetic fields. |
| `quantum/zeeman-lande-g` | Orbital magnetism only: g = 1 for every level (the normal Zeeman effect). | **FAIL** on every level with spin; PASS on singlets | the same |
| `electromagnetism/barnett` | The same: the gyromagnetic factor of a flow is the orbital one, g = 1. | **FAIL** (about 2 is measured) | the same |
| `quantum/franck-hertz` | No statement: the excitation energy of mercury is a many-electron quantity. | declined | – |
| `quantum/quantum-hall`, `quantum-hall-universality` | No statement: a many-electron state. (The compact phase gives the flux quantum h/e for one flow; the Hall plateau needs the many-body wave function.) | declined | – |
| `quantum/photon-attenuation` | No statement. | declined | – |

### Electromagnetism, mechanics, thermal, devices

| eval | what the postulates imply | expected | kill condition |
|---|---|---|---|
| `electromagnetism/michelson-morley`, `fizeau-drag`, `sagnac-earth-rotation` (and, as first written, `kaufmann-1906`; **corrected after review, FL1:** Kaufmann's experiment needs e/m and is declined with the other charge evals) | P2 + P4: the ground state has no rest frame and every excitation has the same cone, so kinematics is special relativity's: no fringe shift, drag coefficient 1 − 1/n² to first order, the Sagnac phase 4A·Ω/λc, momentum mγv. | PASS, identical to the status quo (Michelson–Morley is already answered by the borrowed module; the others are answered only if the observable is one the borrowed Lorentz module has) | A measured motion through the medium kills P2. |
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

### Addendum, written before the variant grid's galaxy scores were read (reviewer's finding F4)

The script derivations/07_one_medium_attempt.py runs a grid: law in {Bose form, additive, none} ×
light in {follows, blind} × the cosmic share of dark mass inside the radius probed in {0, 1}. The
reviewer pointed out, while it was running, that only the law axis had been committed in advance
(docs/KNOBS.md, section 6) and that picking among the rest with the scores in view would be a fit.
When this addendum was written its author had seen the cosmology part of the output (identical in
every variant, and the cosmology with Ω_m = Ω_b) and none of the galaxy, lensing or solar-system
scores of any variant. The picks, by argument and not by score:

1. **What P1–P5 as written pick: no response, light follows, the cosmic share present.** P4 couples
   everything to one metric, so a force that matter feels and light does not is forbidden, and so
   is a coupling of the phase to matter (P5's shift symmetry). What is left is gravity alone, and
   by derivations/08 a fluid that acts through gravity alone cannot produce the galaxy law. The
   dark component gravitates (P5) at (Ω_m − Ω_b)/Ω_b = 5.25 times the visible mass of the region.
   A cold component collapses with the visible matter, so beyond the virial radius all of that
   share is inside (halo share 1, and more if the galaxy has lost baryons, which the model cannot
   know); inside the optical galaxy the share is between 0 and 1 and is not derived. Variants:
   `no-response-halo` for light at lensing radii; between `no-response` and `no-response-halo`
   for rotation curves. **Expected:** strict FAIL on the SPARC evals at both bounds (Newton from
   visible matter had χ²/dof 23.5 on the dev split in derivations/03); strict FAIL on the lensing
   evals, whose accelerations fall as √g_N where this falls as g_N (a factor of tens too low far
   out); PASS on the solar system; PASS on the lensing-to-dynamical mass ratio (1).
2. **What the one-P(X) route of the literature picks: additive, light blind, the same halo.** The
   phonon force is added to Newton's with no function to choose; light does not feel it in the
   model as published; the tuned disformal coupling that would make light follow (a factor set to
   2 by hand) is a knob and is **not adopted, whatever it scores**. Halo share as in 1: 1 for light
   at lensing radii, 0 for matter inside the optical galaxy (the published design: the condensate's
   own gravity is small there). Variants: `phonon-light-blind` for the kinematic and solar-system
   evals, `phonon-light-blind-halo` for the lensing evals. **Expected:** near version 0.4 on the
   SPARC evals (χ²/dof 5.1 against 4.75 on the dev split); strict FAIL on the solar system by five
   orders of magnitude; strict FAIL on the lensing evals, as in 1; declined on the mass ratio.
3. **Not candidates, run to show what they would buy:** `0.4-union` (the contradiction as scored
   last session), `0.4-with-its-halo`, `phonon-tuned`, `phonon-tuned-halo`. None of them will be
   adopted tonight whatever it scores: each needs either a response that P5 cannot produce or the
   tuned factor, and the author knows the sign of the recorded lensing offset.

**Decision rule, fixed now.** If pick 1 fails as expected and pick 2 fails as expected, P6 is
dropped. The row then answers one galaxy question, the lensing-to-dynamical mass ratio, and declines
the rest with the reason that the profile of the dark component needs its nonlinear collapse, which
the model does not compute. The full table of the grid, losers included, is committed as
derivations/07_output.txt as run. If pick 2 were to pass every eval, it would be adopted with
`changed_after_data` on every galaxy and lensing eval, `same_law_as: [superfluid-dark-matter]`, and
a charge of log2(8) = 3 bits for the variants run.

If P6 is dropped, the model's statements about galaxies are those of a cold, gravitating dark
component: the lensing mass equals the dynamical mass (kept; P4), wide binary stars are Newtonian,
and clusters hold dark mass. If P6 is kept, wide binaries in the solar neighbourhood should show
the low-acceleration boost (a critique in the upload folder, Banik et al., arXiv:2311.03436, abstract: Newtonian
gravity "excludes MOND at 16σ confidence" in 8611 wide binaries of Gaia DR3; not on this board) and clusters should fall short by
about a factor of two.

## Predictions for measurements not yet made, or not on this board

Each has a number, what the status quo says, and the experiment that decides. The model's numbers are
computed (by the module's slow-roll expressions, or by the one-line formulas given). The sensitivities
of future experiments, the relation f_NL = 5(1 − n_s)/12 and the strength 1/3 of the scalar's Yukawa
term are **from memory, unchecked**: no file on this machine was opened for them.

| | prediction | status quo | decided by | kill |
|---|---|---|---|---|
| 1 | **Primordial gravitational waves.** P7: r = 0.0035 at N = 55 (0.0030 at N = 60, 0.0042 at N = 50, 0.0058 at N = 42), tensor tilt −r/8, running of the scalar tilt −0.0006. The numbers are the module's slow-roll expressions. This is Starobinsky's prediction; the row `starobinsky-inflation` has it too. | r is a free parameter; only an upper bound is measured | B-mode polarization: LiteBIRD, CMB-S4, Simons Observatory (target sensitivities of about 10⁻³ in r) | r above 0.007 or below 0.002 kills P7 |
| 2 | **No gravitationally mediated entanglement.** P1: the medium is classical, and a classical mediator acting locally cannot entangle two masses. In a Bose–Marletto–Vedral experiment the entanglement witness stays at its separable value at every mass, distance and time. For the illustrative configuration of two 10⁻¹⁴ kg masses 200 μm apart for 2.5 s, quantized gravity gives a relative phase Gm²t/ħd = 0.79 rad; this model gives none. | perturbative quantum gravity as an effective field theory predicts the entangling phase; the status quo as scored here (general relativity with quantum matter) has no quantized gravity and does not say | table-top experiments with levitated or interfering mesoscopic masses | Observed gravity-mediated entanglement kills P1 as written. |
| 3 | **Local non-Gaussianity of the primordial fluctuations** f_NL = 5(1 − n_s)/12 = 0.015 (single-field slow roll, Maldacena's relation, from P7), no isocurvature mode, spatial curvature below 10⁻⁴. | free parameters, bounded | SPHEREx and later galaxy surveys for f_NL (target about 0.5 to 1), Euclid with the CMB for curvature (about 10⁻³) | \|f_NL\| above 1 or \|Ω_k\| above 10⁻³ kills P7's account of the early universe |
| 4 | **Dark energy does not evolve.** P5: the equilibrium tension is a constant of the medium; w = −1 up to the departure from equilibrium ε, which the matter era bounds far below 10⁻⁶. The w₀–w_a preference reported from BAO with supernovae must fade. | the same for ΛCDM; the row `w0wa-cdm` says otherwise | DESI's final data, Euclid, Rubin | w₀ ≠ −1 or w_a ≠ 0 at 5σ with the supernova calibrations reconciled kills P5 |
| 5 | **Only if P6 survives step 3:** a₀ is tied to Λ and does not change with redshift. The zero point of the baryonic Tully–Fisher relation at z = 1 is the same as today. A tie to the Hubble rate (Milgrom's cH/2π, Verlinde's cH/6) would raise speeds at fixed visible mass by H(z)/H₀ to the power ¼: 7% at z = 0.5, 15% at z = 1, 31% at z = 2 (from Ω_m = 0.295). | ΛCDM: mild evolution set by halo growth, not a sharp number | resolved rotation curves with gas masses at z = 1 to 2 (KROSS-like samples with ALMA or JWST gas masses); KROSS kinematics are in the upload folder but no eval has been built | A shift of 15% in speed at z = 1 at fixed visible mass kills the tie to Λ |

**Note added after prediction 1 was written (same evening).** The number of e-folds is now computed
instead of typed (docs/REMOVALS.md, step 4). The prediction for the tensor ratio at 0.002/Mpc becomes
r = 0.0041, between 0.0032 (instantaneous reheating) and 0.0054 (the latest reheating nucleosynthesis
allows), with the exact homogeneous solution for the count of e-folds; the kill condition (above 0.007
or below 0.002) is unchanged. The tilt that goes with it is 0.9595, between 0.9527 and 0.9646.

## What the author expects of this ledger

The quantum pack will kill the model's account of matter, and should: Bell tests, Stern–Gerlach,
the anomalous Zeeman effect and the gyromagnetic factor are four independent failures of "matter is
a flow of a classical medium". Gravity, the null tests and cosmology will pass as the status quo's
calculations, borrowed. Nothing on this page is a pass that only this model has.

## How the ledger fared (added after the evals were run; nothing above was changed except where marked)

| expected | eval | what happened |
|---|---|---|
| FAIL | `quantum/bell-chsh` | FAIL, 29.8σ |
| FAIL | `quantum/bell-human-choices` (not known by name when the ledger was written) | FAIL, 65σ |
| FAIL | `quantum/bell-nist-raw`, `bell-nist-published` | FAIL, 5.4σ each |
| FAIL | `quantum/bell-munich-raw` | TENSION, 4.1σ |
| FAIL | `quantum/ghz-mermin` | FAIL, 101σ |
| FAIL | `quantum/leggett-inequality` | TENSION, 3.2σ: the bound is missed by less than expected |
| PASS | `quantum/double-slit-electrons` | TENSION, 1.8σ; the status quo gives the same number (4.96 against a figure reading of 3.97 ± 0.5) |
| PASS on visibility | `quantum/delayed-choice` | PASS; the eval asks for visibility only, and gives the anticorrelation as an input |
| FAIL | `quantum/stern-gerlach` | FAIL |
| FAIL on levels with spin | `quantum/zeeman-lande-g` | FAIL |
| FAIL | `electromagnetism/barnett` | FAIL, 14.7σ |
| PASS, identical | `cosmology/supernova-time-dilation` | PASS, identical to the status quo |
| PASS, identical | `dynamics/gw170817-shapiro-delay` (gravitational waves against light) | PASS, identical |
| declined | photoelectric, Compton, Kaufmann, cathode rays, units, charge neutrality, Faraday, Franck–Hertz, quantum Hall, molecule diffraction, photon attenuation, the G evals, the radiation constants, devices | declined |
| PASS if the borrowed module has the observable | Fizeau, Sagnac, Kepler, the Moon test | declined: the borrowed modules do not have them |
| PASS on every bound, identical | `dynamics/graviton-mass-bound` (added to the board later the same evening) | PASS, identical to the status quo (zero) |
| PASS on every bound | `gravity/inverse-square-short-range` (added later the same evening) | PASS. The model's own number is used: the scalar of P7 has strength 1/3, below the strengths the eval asks about, and a range of 6 × 10⁻³⁰ m (4 × 10⁵ Planck lengths, computed from the primordial amplitude; the ledger said "of the order of 10⁵") |
| Newtonian, if P6 is dropped | `galaxies/wide-binaries` (added later; two analyses of the same catalogue that disagree) | answered 1: agrees with Banik et al. (0.992 ± 0.021), 7σ from Chae (1.43 ± 0.06); FAIL on the eval as a whole, as for the status quo |

Prediction 5 (a₀ constant in redshift) was conditional on P6 surviving. P6 did not survive, and the
prediction is withdrawn: the model now says nothing about the Tully–Fisher zero point at any redshift.

Three of eighteen expectations were wrong in the verdict (Leggett and Munich were TENSION, not FAIL; the
double slit was TENSION, not PASS), none in the direction.

## Late entry (20:40 PST, by the lead; the row's builder had finished)

dynamics/solar-system-quadrupole arrived at 20:14 PST. Expected before running, by the ledger's own reasoning for
wide binaries (gravity alone after P6 was removed; a uniform external field does nothing to internal dynamics):
zero, the status quo's answer, borrowed; PASS at the 1 sigma of the published value (3 +- 3)e-27 s^-2. With P6,
version 0.4 would have answered as `mond` does and failed by 8 sigma. Nothing else about the row was changed.

## Late entries by a second builder after review (20:56 PST, 2026-12-15; the row's builder had finished)

The reviewer's open finding F5 (commit 6efc920): two evals added to the quantum pack after the builder finished,
`quantum/photon-antibunching` and `quantum/hom-quantum-dot`, test a statement this ledger made at 19:44 and the
row has no cell on either, while it keeps its PASS on `quantum/delayed-choice` from the same wave picture. This
entry is committed before either eval is run for this row.

**What was known when this was written.** Not blind: the two evals' `eval.yaml` and README were read, and so was
the row `classical-wave-light` (module and README), which answers both with the classical-wave bounds and states
how far it misses. What was written blind is the ledger's own sentence of 19:44 (commit e572966, the row for
`quantum/delayed-choice` above), from which both answers follow:

> "A wave that takes both paths: the interference visibility depends only on the final configuration, whenever
> it was chosen. So the visibilities are the status quo's. But a classical wave also splits at a beam splitter:
> it gives coincidences between the two outputs where single photons give none."
> Expected: "PASS if the eval asks for visibility; **FAIL** if it asks for anticorrelation".
> Kill: "An anticorrelation parameter below 1 for single photons kills P4 as written (observed since 1986)."

| eval | what the postulates imply | expected | kill condition |
|---|---|---|---|
| `quantum/photon-antibunching` (observable `photon.zero_delay_coincidences`; two cases, the same source without and with the laser) | P1 + P4: light is a wave of the classical medium, and "a classical wave also splits at a beam splitter". Behind one balanced beam splitter each output carries half the intensity I of every pulse, so the two detectors click together on one pulse in proportion to the mean of I², and on two different pulses in proportion to the mean of the product of their intensities. The mean of a square is at least the square of the mean: the zero-delay fraction is at least 1, and at least the fractions one and two periods away. Answered at that bound: about 1.02 and 1.00 for the two cases (the one-period fractions given are 1.0205 and 0.9995). This is the "anticorrelation parameter" of the 19:44 entry, asked directly. | **FAIL**. Measured 0.0214 ± 0.0001 and 0.0233 ± 0.0007: wrong by a factor of more than forty, thousands of the errors | The one the ledger already names: a zero-delay fraction below 1 kills P4 as written. The model is expected to be dead here. |
| `quantum/hom-quantum-dot` (observable `photon.pulse_train_interference`; one case, two numbers) | The same. In the interferometer each pulse meets its predecessor on the second beam splitter; two waves interfere there, but each still divides, and averaged over their relative phase the product of the two output intensities cannot fall below half the chance level: a Hong–Ou–Mandel dip of a wave is not deeper than one half. The peaks one period away are not lowered at all. Answered at the bound: zero-delay fraction 0.5 (one half of the smallest zero-delay fraction a wave can have behind a single beam splitter, which is 1), one-period fraction about 1.0. The reference measurement is not used: no wave gives it. | **FAIL**. Measured 0.0364 ± 0.0012 and 0.767 ± 0.006; `classical-wave-light` reports 389 of the errors with the same answer, and this row expects the same number | the same |

**What is borrowed and what is assumed.** The two calculations are those of `classical-wave-light`
(`modules/coincidences.py`, its postulate W1) and will be borrowed, not typed again. W1 says more than this
ledger's P4 does in one respect, and the row takes it on with the borrow: a detector responds to the intensity
that falls on it, and two detectors click together at a rate proportional to the mean of the product of the two
intensities. The model has no account of charge and therefore none of a detector (see the entries for the
photoelectric effect and Compton scattering); that a classical wave is registered in proportion to its intensity
is the same assumption the row already makes when it uses Malus's law for the Bell and Leggett cells. If the
harness reports a verdict other than FAIL on either eval, the ledger is wrong and the README will say so.

**What this does to the PASS on `quantum/delayed-choice`.** Nothing in the verdict: that eval asks for the
visibility and gives the anticorrelation as an input. But the input it gives (single photons, anticorrelated) is
what these two evals measure and this model cannot produce. The PASS is a pass of the wave picture on the half of
the experiment a wave can do; the other half is failed here.

Nothing else about the row's answers is changed by this entry. The refusals of the row get their reasons on the
board in a later commit (`modules/out_of_scope.py`), copied from the tables above, with no new physics.

### How the late entries fared (added after the two evals were run at 20:55 PST; nothing above was changed)

The late entry above was committed at 20:55 PST (commit 76a713a; its heading says 20:56), the cells after it
(commit 75468da).

| expected | eval | what happened |
|---|---|---|
| FAIL, thousands of the errors | `quantum/photon-antibunching` | FAIL, 9340σ, closeness 0.8%. Answered 1.021 and 1.008 (the entry said "about 1.02 and 1.00": with the laser the fraction two periods away is 1.008 and the bound follows it) against 0.0214 ± 0.0001 and 0.0233 ± 0.0007 |
| FAIL, the 389 errors of `classical-wave-light` | `quantum/hom-quantum-dot` | FAIL, 388.7σ, closeness 2.2%. Answered 0.504 and 1.004 against 0.0364 ± 0.0012 and 0.767 ± 0.006 |
| FAIL (the 19:44 entry for the Bell evals) | `quantum/bell-innsbruck-raw` (on the board after the builder finished; the row's `bell.chsh` cell answers it without any change) | FAIL, 32.4σ |

The refusals: `modules/out_of_scope.py` now gives the board the reasons of the tables above, word for word where
the ledger has them. Ten observables are on the board that no line of this ledger or of the README covers
(spontaneous radiation of matter, Jupiter's flattening, the pendulum collisions, pipe friction, four of the
thermal pack, Tolman's surface-brightness test, the white-dwarf radius); for those the text is "not covered by
the ledger: the model has no statement", and no reason was written after the fact.

## Late entries, second batch (21:08 PST, 2026-12-15; the same second builder, on the lead's instruction)

Three silences of the kind of F5 that the second builder flagged while writing the refusals: evals on which this
ledger, or a statement the row already answers with, says what the answer is, and the row had no cell. Committed
before any of the six evals is run for this row.

**What was known when this was written.** Not blind. Read: the status quo's modules that hold these observables
(`modules/classic_em.py`, `eras_mechanics.py`, `classic_mechanics.py`, `outsider_tests.py`), and the `eval.yaml`
of `cosmology/tolman-surface-brightness` and `atomic/muonic-lamb-shift`, which say that every expanding row
fails at least one of Tolman's two cases and that the status quo is in TENSION at 4.6σ on the muonic shift. Not
looked at: any result of any row on Fizeau, Sagnac, Kepler's third law or the Moon test, and the measured
numbers of those four evals.

| eval | what the postulates imply | expected | kill condition |
|---|---|---|---|
| `electromagnetism/fizeau-drag`, `sagnac-earth-rotation` | The 19:44 entry: "P2 + P4: the ground state has no rest frame and every excitation has the same cone, so kinematics is special relativity's: ... drag coefficient 1 − 1/n² to first order, the Sagnac phase 4A·Ω/λc", to be answered "only if the observable is one the borrowed Lorentz module has". The status quo has both now, in `modules/classic_em.py` (added to it during the evening), and the condition was about where the calculation could be borrowed from, not about the physics. Both are kinematics: the index of the water is an input, no charge enters. Borrowed, those two observables only. | PASS, identical to the status quo's answer (the 19:44 expectation, unchanged). If the status quo does not pass, this row fails with it and the 19:44 expectation was wrong | "A measured motion through the medium kills P2." |
| `mechanics/hist-kepler-third-law`, `hist-moon-test` | The 19:44 entry: "P1–P3: Einstein's equations, whose slow-motion limit is Newton's law. Periods go as a^(3/2); the Moon falls as an apple does, scaled by the inverse square", "PASS, identical to the status quo, if the borrowed gravity module has the observable". The status quo has them in `modules/eras_mechanics.py`. Borrowed, those two observables only. | PASS, identical to the status quo's answer; the same proviso | "A departure from the inverse square in the solar system beyond the relativistic terms kills P3." |
| `cosmology/tolman-surface-brightness` (not counted) | No line above names it. P1 with P4 and P5: the row's cosmology is general relativity with flat ΛCDM's background, light on the cone of one metric, photons conserved. Then the luminosity distance is (1 + z)² times the angular-diameter distance and the bolometric surface brightness of identical objects falls as (1 + z)⁻⁴, whatever the expansion history: the exponent asked is 4. It is the same statement as the row's answer on supernova time dilation (one factor of 1 + z of the four). The status quo's calculation, borrowed. | **FAIL**, as the status quo and every expanding row: the two published analyses disagree with each other (an exponent near 1 for ultraviolet disks, 2.6 to 3.4 for cluster ellipticals) and neither is corrected for the evolution of galaxies, of which the model has no account | The eval cannot kill: it assumes identical galaxies at all redshifts. An exponent other than 4 for objects shown not to evolve would kill the metric expansion (P1 with P5). |
| `atomic/muonic-lamb-shift` (not counted) | The 19:44 entry puts muonic atoms out of scope "except one-electron levels by P8". The 2S–2P interval of a muon bound to a nucleus is a one-body level interval, and P8 says of it what it says of hydrogen's, where the row answers and fails: the level of the flow depends on n alone, whatever the mass of what is bound, so 2P and 2S coincide. No vacuum polarization, no effect of the size of the nucleus. Answer: zero, in every case. The refusal was inconsistent with the hydrogen cell. | **FAIL**, by a wide margin (the measured shift in muonic hydrogen is about 200 meV, of which the status quo's note attributes 205 to vacuum polarization) | Observed: the one-body flow is dead as an account of intervals within a shell, as the hydrogen Lamb-shift cell already shows. |

**What stays refused, and why.** In the same modules of the status quo: Kaufmann's experiment
(`electron.speed_from_magnetic_rigidity`) and the neutrality of matter need the charge and its coupling to the
field, which went with P9; the measured G and the Earth's mean density are declined by the 19:44 entry ("G is
the medium's curvature stiffness, a material constant that the model consumes"). No cell is added for them.

### How the second batch fared (added after the six evals were run at 21:07 PST; nothing above was changed)

The entry above was committed at 21:06 PST (commit bf55103; its heading says 21:08), the cells after it.

| expected | eval | what happened |
|---|---|---|
| PASS, identical to the status quo | `electromagnetism/fizeau-drag` | PASS, 0.6σ; answers and χ² identical to the status quo's |
| PASS, identical | `electromagnetism/sagnac-earth-rotation` | PASS, 1.3σ; identical |
| PASS, identical | `mechanics/hist-kepler-third-law` | PASS, 0.0σ; identical |
| PASS, identical | `mechanics/hist-moon-test` | PASS, 0.1σ; identical |
| FAIL, as the status quo | `cosmology/tolman-surface-brightness` | FAIL, 70.1σ, closeness −5.9%; identical to the status quo's cell |
| FAIL by a wide margin | `atomic/muonic-lamb-shift` | FAIL, 6415σ, closeness 16.4% (the status quo: TENSION, 4.6σ) |

Six of six as expected. The four passes are on evals that count; they are the status quo's answers and were
expected at 19:44, before those evals were read. Nine observables remain that neither this ledger nor the README
covers (the ten named above less Tolman's test).

## Withdrawn on review, 21:20 PST (by the lead)

Kepler's third law and the Moon test, answered at 21:07 by a borrow of the status quo's Newtonian-limit module
(PASS, identical), are declined again. The reviewer's finding: no other row built on borrowed general relativity
was given these cells, and the fork was made to decline them an hour earlier; the mechanics pack became a counted
pack tonight, so the borrow would have shown this row passing Newton's age where string theory shows nothing. One
rule for every such row: the added gravity tests (graviton mass, short-range law, the solar-system quadrupole, wide
binaries) are answered by all of them; Kepler and the Moon by none. Fizeau and Sagnac stay: they are the classic
tests of a medium, and this row is one.

