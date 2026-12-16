# fluid4d: what was removed in version 0.5, one removal at a time

Each row is one commit. The numbers are the harness's, from `./pe run -t fluid4d` with probes on the
packs the removal touches and the scoreboard rebuilt; the cells of untouched packs are those of the
baseline run of version 0.4 made the same evening (2026-12-15). "Firm passes" are strict passes on
counted evals. "Own-code firm passes" are firm passes computed by the model's own code where the status
quo is silent or does worse. "Breadth" is the mean closeness over counted packs with out of scope
scored zero.

| step | description length (bits) | knob bits | shared core | imported share | firm passes | own-code firm passes | answers on counted evals | breadth |
|---|---|---|---|---|---|---|---|---|
| 0.4 as found | 74,756 | 219.7 | 0.03 | 0.51 | 27 | 0 | 38 | 58.9% |
| 1. P11 (liquid drop) and the `matter` borrow removed | 62,485 | 100.1 | 0.06 | 0.52 | 27 | 0 | 34 | 53.9% |
| 2. P9, P10 and the Dirac form of P8 removed; P8 cut back to the one-body Madelung case | 40,370 | 80.5 | 0.03 | 0.65 | 26 (see note) | 0 | 31 | 49.8% |
| 3. P6 (the galaxy law) removed after the one-medium attempt failed | 33,663 | 53.2 | 0.00 | 0.87 | 26 | 0 | 29 | 40.5% |
| (not a removal) the quantum pack answered by the ledger; supernova time dilation and the Shapiro delay of GW170817 answered | 43,871 | 53.2 | 0.00 | 0.91 | 27 | 0 | 35 | 41.0% |
| 4. the typed N = 55 ± 5 replaced by a computed bracket | 47,171 | 56.5 | 0.00 | 0.73 | 27 | 0 | 35 | 40.1% |
| (not a removal) graviton mass, wide binaries and the short-range law answered; final run at 20:08 PST on a board whose counted set had changed (75 counted evals; two dynamics evals uncounted by reviewers) | 49,043 | 56.5 | 0.00 | 1.00 by the harness's later definition (0.69 in borrowed files) | 25 | 0 | 33 | 40.9% |
| (not a removal) the count of e-folds taken from the exact solution; scoreboard of 20:14 PST | 51,979 | 56.5 | 0.00 | 1.00 (0.62 in borrowed files) | 25 | 0 | 33 | 40.9% |

Note on the count of firm passes: between steps 1 and 2 a reviewer's commit (8de0ae3) made
`electromagnetism/michelson-morley` shown, not counted. That eval was one of the 27; the model still
passes it with the borrowed calculation. No firm pass was lost to a removal in steps 1 and 2.

## 1. P11, the liquid drop, and the borrowed thermodynamic identities

Removed: `modules/nuclear.py` and `observables.d/nuclear.yaml` (a borrow of `liquid-drop`'s module with
five fitted coefficients and six fitted error bars, 120 knob bits and 9,768 bits of borrowed code), and
`modules/matter.py` with `observables.d/matter.yaml` (a borrow of the status quo's thermodynamic
identities, 5,136 bits).

Cells lost: four counted nuclear cells, all of which failed strictly (binding energies 50.6% closeness,
charge radii 64.6%, separation energies 44.8%, shell gaps 47.0%), three uncounted nuclear cells (mirror
differences, light nuclei, excitation energies), and two uncounted `matter` cells that passed as the
status quo's own calculation. No firm pass was lost.

Why: nothing in P1–P10 constrains a nucleus. The drop's coefficients were another row's fit, two of its
five terms are not continuum mechanics, and the stated errors were residuals of that fit. The model is
out of scope on nuclei and on bulk matter, and the row now says so.

## 2. P9, P10 and the Dirac form of P8

Removed: `modules/fluctuations.py` (Bethe's mean excitation energy), `modules/twoelectron.py`
(Hylleraas's variational calculation and the first-order methods), the Dirac levels, the invariant-mass
recoil rule, the finite-size shift and the Bethe–Welton shift in `modules/atomic.py`, the charge of
3 bits for Bethe's cutoff, the 17-bit grid literal, and `modules/particle.py` with its one declined
observable (its reason cited P9). The derivation scripts 04 and 05, which checked the removed modules,
went with them. Own code fell from 39,248 to 17,024 bits.

Kept: the one-body non-relativistic levels, E_n = −μc²(Zα)²/2n². This is what the medium's own
structure contains of quantum mechanics: Madelung's theorem (1927) that an irrotational flow with
capillarity ħ²/(4m²ρ) and a compact phase obeys the one-body Schrödinger equation. It is the 0.3 form
of P8, the one the Lean files cover. It is still a postulate (the capillarity and ħ are put in), it is
still the status quo's physics at a lower order (`same_physics_as: status-quo`), and its cells are the
same as the rows `bohr` and `quantum-mechanics` give for one electron.

What does not follow from the medium, and is therefore gone: spin and Dirac's equation (Takabayasi's
variables are a rewriting, not a derivation); the electromagnetic field and its zero-point motion (not a
mode of this medium); two electrons (one wave in six dimensions; a flow in three gives Hartree's mean
field only).

Cells lost or worsened, all of them strict FAILs before and after:

| eval | counted | 0.4 | now |
|---|---|---|---|
| `atomic/hydrogen-levels` | yes | FAIL, closeness 79.9% | FAIL, 46.6% |
| `atomic/helium-ionization` | yes | FAIL, 57.0% | out of scope |
| `atomic/heliumlike-term-values` | yes | FAIL, 74.4% | out of scope |
| `atomic/hydrogenlike-ionization` | no | FAIL, 68.6% | FAIL, 41.8% |
| `atomic/heliumlike-ionization` | no | FAIL, 56.3% | out of scope |
| `atomic/hydrogen-fine-structure` | no | FAIL, 73.7% | FAIL, −17.5% (answered as zero: the flow has no spin) |
| `atomic/hydrogen-lamb-shift` | no | FAIL, 53.7% | FAIL, −16.6% (answered as zero) |

The stated uncertainties of version 0.4 are gone as well: the one-body postulate leaves nothing
uncomputed, so it states none, and what it lacks is simply wrong.

## 3. P6, the galaxy law

This is the removal that costs cells that passed. It was decided by a rule written down before the
scores were read (LEDGER.md, addendum), after the attempt the session asked for: one dark component,
the cosmology's two numbers, nothing per galaxy, scored on both packs.

**What was tried** (derivations/07_one_medium_attempt.py; the full table, losers included, is
derivations/07_output.txt; derivations/08 has the two arguments it rests on):

1. *P1–P5 as written.* The dark component acts through gravity alone. A fluid at rest in a potential has
   a density that is a function of the potential, so its rotation curve is fixed by its equation of
   state and not by the visible mass: d ln v/d ln M_b = 0 where +0.25 is measured (derivations/08, part
   A). Scored as Newton's law from the visible mass plus the cosmic share of dark mass (5.25 times the
   visible, from Ω_m and the baryon density) either outside or inside the radius probed: strict FAIL on
   every SPARC eval at both bounds (rotation curves χ²/dof 20.8 and 16.6; binned acceleration relation
   242 and 91) and on every lensing eval (KiDS 17.0; the three reductions of Mistele et al. 33.9, 42.5,
   113 with the share inside). The solar system and the lensing-to-dynamical mass ratio pass.
2. *The route of the literature* (Berezhiani and Khoury 2015): a condensed phase with P ∝ X^(3/2) whose
   phase couples linearly to visible matter. The phonon force is then √(a₀ g_N) added to g_N, with no
   interpolating function to choose (derivations/08, part B; only the exponent 3/2 gives a 1/r force,
   the quadratic minimum of P5 gives r^(−2/3)). It costs the shift symmetry P5 assumes and the
   universal coupling of P4. Scored with a₀ from Λ as in 0.4: rotation curves PASS at χ²/dof 4.75 (0.4:
   4.47), binned relation TENSION at 2.93 (0.4: PASS, 1.85), Tully–Fisher PASS at 1.24; **solar system
   FAIL** (χ²/dof 1.6 × 10¹⁵: the added force is 7.5 × 10⁻⁸ m/s² at Saturn); **every lensing eval
   FAIL** because light does not feel the phonon force (KiDS 21.9 with no halo inside, 17.0 with the
   cosmic share inside). This is the published result for superfluid dark matter (Mistele, McGaugh and
   Hossenfelder 2023), reproduced here with this model's numbers.
3. *Not candidates, run to show what they would buy* (declared so before their scores were read). With
   the disformal coupling whose factor is tuned to 2 so that light follows the phonon force (Berezhiani
   and Khoury, Eqs. 109–113: "not protected by any symmetry"): lensing as in 0.4 or slightly better
   (KiDS PASS 1.78; Mistele's reductions PASS 0.70, TENSION 2.77, FAIL 4.07), the solar system still
   FAIL. With the law of 0.4 plus the cosmic share of dark mass inside every radius: the two lensing
   evals that measure a zero point improve (1.66 and 1.13 against 3.64 and 4.68), as the ledger said
   they would because the sign of the recorded offset was known, while the two that measure the shape
   get worse (KiDS FAIL 4.28, deprojected TENSION 2.56) and every SPARC eval fails.

No variant passes both packs. The one variant without a FAIL in the galaxy pack is the contradiction
itself (0.4 as scored), in which the dark component that is five sixths of the matter in the cosmology
cells has no gravity in the galaxy cells.

**What each half costs.**

- *Keep P5, drop P6* (done): the cells below are lost. No firm pass is among them: the two counted ones
  were marginal, in-sample passes.
- *Keep P6, drop the dark matter of P5* (not done): the cosmology pack with Ω_m = Ω_b fails 12 of its
  16 evals outright and is in tension on one more; the acoustic scale is off by χ²/dof 1.7 × 10⁶, the
  BAO evals by 80 to 340, the binned supernova evals by 13 to 32 (derivations/07_output.txt, second
  block). Of the six firm passes of the cosmology pack four would be lost (the binned supernovae of
  Pantheon+ and of DES, DESI's BAO, the acoustic scale) and the distance-ladder cell would go from
  TENSION to FAIL.

| eval | counted | 0.4 | 0.5 |
|---|---|---|---|
| `galaxies/sparc-rotation-curves` | yes | PASS (in-sample, marginal), closeness 93.0% | declined |
| `galaxies/kids-lensing-rar` | yes | PASS (marginal), 90.3%, χ²/dof 1.54 | declined |
| `galaxies/sparc-rar-binned` | no | PASS (in-sample), 98.0% | declined |
| `galaxies/sparc-btfr` | no | PASS, 93.8% | declined |
| `galaxies/sparc-outer-from-inner` | no | PASS (in-sample), 81.6% | declined |
| `galaxies/lensing-rar-deprojected` | no | PASS, 98.2% | declined |
| `galaxies/lensing-btfr` | no | TENSION, 81.7% | declined |
| `galaxies/lensing-circular-velocity` | no | FAIL, 79.6% | declined |
| `dynamics/solar-system-extra-acceleration` | yes | PASS, own term added to the status quo's | PASS, now identical to the status quo's |
| `galaxies/slacs-light-vs-matter` | yes | PASS | PASS, unchanged (one metric) |

Removed with P6: `modules/medium.py`, the response law and the tie a₀(Λ), the parameters
`response_law` and `upsilon_scatter_dex`, and the three charges (12 + 3 + 1 bits). The galaxy pack's
closeness falls from 93.0% to 0.2%, and the share of the board that is this row's own answer from 10.3%
to 1.0%. The recorded out-of-sample lensing result of version 0.4 stands as it was (README of 0.4, Known
failures 2, and the first block of derivations/07_output.txt): the shape of that law held to 1 Mpc and
its zero point was low by 14–15% in speed.

What the model now says about galaxies: the lensing mass equals the dynamical mass; there is a cold
dark component, 5.25 times the visible matter on average, whose distribution it cannot compute; wide
binary stars are Newtonian; clusters hold dark mass. It does not explain why rotation curves follow
the visible matter as tightly as they do. That regularity, which version 0.4 took as a postulate, is
now an unexplained fact for this model, as it is for the status quo.

## 4. The typed number of e-folds

Removed: the parameters `efolds: 55` and `efolds_spread: 5` (10 bits). Added: one measured input, the
amplitude of the primordial scalar fluctuations, 10⁹A_s = 2.1 (Planck 2018 VI, Table 2, page 16, printed
"2.100 ± 0.030"; 7 bits), one two-digit coefficient of the calculation (the 11 of the neutrino
temperature, 7 bits), and own code that computes N (3,300 bits in its first form, 6,200 with the exact
solution). By the harness's count the knob bits go *up* by 3 (53.2 to 56.5) and the description by those
bits. What went down is not counted by it: the 55
was typed by someone who knew that the measured tilt needs N near 57, and the ±5 was the textbook
range. The eval is listed under `changed_after_data` in the manifest, because this change was made with
the measured tilt in view, although it moves the answer away from it.

The computation (module docstring of `modules/cosmology.py`): a scale leaves the horizon when k = aH;
the amplitude fixes H at that moment; after inflation the breathing mode oscillates until its energy is
heat, and from then on entropy is conserved down to today's black body. The one quantity the model
cannot compute is the density at which the energy became heat, because the decay of the breathing mode
depends on which matter fields exist. Two bounds are certain: not faster than instantly, and not later
than the freezing of the neutron-to-proton ratio (a temperature of the order of their mass difference,
1.3 MeV, from the constants). The answer is the middle of the bracket and the stated uncertainty is its
half-width.

| | 0.4 (typed) | 0.5 (computed) | measured |
|---|---|---|---|
| | 0.4 (typed) | 0.5, first form (slow-roll count) | 0.5, final (exact solution) | measured |
|---|---|---|---|---|
| N at k = 0.05/Mpc | 55 ± 5 | 48.7 ± 7.1 (41.6 to 55.8) | 48.9 ± 7.1 (41.8 to 55.9) | – |
| n_s | 0.9650 ± 0.0031 | 0.9606 ± 0.0057 (0.9540 to 0.9654) | 0.9595 ± 0.0060 (0.9527 to 0.9646) | 0.9649 ± 0.0042 |
| r at k = 0.002/Mpc | 0.0035 | 0.0039 (0.0031 to 0.0052) | 0.0041 (0.0032 to 0.0054) | < 0.058 |
| verdict on `cosmology/planck2018-primordial` | PASS, 0.0σ, closeness 100.0% | PASS, 0.6σ, 99.5% | PASS, 0.8σ, 96.5% | |

The first form kept the slow-roll relation between N and the field value, N = (3/4)[(x − ln x) − …].
A check against the exact homogeneous solution (derivations/09_efolds_check.py) showed that this
relation counts 1.4 to 1.5 e-folds too few to the true end of inflation and overstates the density
there by a factor 1.8; together they put the point of horizon exit 1.3 e-folds too early and the tilt
0.001 too high, in the direction of the measurement. The module now integrates the exact solution. The
formulas for the tilt and the tensor ratio at the exit point are still first order in slow roll;
second-order terms are a few parts in 10⁴ and are not included.

The pass is weaker and the prediction is wider, which is what the postulates support. Instantaneous
reheating gives 0.9646, the measured tilt within a tenth of its error; the latest reheating gives
0.9527, which is 2.9 of the measurement's standard deviations low. So the measured tilt says, within this model, that
the medium reheated early. With the Standard Model's fields the breathing mode would reheat late enough
to cost a few e-folds; the model cannot use that, because it has no particle content.
