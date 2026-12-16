# fixer-1: integration fixes, session 3

Started 2026-12-15 20:19 PST. Integration work the eval and theory builders left behind. One section per item.

## 1. standard-model README

The section "What is borrowed" named 5 modules; the generator takes 21 modules and 4 helper files (48 observables),
listed in `theories/standard-model/observables.d/borrowed.yaml`. The section now lists them by pack and says how to
read the count: the row went from 8 to about 34 firm passes because it now contains quantum theory and classical
electrodynamics as limits (nesting), not because of new evidence; every answer is the status quo's code; the counts
of the parts cannot be added.

## 2. Modules of the status quo assigned to parts (table `CUT` in sync_from_status_quo.py)

At 20:19 PST the generator listed one module as not yet assigned.

| module | assigned to | why |
|---|---|---|
| `time_dilation.py` (`cosmo.time_dilation`: evals cosmology/supernova-time-dilation, cosmology/supernova-spectral-aging; added by pk-decisive, committed about 20:20 PST) | `general-relativity` and `lambda-cdm` (through the function `relativity()` both share) | The module's own derivation uses only light on null geodesics of a Robertson-Walker metric: an interval stretches as the wavelength does, whatever the expansion history, the curvature or the fitted numbers. That is general relativity with a homogeneous universe and needs none of Lambda-CDM's six numbers, so the smaller part has it too. It is an exception to general-relativity's pack reason for cosmology ("the matter content and Lambda are inputs"), because nothing fitted enters. |
| `wide_binaries.py` (`binary.internal_acceleration_ratio`: the two uncounted wide-binary evals of the galaxies pack; added by pk-decisive) | `general-relativity` and `lambda-cdm` (also through `relativity()`) | The module is Newton's two-body problem in an external field, where the uniform part of the field cancels from the relative motion; in general relativity that is the strong equivalence principle. No dark matter and no fitted number enter (the module says a smooth halo adds only to the tide, which it does not compute). |
| `external_field_quadrupole.py` (`orbit.external_field_quadrupole`: dynamics/saturn-external-field-quadrupole; pk-decisive) | `general-relativity` and `lambda-cdm` | The same cancellation for the Sun and its planets: only the Galaxy's tide is left. The module assumes a flat Galactic rotation curve at the Sun, an observed property, and says so. |
| `short_range_gravity.py` (`gravity.yukawa_strength`: gravity/short-range-inverse-square; pk-gravity2b) | `general-relativity` and `lambda-cdm` | The answer zero is Poisson's equation of the linearized field equations in three space dimensions. Doubt: the module's second premise, that no light boson couples to bulk matter, is the Standard Model's field content, so the zero strictly needs both parts; I assigned it to the part that predicts the law of gravity, and `standard-model` declines it ("contains no gravity"). If the owner reads it as a two-part answer it belongs in `NO_SINGLE_PART`. |
| `proton_decay.py` (`proton.decay_signal_events`: particle/proton-decay-superkamiokande; pk-limits) | `standard-model` | Baryon number is an accidental symmetry of the renormalizable Lagrangian; the module's chain uses nothing else. |
| `cmb_spectrum.py` (`cmb.monopole_spectrum`: cosmology/cmb-spectrum-firas; pk-decisive) | no single part (`NO_SINGLE_PART`) | Needs Planck's distribution and free photons in an expanding metric in one calculation. `thermodynamics` has the first, `lambda-cdm` the second; each declines with a reason that names the half it lacks, and only the status quo as a whole answers. This is the instruction of the lead and of the module's author. Note the tension: given the temperature, which the eval supplies, the number computed is Planck's law alone; what the expansion contributes is the statement that the form survives. |
| `matter_wave_gravity.py` (`matterwave.newton_constant`: cross/big-g-matter-wave; pk-cross) | no single part | The phase of a matter wave (quantum theory) in the field of a source mass (gravity). Reasons as its author proposed: the relativity parts have no matter waves; standard-model and quantum-theory have no source of gravity. |

docs/PARTS.md now separates "no single part" (deliberate, with what is needed) from "not yet assigned" (nobody has looked).

On `time_dilation.py` the lead and the module's author suggested lambda-cdm only. It is in both relativity parts here,
because `general-relativity` already answers cosmology/cmb-temperature in its own module by the same argument (photons on
null geodesics of a homogeneous metric, whatever the expansion history), and a part cannot consistently have one and
decline the other. lambda-cdm contains general-relativity, so it has the cell either way. One line in `relativity()` moves it.
| `white_dwarf_binaries.py` (`binary.orbital_decay_from_masses`: dynamics/pulsar-white-dwarf-orbital-decay; pk-gravity2b) | `general-relativity` and `lambda-cdm` | Kepler's law and Einstein's quadrupole formula, no dipole radiation. |
| `surface_brightness.py` (`cosmo.surface_brightness_dimming`: cosmology/tolman-surface-brightness, not counted; pk-decisive) | `lambda-cdm` only | The (1 + z)^4 law is the metric's, but the module needs the angular-size distance of the fitted background (Omega_m), which general-relativity alone does not have. The module looks the cosmology module up by the name the status quo gives it; the generator enters the borrowed module under that name (`also_as`). |
| `collapse_radiation.py` (`collapse.spontaneous_radiation_counts`: quantum/collapse-radiation-gran-sasso; pk-limits) | `quantum-theory` and `standard-model` | Unitary evolution with no collapse term; a quantum field theory is a quantum theory, so the Standard Model has the cell for the same reason it has the Bell cells. |
| `nucleosynthesis.py` (`cosmo.primordial_helium`: cross/primordial-helium; pk-cross) | no single part | The Friedmann equation (general relativity), the weak rates (Standard Model) and the law of mass action (thermodynamics) in one calculation. lambda-cdm as cut here is the expansion history and its fitted densities and contains no weak interaction, so it declines too. |
| `gw_dispersion.py` (`gw.dispersion_amplitude`: dynamics/gw-graviton-mass; pk-gravity2b) | `general-relativity` and `lambda-cdm` | The linearized field equations have no mass term and no length. |
| `constants_drift.py` (`constants.alpha_drift`: lorentz/fine-structure-drift; pk-gravity2b) | `general-relativity`, `lambda-cdm` and `standard-model` | Zero by postulate in the module ("no calculation stands behind it"). Each part has the postulate on its own account: local position invariance in the equivalence principle, constant couplings in the Standard Model's Lagrangian. It is a null that two parts pass for different stated reasons, and it is one cell of the status quo. |

Spot checks after these assignments (no probes, 20:31 PST): general-relativity and lambda-cdm PASS the pulsar-white-dwarf
decay (0.1 sigma), the Saturn quadrupole (1.0), the short-range law (0.0) and wide-binaries-banik2024 (0.4), and FAIL
wide-binaries-chae2023 (9.4 sigma, not counted), as the status quo does; lambda-cdm PASSes the Tolman test (2.6 sigma, not
counted); standard-model PASSes proton decay (0.1) and, with quantum-theory, the collapse-radiation null (2.1); every
part declines the three no-single-part evals with its own reason.

One change to how reasons are generated came with this. A new eval in one of relativity's own packs (gravity,
dynamics, lorentz, cosmology, galaxies) that no taken module answers used to be declined with the default reason, "no
quantum theory of matter", or, in general-relativity's dynamics pack, with the reason written for the one eval about
the push of Lambda on the planets. Both were false for the evals that landed tonight (dynamics/saturn-external-field-quadrupole,
the wide binaries). Those packs now carry no generated reason in lambda-cdm (and none for dynamics, gravity and lorentz in
general-relativity): an unassigned question there shows as a plain abstention and is listed under "not yet assigned" in
docs/PARTS.md until it is assigned. The Lambda reason is now attached to its observable, `orbit.anomalous_acceleration`.

The atomic modules the brief names (`atomic_collisions`, `zeeman`, `atomic_alkali`, `xray_lines`, `history_atomic`) were
already in `standard-model`'s take when I started; `dark_energy` and `relativistic_species` were already in `lambda-cdm`'s.
Spot check after the change (no probes): general-relativity PASS on both supernova time-dilation evals
(0.2 sigma each, borrowed); lambda-cdm's cosmology pack unchanged apart from those two cells.

## 3 and 9. Generated scope and borrowed lists of other rows

Rerun: `derivations/scope.py` of timescape, mog-stvg, aest and lerner-static-euclidean; geometric-unity's
`sync_out_of_scope.py`; `sync_borrowed.py` of wolfram-model, string-theory, loop-quantum-gravity, lqg-linear-dispersion,
asymptotic-safety and superfluid-dark-matter. What changed:

- The four scope rows and geometric-unity decline the observables of the evals that landed since their last run
  (the fine-structure interval, the wide binaries, cosmological time dilation, N_eff, and others), each with its pack's reason.
- Two pack reasons were false for a new question, so I added reasons by observable in the scripts (marked as mine).
  timescape's cosmology reason ("the printed solution has no radiation era") says nothing about time dilation, and its
  galaxies reason (no law for the dark matter) says nothing about a pair of stars; mog-stvg's cosmology reason ("no
  expansion history is printed") is beside the point for time dilation. The new reasons say what is true: these are
  metric theories, the stretch of intervals with redshift is expected as in general relativity (our reading, the
  sources do not treat it), and the row has no module for it. They remain unanswered and score zero. Writing the
  answer is a job for the row's owner, not for a fixer.
- Second pass at 20:33 PST, after more evals landed: the same scripts rerun. timescape's cosmology reason was again
  false for two new questions (the Tolman tests need a distance law, which its printed solution has), and they got the
  same kind of reason by observable. ERAS rows regenerated.
- string-theory, loop-quantum-gravity, lqg-linear-dispersion and asymptotic-safety borrow the status quo's Lambda-CDM
  whole. The status quo gained three separate modules of that same cosmology (`dark_energy.py`, which declines;
  `relativistic_species.py`, which returns its postulated N_eff; `time_dilation.py`). The four rows now borrow these too
  (one list in each `sync_borrowed.py`, three `borrow` lines in each module), so they answer or decline exactly as
  lambda-cdm does. Spot check (no probes): string-theory and lqg-linear-dispersion PASS planck2018-radiation-density
  (0.3 sigma, a restated input) and supernova-time-dilation (0.2 sigma), and decline dark-energy-density with the status
  quo's reason. None of this is a prediction of those theories; all of it is drawn as borrowed.
- Not changed: superfluid-dark-matter (its script lists four modules by hand and its owner's README describes them;
  it still does not answer the three new cosmology questions) and wolfram-model (it borrows no cosmology and declines
  dark energy itself).

## 4. Pack READMEs and evals/ERAS.md

- `evals/electromagnetism/README.md` had two tables written by two helpers. It is now one pack README with one table
  of the 14 evals in order of year: scored data, numbers, whether counted, who answered (read from `results/` at
  20:23 PST, runs without probes; the time is stated in the file), and the wrong theory each eval calibrates. The
  prose of both helpers is kept. Two statements were out of date and are corrected: Franck and Hertz is no longer
  "left for a later round" (it is `atomic/franck-hertz-1914`), and the bullet that said quantum theory with
  electromagnetism "is not a crossing of sectors" now says what the new `sectors` keys say (six evals declare both) and
  why that still does not separate a unified theory from a stapled one (both are one theory in the status quo).
- `evals/mechanics/README.md` already had one table; it gains the year, who answered and the wrong theory per eval.
- `evals/ERAS.md`: the hand-written tables are untouched. `docs/session3/eras_rows.py` appends a generated section
  with one row for every eval that has none above it (51 when first run), reading year, sectors, counted and the
  first citation from each `eval.yaml`; `--check` fails when it is stale. It must be rerun when evals are added.
- Added at the lead's request: the rows pk-decisive wrote for its six evals (in docs/session3/pk-decisive.md) are now
  in `evals/cosmology/README.md` (two questions in "What is asked", and a paragraph saying the opening count is
  that of the first two sessions), `evals/dynamics/README.md` (the Saturn row) and `evals/galaxies/README.md` (the two
  wide-binary rows and why they are not counted). The three OBSERVABLES.md files already had the observables.

## 5. radiation/alpha-decay-half-lives: two nuclides where two tables disagree

Ran eng-radioactivedecay, status-quo and geiger-nuttall-law on the eval (20:26 PST, no probes) and rescored their
answers with and without samarium-146 and platinum-190 (`docs/session3/alpha_decay_two_nuclides.py`). ICRP-107 is
51.5 % above the ENSDF target on samarium-146 (eval error 10.3 %, 4.0 sigma in log10) and 30.8 % above on platinum-190
(3.2 %, 8.3 sigma). All three rows FAIL with and without the two; closeness moves by 0.3 points at most; both nuclides
are in the dev split, so no holdout number moves. The README of the eval now has a section with these numbers and
says that the samarium-146 half-life is reported to be disputed, not verified here. Targets and errors are unchanged.

## 6. _patchwork re-cut as the control for fluid4d 0.5

The fixture stapled atoms (dirac, quantum-mechanics), nuclei (liquid-drop) and bulk matter (status-quo), which fluid4d
0.5 no longer answers, and lacked the cells fluid4d gained. It now staples exactly fluid4d's sectors: gravity,
dynamics, lorentz and the Lambda-CDM background from status-quo; galaxies from mond; the primordial tilt from
starobinsky-inflation; the two Newtonian-limit cells and the two light-cone cells from status-quo; light in moving
water from fresnel-ether-drag; the Bell and GHZ cells from local-hidden-variables; the delayed-choice cell from
semiclassical-radiation. Its hand-written switch module is deleted; it has a claims block and declines the rest with
one reason. The generator gained one option for this (`call: False`: declare a lender whose module is reached through
another borrowed module, because the sdk refuses to register an observable twice).

Runs without probes, 20:24 to 20:30 PST, evals still landing (144 on disk at the end, 100 counted):

| | _patchwork 0.2 | fluid4d 0.5 |
|---|---|---|
| counted evals answered | 40 | 40 |
| firm passes | 32 | 31 |
| description length | 117,784 bits | 117,871 bits |

At 20:31 PST fluid4d gained answers to the wide binaries and to Saturn's quadrupole (MOND's external-field effect from
its own galaxy law); the fixture now takes mond's two modules for the same cells. Rerun on those evals for both rows
(20:32 PST): 41 counted evals answered each, firm passes 32 against 31, five strict FAILs each (the four Bell and GHZ
cells and Saturn), description length 123,320 bits for the fixture against 126,655 for fluid4d.

The one choice that moves the comparison: with the Fizeau cell borrowed from the status quo's `tabletop.py` (fluid4d's
exact answer, in a file with seven unused answers) the fixture costs 126.0 kbit; with Fresnel's module 117.5. I took
Fresnel's, by length and not by score (both pass), and the README states both numbers. Before the re-cut the fixture
stood at about 150 kbit (the lead's figure). Honest reading: the staple and fluid4d are equal on this board to within
one firm pass and 0.1 kbit; the 8 kbit by which fluid4d would have "won" against the first re-cut was an artefact of
which file a cell is borrowed from.

## 7. 'energy_budget: not addressed' for strong-phenomenology and thermodynamics

The claims block of a part is hand-written in its `theory.yaml`; the generator does not write it. I added the key to
the two manifests by hand and put a guard in the generator: a part that takes neither the gravity nor the cosmology
module and lists nothing unseen must carry `energy_budget: not addressed`, or the generator stops with the names
(it stopped on exactly these two before the edit). general-relativity keeps its empty list without the key: for a
row that answers questions about galaxies, "nothing unseen" is a claim.

## 8. A test for the typed shares, and docs/CLAIMS.md

`docs/session3/claims_table.py` gained `--check` (writes nothing; fails if a typed share no longer follows from the
row's parameters, or if docs/CLAIMS.md is not what the manifests give) and two functions, `stale_shares()` and
`agrees()`. `tests/test_claims_table.py` calls them: a stale share now fails `python3 -m unittest discover -s tests`.
The test does not fail on a docs/CLAIMS.md that is merely behind the manifests, because twenty contexts edit
manifests tonight; `--check` does. docs/CLAIMS.md regenerated: strong-phenomenology and thermodynamics read "not
addressed"; the zero list is now general-relativity, conformal-gravity, dark-matter-emulator, mond, mond-simple-mu,
milne, newton, each of which answers questions about galaxies or the universe.

## Before the next full run: regenerate, in this order

Now one script: `tools/pre_run_sync.sh` (section 11). Evals landed every minute while this was written, and each one
makes the generated refusals stale. What the script runs, all idempotent, under a minute together:

    python3 theories/general-relativity/derivations/sync_from_status_quo.py --all          # parts, _patchwork, docs/PARTS.md
    python3 theories/general-relativity/derivations/sync_from_status_quo.py --all --check  # must print nothing
    for t in timescape mog-stvg aest lerner-static-euclidean; do python3 theories/$t/derivations/scope.py; done
    python3 theories/geometric-unity/derivations/sync_out_of_scope.py
    for t in wolfram-model string-theory loop-quantum-gravity lqg-linear-dispersion asymptotic-safety superfluid-dark-matter; do python3 theories/$t/derivations/sync_borrowed.py; done
    python3 docs/session3/eras_rows.py
    python3 docs/session3/claims_table.py
    grep -n "not yet assigned" docs/PARTS.md     # a module of the status quo nobody has assigned: edit CUT, rerun

A new module of the status quo that is in no part shows in docs/PARTS.md as "not yet assigned" and its eval as a plain
abstention in the parts it could belong to; it is never given a false reason.

## What is honest to claim, and what is not

- The parts' new passes tonight are nesting and borrowing. general-relativity and lambda-cdm gained seven cells in this
  pass: five passes on counted evals (time dilation twice, the Saturn quadrupole, the short-range law, the
  pulsar-white-dwarf decay) and the two uncounted wide-binary cells (one pass, one fail); lambda-cdm also the uncounted
  Tolman cell; standard-model gained two nulls (proton decay, and with quantum-theory the collapse-radiation bound). Every one is the status quo's module, and several are
  constant zeros ("the cheap pass of a null", as their authors wrote).
- `_patchwork` against `fluid4d`: equal to within one firm pass; the fixture is 3.3 kbit shorter at 20:32 PST. The
  comparison moved by 8.5 kbit on one choice of lender, so differences of that size mean nothing. The runs are without
  probes and were made while fluid4d was still being edited.
- Not checked by anyone else: the year and sectors in the generated ERAS rows are the eval authors' keys, copied; the
  "answered by" columns of the two pack READMEs are a reading of results/ at one time.

## 10. The rows whose limit is general relativity take every cell general-relativity has

string-theory, loop-quantum-gravity, lqg-linear-dispersion, asymptotic-safety and wolfram-model state that their
low-energy, classical or continuum limit is general relativity, and borrowed three or four whole modules of the status
quo. The row general-relativity has since gained cells from other modules (the two Newtonian-limit cells of the
mechanics pack, aberration, Fizeau, time dilation, the wide binaries, the Saturn quadrupole, the short-range law, the
pulsar-white-dwarf decay, the dispersion of gravitational waves), and these five rows showed "not implemented" there.

Mechanism, the same as before (borrowed and flagged, nothing retyped): each row's `derivations/sync_borrowed.py` now
reads what general-relativity borrows (`theories/general-relativity/observables.d/borrowed.yaml`, itself generated) and
takes every observable that is not already in its own list, not its own (`OWN`) and not declared in its `theory.yaml`.
It writes the `borrow` calls to a generated `modules/general_relativity_cells.py` and the declarations to
`observables.d/borrowed.yaml`. No list is kept by hand, so the next cell general-relativity gains arrives with
`tools/pre_run_sync.sh`. The four rows that borrow the Lambda-CDM background also take its two Tolman modules (one
answer, one refusal), as lambda-cdm does.

Checked without probes at 20:36 PST: string-theory, lqg-linear-dispersion and wolfram-model give general-relativity's
verdict on the moon test, Fizeau, supernova time dilation and the graviton-mass bound; lqg-linear-dispersion keeps its
own TENSION on vacuum dispersion. Each of these rows gains about ten borrowed passes by this. They are nesting, not
evidence: every one is the status quo's module run again, and nothing on the board tells these rows from general
relativity, which FINDINGS.md already says.

Two things the owner of a row may want to overrule: wolfram-model now answers supernova time dilation (the metric
alone) while its own manifest declines cmb-temperature, which general-relativity answers by the same argument; and
lqg-linear-dispersion takes general relativity's "no dispersion of gravitational waves" because its manifest says
everything but the photon's dispersion is the classical limit, though a granular space with a rest frame might be
expected to disperse gravitons too.

## 11. tools/pre_run_sync.sh

The regeneration commands above as one script, named in docs/PROCESS.md under "Before every full run". It runs the
generators in order (the parts first, because the rows of item 10 read general-relativity's generated list), then the
checks, and exits non-zero if a generator or check fails, if a module of the status quo is in no part, or if a
generated file changed and is not committed. It found `gw_dispersion.py` unassigned on its first run (assigned to the
relativity parts: the linearized field equations have no mass term).

## Left undone, and what I would do next

- `aest`, `mog-stvg` and `timescape` leave some new cosmology and gravity questions as plain abstentions, because their
  scope scripts have no reason for that pack; false reasons were replaced, none was invented.
- `superfluid-dark-matter` does not answer the new Lambda-CDM questions (its script lists four modules by hand).
- The four quantum-gravity rows that borrow Lambda-CDM do not borrow the status quo's galaxies module (halo recipes with
  ten fitted numbers); their galaxy cells stay unanswered.
- `short_range_gravity` is in the relativity parts with a recorded doubt; `time_dilation` is in both relativity parts
  where the lead and its author suggested lambda-cdm only (reason in section 2).
