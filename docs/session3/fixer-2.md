# fixer-2: integration fixes, session 3 (second pass)

Started 2026-12-15 20:46 PST, after fixer-1 (notes in [fixer-1.md](fixer-1.md)). One section per item of the brief.

## 1. Modules of the status quo assigned to parts (table `CUT` in sync_from_status_quo.py)

At 20:47 PST `tools/pre_run_sync.sh` listed two modules as not yet assigned.

| module | assigned to | why | doubt |
|---|---|---|---|
| `charge_neutrality.py` (`matter.net_charge`: particle/neutrality-of-matter-sf6; pk-limits) | `standard-model` | The module's derivation is the Standard Model's and nobody else's: the hypercharges of one generation of its fields are fixed, up to normalization, by the cancellation of the gauge anomalies, and the electron's mass term fixes the normalization. No other part has these fields. | One of the four conditions the module solves is the mixed anomaly of hypercharge with gravity, and the part says elsewhere that it "contains no gravity". I read that condition as a property of the field content (the sum of the hypercharges vanishes) that is required for the fields to be put consistently in a curved background, not as a calculation with gravity: no field equation of gravity and no value of G enters. A reader who holds that the condition is gravity's would move the module to `NO_SINGLE_PART` (standard-model and general-relativity); the three conditions without gravity leave a one-parameter family of hypercharges, in which the neutron need not be neutral. The module's own caveat (a right-handed neutrino with a Dirac mass only reopens that family) travels with it. |
| `quantum_hall.py` (`hall.plateau_resistance_difference`: electromagnetism/quantum-hall-graphene-gaas-2011; pk-cross) | `standard-model` | I read the module. What it computes is the Chern number of the filled bands of single electrons hopping on a square and on a honeycomb lattice in a magnetic field: the quantum mechanics of the electron with minimal coupling to the field, which is the non-relativistic limit of quantum electrodynamics, the same footing as the atomic and Zeeman modules this part already takes. Not `quantum-theory`: that part is the framework with no Hamiltonian of any system, and the integer comes out of two Hamiltonians. Not `maxwell-electrodynamics`: without a quantum of action the Hall resistance depends on the carrier density and has no steps (that answer is the row `classical-carrier-hall`, which fails); the part now declines with that reason. So it is not "quantum-theory + maxwell" as two parts either: neither half has an electron's wave equation in a field. | The lattice stands for a solid, and this part declines bulk matter elsewhere ("needs statistical mechanics as well"). The reason it is taken here all the same: the answer scored is the integer, which the module computes to be the same for two different lattices, and no thermal average or material constant enters. The two statements the module adopts as postulates (Thouless et al. 1982; Laughlin 1981) are results of quantum mechanics, named in the status quo's manifest as postulated and from memory; the part inherits that status, not "derived". |

Also added: two reasons by observable for `maxwell-electrodynamics` (the Hall steps; the neutrality of matter: "takes the
charge of every particle as an input"), in place of the pack's default, which would have read "no stable atom" on a
question about charge.

Checked without probes at 20:48 PST: standard-model PASS on both (0.5 sigma and 0.1 sigma; both the status quo's
module run again, so these are nesting, not evidence; the neutrality answer is a constant zero, "the cheap pass of a
null").

At 20:50 PST pk-optics2 committed `optics.py` (four observables of the matter pack) and said, per observable, which
part answers alone. Assigned as its author said:

| observable | part | why |
|---|---|---|
| `gas.refractivity` (helium from the atom) | `standard-model` | the two-electron Schroedinger equation with Coulomb forces (the non-relativistic limit of quantum electrodynamics, the footing of the atomic modules) and then the Lorentz-Lorenz step, which is classical electrodynamics and is contained as a limit. `maxwell-electrodynamics` declines: it has no atom from which to compute the polarizability. |
| `dielectric.liquid_index_from_gas`, `dielectric.condensed_dispersion_from_gas`, `gas.refractivity_extrapolation` | `maxwell-electrodynamics` (with `only`, no constants) and `standard-model` (the whole module) | the Lorentz local field and resonance terms, with the polarizability taken from the gas table in the question: no quantum input. The Standard Model has them by nesting (it contains what classical electrodynamics answers), not by a calculation of its own; the densities are inputs, so its usual reason for declining bulk matter (statistical mechanics) does not apply. |

Checked without probes at 20:53 PST: both parts reproduce the status quo's cells exactly, and those are not passes:
helium TENSION at 4.9 sigma (standard-model only), and FAIL on the three classical ones (chi2/dof 26.5, 55.8, 89.7).
The three fails are the status quo's own (the atom's polarizability assumed unchanged in the liquid; two fitted
resonances continued into the vacuum ultraviolet); the parts add nothing and hide nothing.

At 20:57 PST two more modules, assigned as their authors and the lead said:

| module | part | why | doubt |
|---|---|---|---|
| `muonic_lamb_shift.py` (`muonic_atom.lamb_shift`; pk-proton) | `standard-model` | bound-state quantum electrodynamics with the charge radius that electrons measure (lepton universality) | The status quo's answer is a lookup of three published coefficients (status word `lookup`, eleven parameters `postulated`); the part inherits the words. Its cells at 20:58 PST without probes: PASS at 2.8 sigma on atomic/muonic-hydrogen-lamb-shift, FAIL at 10.6 sigma on the view by radius source. |
| `photon_counting.py` (`photon.pulsed_coincidence_ratio`; pk-hom) | `quantum-theory` and `standard-model` | the Born probability that two detectors each absorb a quantum, for a stated state of the field and a unitary on its modes; no Hamiltonian of any system enters | Beyond states, the Born rule and tensor products the module uses the symmetric tensor product of identical bosons and Glauber's rule for an absorbing detector, both declared as adopted in its fragment. I counted them as framework, as the beam splitter of the delayed-choice answer already is; a reader who does not would leave the module to `standard-model` only. `maxwell-electrodynamics` declines with the reason it gives for the delayed-choice interferometer. Both parts PASS both (uncounted) evals, 0.7 and 0.2 sigma: the status quo's module run again. |

## 2. Pack READMEs

`tools/check_pack_readmes.py` (new, run by `tools/pre_run_sync.sh`) exits 1 and lists every eval directory whose name
does not appear in its pack's `README.md`. On its first run it listed 46 evals: 35 because `evals/particle` and
`evals/nuclear` had no README at all, and 11 missing rows. Added by hand: gravity (short-range-inverse-square),
dynamics (pulsar-white-dwarf-orbital-decay, gw-graviton-mass), lorentz (vacuum-dispersion-lhaaso, fine-structure-drift),
cosmology (the two Tolman evals), matter (bec-vortex-dipole). The count sentences were recounted from the case lists as
the harness scores them: lorentz eight evals and 28 numbers (was "six evals, 22"); dynamics ten counted evals and 25
numbers. The new READMEs of the particle and nuclear packs are tables written from each eval's own `title`,
`observable`, `year` and `counts`; no standings are typed there. The standings tables of the gravity, dynamics and
cosmology READMEs predate tonight's evals and were not extended (they are readings of results at one time; the board
is the current one); each README now says so next to the new rows. The four optical evals of the matter pack are their
author's to add (pk-optics2, asked 20:50 PST).

One thing the owner of the matter pack may want to settle: the README of the pack says the pack is a preview and not
summed, and `bec-vortex-dipole` is uncounted for that reason ("until it has at least three measured evals with error
models stated in advance"); three of the four optical evals are `counts: true`. Either the preview is over, and the
older note is stale, or the optical evals count in a pack that says it does not.

## 6 to 8. Oracle, scan, selftest, doctor (run once, 20:47 to 20:52 PST)

- `./pe oracle`: fixture regenerated, 13757 answers for 154 evals.
- `./pe scan`: 182 matches, 172 of them the oracle fixture (as intended). No row is flagged on any eval added tonight.
  Row matches, all on older evals: `n_s` 0.965 (declared fitted) against cosmology/planck2018-primordial 0.9649 in
  status-quo, lambda-cdm, string-theory, loop-quantum-gravity, lqg-linear-dispersion, asymptotic-safety and
  superfluid-dark-matter; dirac-milne's parameter `z_last_scattering` 1.040e+03 against planck2018-acoustic-scale
  1.0411 after a shift of three decimal places; two shifted coincidences in status-quo (`nuc_r_shell_fm` against the
  gyroscope target 37.2, `alpha_decay_r0_fm` against the electron anomaly). `./pe scan --weak`: 20 matches, the same
  plus the integers 197 and 239 in two status-quo modules against three galaxy-lensing targets. Reported to the lead
  and to audit-evals-a; nothing was changed in any row.
- `./pe selftest` on every eval: 152 ok, 1 skipped (cross/white-dwarf-mass-radius, no data), 1 failed:
  cross/primordial-helium, "noise is red". Cause: one scored number with sigma 0.0039 on a prior from 0 to 1, so one
  blind draw lands within five sigma about once in 26 runs; it did so twice running (TENSION, then PASS). Fixed with the repository's convention for one-number evals,
  `selftest: noise: expected` in its eval.yaml (target and error model untouched; audit-evals-a agreed; its author is
  released).
- `./pe doctor`: exit 0, 153 evals ok, 1 skipped.

## 3. Rows that were silent where their stated limit theory answers

Computed from the manifests (a cell reads "not implemented" exactly when the row declares nothing for the eval's
observable), for the 25 evals added after 20:11 PST; no run of the board was made.

- The five rows fixer-1 generated ("takes every cell general-relativity has": string-theory, loop-quantum-gravity,
  lqg-linear-dispersion, asymptotic-safety, wolfram-model) had every new cell of general-relativity.
- Ten rows of th-qg's pattern (`derivations/cut.yaml` read by `derivations/sync.py`, one script in ten copies) were
  never regenerated: `tools/pre_run_sync.sh` did not know the script. All ten were stale. The script is now run and
  checked there.
- Four of them take the status quo's gravity, dynamics (and lorentz) modules whole on the stated ground that general
  relativity is the row's limit: causal-sets, causal-dynamical-triangulations, einstein-cartan,
  swampland-quintessence. For these, `cut.yaml` has a new key `general_relativity_cells` and `sync.py` reads what the
  row general-relativity borrows (its generated `borrowed.yaml`) and takes every observable asked only in the packs
  gravity, dynamics or lorentz that is in a module the row has not taken, is not excluded by one of its takes, and has
  no refusal of the row's own (by observable or by pack: the row's refusal wins, so causal-dynamical-triangulations
  still declines the lorentz pack because of its preferred foliation). The borrowed cells carry the row's own status
  word and basis sentence (for swampland-quintessence: "our assumption, not the paper's"). Gained at 20:58 PST, without
  probes: the short-range law, Saturn's quadrupole, the pulsar-white-dwarf decay, the graviton mass (all four rows) and
  the drift of alpha (three rows), every one PASS and every one the status quo's module run again. These are nesting,
  not evidence: four of the five answers are constant zeros, and nothing on the board tells these rows from general
  relativity on them.
- Regenerating the other six gave every new eval the row's reason by pack or its default reason. Where the default
  would have been false for the question, the observable is now listed under a new key `no_reason` and stays a plain
  abstention: cosmic-fabric and hayashi-shirafuji-teleparallel on the short-range law ("no theory of matter" is not
  why); strained-spacetime on time dilation, the two Tolman evals, the spectrum of the background, the short-range
  law and the drift of alpha (the row has a cosmology of its own and says it is general relativity's in the solar
  system, so "matter, light and heat are inputs" is not why). No reason was invented.
- After the lead's and the second reviewer's words (21:00 to 21:05 PST):
  - **swampland-quintessence** (audit-rows-b): its borrowed cells rest on an assumption made here ("the field is assumed
    not to couple to matter or to light"), not on the paper, so all of them now carry `stated: false` and are drawn as
    implied (`sync.py` passes the key through from `cut.yaml`). The drift of alpha is no longer borrowed: it is
    declined with a reason ("the paper does not say whether the rolling field couples to light; if it does, alpha
    drifts"): no pass by silence where the row's one ingredient decides. The short-range zero stays, with the
    clause that a field with a range of the Hubble length adds no Yukawa term at 50 micrometres.
  - **string-theory** (audit-rows-b): the note of its alpha-drift cell says the zero follows from the row's premise of
    massive moduli (a `NOTES` table in its `sync_borrowed.py`).
  - **superfluid-dark-matter**: "gravity is general relativity throughout" (its summary), so its `sync_borrowed.py` now
    takes every cell of general-relativity it lacked (generated from that row's list, as string-theory's does): the
    short-range law, the pulsar-white-dwarf decay, the graviton mass, the drift of alpha, time dilation, and the
    Newtonian and special-relativistic limits (moon test, Kepler, aberration, Fizeau). Not taken: the wide binaries and
    Saturn's quadrupole, where the model's own phonon force could act and the paper (not on this machine) is not known
    to give a number; both are declined with that reason (`observables.d/out_of_scope.yaml`, generated). Spot runs
    without probes: nine borrowed cells PASS with the lender's numbers; the two declines read as written.
  - **timescape**: `borrow_general_relativity.py` now also takes whatever general-relativity borrows that is asked only
    in the packs gravity, dynamics or lorentz (five today: short-range law, Saturn's quadrupole, pulsar-white-dwarf
    decay, graviton mass, drift of alpha), on the statement the row already cites (Wiltshire 2007, abstract: "purely
    in general relativity"). Its scope list is regenerated after it.
  - **aest**: time dilation is borrowed on the paper's own statements (p.3: "the usual FLRW equations are satisfied",
    matter couples only to the metric), flagged `stated: false` because the paper does not treat supernova light
    curves. The wide binaries and the two Tolman questions are declined in words: the source gives no prediction for
    a binary in the Galactic field; the Tolman answer would be Lambda-CDM's and is not borrowed.
  - **mog-stvg**: the wide binaries are declined in words (the law is Newton's below 100 AU; beyond that it needs M0
    and r0, printed for galaxies and clusters only and not universal by the authors' own statement).
  - **fluid4d** has a maintainer again (fluid-4); its cells and the mirror in `_patchwork` are agreed with it (I edit
    the generator of `_patchwork` on its list; see the next section).
  - `tools/pre_run_sync.sh` now also runs `theories/timescape/derivations/borrow_general_relativity.py` and
    `theories/aest/derivations/borrow.py` (before the scope scripts). mog-stvg's copy of the first is not run: its list
    of four answers is kept by hand and the script copies general-relativity's whole list of constants, so a rerun
    would declare two constants the row does not use.
- Still open, for the rows' authors: the quantum-gravity rows that borrow the status quo wholesale neither answer nor
  decline the new cells of the standard-model part (proton decay, neutrality of matter, quantum Hall, collapse
  radiation, the optical evals, the Delft Bell test, the muonic Lamb shift, the photon coincidences) or
  galaxies/kmos3d-peak-speed: whether the Standard Model is their stated limit is their authors' statement to make,
  not a mechanical rule.

## 3b. `_patchwork` re-cut on fluid4d's list (21:05 PST)

fluid4d's maintainer (fluid-4, commits effc633 and 6ebcb5c) sent the list of what that row newly answers and declines;
the fixture must staple exactly the observables fluid4d answers. Added to the key `_patchwork` of `CUT`: the status
quo's `gw_dispersion`, `white_dwarf_binaries`, `time_dilation`, `surface_brightness` (the four modules fluid4d itself
borrows; the Tolman module reads the background of the cosmology take, which now also carries the name
`theory_module_cosmology`), the status quo's `short_range_gravity` (fluid4d answers that one with its own module,
zero at both ranges; the published row with the same answer is the status quo's), and semiclassical-radiation's
`pulsed_coincidences` (pk-hom gave fluid4d that module). The 14 observables fluid4d newly declines need no edit: the
fixture declines whatever it has no lender for.

Check (`/tmp` script, manifests only): fluid4d and `_patchwork` now answer the same 51 observables. Two observables
fluid4d declines are neither answered nor declined by the fixture (`constants.proton_electron_mass_ratio`,
`gravity.body_mean_density`: their evals forbid a constant the fixture consumes, so the generator leaves them
undeclared); both score zero either way. One difference remains below the level of observables: fluid4d declines
the two-photon interference case inside its wrapper and the fixture answers it with the lender's failing number;
both evals are shown, not counted. Spot runs without probes at 21:06 PST gave the same verdict and chi2 for both rows
on the short-range law, the graviton mass, the pulsar-white-dwarf decay, supernova time dilation, Tolman's dimming,
the delayed choice and the antibunching eval.

## 3c. Rows an eval or their own claims name, which had no answer (audit-rows-b, 21:10 to 21:15 PST)

Each was committed red (module, fragment, the expectation in words) before its first run, then run without probes.

| row | evals | what was added | expected | result |
|---|---|---|---|---|
| quantized-inertia | the two wide-binary evals (not counted) | its authors' printed Eq. 13 (arXiv:1908.01434, p.4, read from the PDF), status postulated | FAIL on both | FAIL at 125 sigma (Banik 2024: +1.16 dex where no boost is measured) and 17.8 sigma (Chae 2023). Its claims block no longer lists wide binaries as untested |
| mond-simple-mu | Saturn's quadrupole (counted), the two wide-binary evals | mond's two QUMOND integrals, borrowed, run with the simple function | FAIL on Saturn by more than mond; FAIL on Banik; at least TENSION on Chae | Saturn FAIL at 8.1 sigma (less than mond's 8.4, not more: that part of the expectation was wrong); Banik FAIL at 15.7 sigma; Chae PASS at 1.2 sigma (the expectation was wrong; uncounted and disputed) |
| teves | the same three | mond's integrals and function, flagged approximate (a lower bound for its own Bekenstein-Milgrom equation) | mond's verdicts | FAIL 8.4, FAIL 13.8, TENSION 3.5 sigma: mond's exactly. The Saturn cell is a counted FAIL the board did not show |
| newton | the two wide-binary evals | the external pull cancels from the relative motion: 0 dex (derived, two lines) | PASS on Banik, FAIL on Chae | PASS at 0.4 sigma, FAIL at 9.4 sigma |
| eds | supernova time dilation, spectral aging (counted), Tolman (not counted) | milne's two modules, which are written for any expanding metric, borrowed | PASS, PASS, near the other expanding rows | PASS at 0.2 sigma twice; Tolman PASS at 3.0 sigma, marginal |
| sm-lowest-order | particle/three-jet-rate-energy (counted) | the status quo's formula with the row's one-loop coupling (same_physics_as) | PASS or marginal | PASS, chi2/dof 2.60 against the status quo's 2.23 |
| e8-lisi | particle/proton-decay-superkamiokande | declined with its reason (the paper gives no rate) | out of scope with words | as written |

Two corrections to what I was told, both confirmed by the reviewer afterwards: Hees et al. (arXiv:1510.01369) print no
row for the simple interpolating function in their Table 2 or Table B1 (they start at nu_2), so mond-simple-mu's
quadrupole is this repository's number, checked only through the same integral on nu_2 (3%, two printed digits); and
the simple function's quadrupole at a0 = 1.1e-10 m/s^2 is slightly smaller than that of mond's function, not larger.

Counted cells that changed by this: mond-simple-mu and teves each gain a counted FAIL (Saturn); eds gains two counted
passes that every expanding row has; sm-lowest-order gains one counted pass the eval had foreseen. None is evidence
for a row that the board lacked.

Words only: the claims lines of dirac-milne and e8-lisi no longer say the board has no eval for helium or proton decay
(both rows decline those evals with reasons); the `selected_note` of cross/primordial-helium says the selected row
declines, and that of cosmology/dark-energy-density says the frozen row asymmetric-tensor does not answer.

## Small items from the lead and the reviewers

- dirac-milne: parameter `z_last_scattering` is `postulated` (adopted from arXiv:1110.3054 p.11), not `derived`. The
  scan's digit match (1040 against 100 theta* = 1.0411) was a coincidence (audit-rows-b read the page); the status
  word was the defect. No cell moves.
- geometric-unity: the higher-spin tower is the critique's inference, not the author's claim: moved from `unseen` to
  `unseen_note`; the dimensions note says the 13 + 1 split is our reading. CLAIMS.md regenerated.
- cross/primordial-helium: `selftest: noise: expected` (section 6 to 8).
- tools/pre_run_sync.sh also runs two reviewer checks that must print nothing (asked by fix-rows-b).

## Last sync before the final run (21:38 PST, on the harness after fe0cc24, "run what is charged")

- `tools/pre_run_sync.sh`: exit 0, "everything generated is current and committed". It now runs, in order: the parts
  generator; the borrow scripts of timescape and aest; every `scope.py`, `sync_out_of_scope.py`, `sync_borrowed.py`
  and `sync.py`; the ERAS rows and CLAIMS.md; the checks of the parts, of the ten `cut.yaml` rows, of ERAS and
  CLAIMS; `tools/check_pack_readmes.py`; the two reviewer checks that must print nothing; and the test that no
  generated file is uncommitted.
- `./pe oracle`: 13768 answers. `./pe scan`: 182 matches, 172 of them the fixture; the ten row matches are the old
  ones (section 6 to 8), none on an eval added tonight. `./pe scan --weak`: 15 matches (the five through
  superfluid-dark-matter's borrow are gone: from a stage the row no longer reads the status quo's atomic and particle
  modules).
- Spot runs from stages, without probes, of every row changed in this pass (30 rows, 117 answered cells, 21:28 to
  21:36 PST): no cell in error; the verdicts are those recorded above.
- Not generated and not checked by the sync: `theories/mog-stvg/derivations/borrow_general_relativity.py` (hand-kept
  list, see section 3); the standings tables typed in pack READMEs.

## After the final run: one flag and one claims line (22:11 PST, at the lead's word)

- "The same act gets the same flag": the acceleration scale a0 of mond was fitted to the SPARC rotation curves, and
  galaxies/sparc-btfr (not counted) scores the flat speeds of the same curves; asymmetric-tensor-fork and fluid4d
  already declare that eval in sample. mond's parameter now lists it under `fitted_on` ("not used in the fit, but in
  sample"), and so do the rows that carry mond's a0: teves (typed), aest and `_patchwork` (regenerated). The four
  cells were re-run with probes: PASS, chi2/dof 1.13, now flagged in-sample; no verdict and no count moves.
- Not changed, for the lead to decide: mog-stvg's M0 and r0 were fitted by its authors on a sample that shares
  galaxies with SPARC; its manifest says so in words ("galaxies/sparc-* are not out of sample") but names no eval
  id, so the harness puts no in-sample flag on its four SPARC cells (two FAIL, one TENSION, one abstention: no pass
  is involved). The status quo's two halo priors were selected on the dev split of galaxies/sparc-outer-from-inner
  and its sparc-btfr cell (FAIL) has no flag either; that manifest is not mine to edit.
- mond's claims block: the first `unexplained` entry now cites the programme's own review for the factor of two of
  mass missing in clusters (Famaey and McGaugh 2012, pp. 82-83, read by audit-rows-b), in place of "from memory".

## What I would do next

- Give the quantum-gravity rows that borrow the status quo wholesale a stated position on the standard-model part's
  cells (answer as their low-energy limit, or decline in words); it needs each row's source, not a rule.
- Replace the hand-kept list in mog-stvg's borrow script by the rule timescape now uses, after deciding which
  constants it may declare.
- Move the three copies of "take every cell general-relativity has" (fixer-1's `sync_borrowed.py` in five rows, the
  `cut.yaml` key in four, timescape's script) into one helper.
- Type the simple-function quadrupole from a paper that prints it, if the owner has one (Hees et al. 2016 do not).
- mog-stvg: name the eval ids of the four SPARC evals under `fitted_on` of M0 and r0 so that the in-sample flag
  appears (the manifest says it in words only); re-run those four cells then. Left as it is tonight at the
  reviewer's word: no pass is involved and an edit after the final run would make the result files stale.
- status-quo: the same for its two halo priors and galaxies/sparc-btfr (a FAIL today).
