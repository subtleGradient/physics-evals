# 0007 — Out of scope, a page, a fork, and what "unified" means on this board

Second session, two hours. The owner asked for a page that opens with a double click, for no more
blanks (a theory that is not unified across physics should look it), for a fork of the collaborator's
model that passes more without throwing out its core, for the lead's own model to "really demonstrate
the power of a unified theory and push the Pareto frontier", for popular alternatives such as string
theory, for a data wish list, and for the process to be audited as it went.

## What was built

- `index.html` in the root: two Pareto panels, one row per theory with a cell per pack, and the full
  board with sticky headers, coloured by strict verdict. The README pictures are screenshots of it.
- **Out of scope.** An eval a theory does not answer is drawn dark and hatched and scores zero. Every
  theory has a cell on every eval; the theory's own reason is in the tooltip.
- **The parts of the status quo as rows**: general relativity, ΛCDM, the Standard Model, the strong-
  interaction fits, thermodynamics. Each is excellent in its own packs and out of scope elsewhere.
- **Popular alternatives**: string theory, loop quantum gravity (and its early linear-dispersion claim),
  w0wa dark energy, asymptotic safety (with its Higgs-mass calculation), Starobinsky inflation,
  supersymmetry (Higgs mass range, coupling unification), minimal SU(5), conformal gravity, Koide.
- **`asymmetric-tensor-fork`**, the lead's fork of the collaborator's model; his row is untouched.
- **`fluid4d` 0.4+**, extended into atoms and nuclei.
- New evals from papers that were on the machine and unused, and a ninth pack, `matter`.
- `./pe scan`, the answer scan; `docs/DATA_WISHLIST.md`.

## The process audit at the start

Three things had gone wrong in the first session's process, and each got a change before work began.

| what went wrong | change |
|---|---|
| The working tree had been cleaned between sessions: `results/` and the sandbox binary, both untracked, were gone, and nothing warned that theories would run unsandboxed | the launcher falls back on the copy under the uploads; a full baseline run repopulated `results/` while the helpers started |
| The board flattered the lead's own model three times before a reviewer saw it, because the review came at the end | the reviewer was started ten minutes into this round, with the lead's two rows named as the conflict of interest |
| Single-number evals could not be probed for a remembered answer | the answer scan: every literal of four or more digits and every parameter value a theory can read is compared with the numbers it is scored on; the lookup-table fixture is the positive control |

## What the reviewer found, ten minutes in

The owner's request contained a pressure ("really demonstrate the power of a unified theory"), and the
first commits showed what that pressure does. Within ten minutes the helper extending `fluid4d` had
committed "atoms from the medium's own second-gradient law ... nothing borrowed". The reviewer's first
batch arrived four minutes later. All of it was accepted; every item was fixed within minutes.

| | finding | change |
|---|---|---|
| A1 | "derived" was a relabel: the three new postulates of `fluid4d` were Dirac's equation, Welton's estimate and the two-electron Schrödinger equation themselves | status `postulated`, the manifest names whose results they are; rule added to PROCESS.md |
| A2 | the zero-point field that shakes the electron was called a mode of the medium; the medium's modes are gravitational and would couple with Gm²/ħc, about 2 × 10⁻⁴⁵, where the electromagnetic coupling is α, about 7 × 10⁻³ | the electromagnetic field is stated as an additional postulated field |
| A3 | "computed cutoff": the lower cutoff is computed, the upper one is Bethe's choice, and a factor of two in it moves the Lamb shift by 8 to 10% | declared as a choice, charged, and the stated uncertainty widened to cover it |
| A4, C1 | the atomic modules are the status quo's algorithms retyped at lower order; because the numbers differ they were not marked as the status quo's | `same_physics_as: status-quo` on those observables; such cells do not count as what the row adds |
| A5, E1 | stated uncertainties covered effects the postulates do not contain, so "within its own ±" read PASS where the same calculation in another row read FAIL | one rule for every row (PROCESS.md); the cells now read FAIL |
| A8 | the fork's and `fluid4d`'s galaxy cells used a function fitted to those galaxies without an in-sample flag | declared; `mond` and `teves` too |
| A9 | the fork's hydrogen levels were Dirac's by assigning k = j + ½ to a model with no spin | withdrawn |
| B1 | the fork passed the CMB temperature by a postulate the lead added, on which `tired-light`, the same kind of universe, is charged a FAIL | withdrawn; the fork answers T₀ and fails at 53σ [note of 2026-12-15, third session: see the end of this page] |
| B2, C2 | the Pareto chart's height counted borrowed and re-derived answers; the fork's "own" cells were `mond`'s, `dirac`'s and `tired-light`'s to the digit | solid marker = answers that differ from the status quo's; a row built here (`built_here`) is also denied any answer identical to a published theory's; each cell lists its twins |
| M11 | after those changes the closeness panel still named Bohr's model and TeVeS on a frontier, for failing or passing exactly as the status quo does | both panels now use one rule: a cell adds only if it is the row's own, passes (or is at least in tension), and the status quo is silent or does worse there |
| B4, B5 | uneven scope: general relativity was made to fail cosmology and galaxies with visible matter while string theory, whose classical limit it is, was out of scope there; string theory, loop quantum gravity and asymptotic safety lost the cosmology pack for declining to fit two numbers that the status quo and `fluid4d` fit | general relativity declines both; the three borrow ΛCDM's cosmology with its fitted inputs, drawn as the status quo's |
| B7 | the water evals test identities that hold in the fitted tables by construction; the glass eval's error model was set after seeing the data | the whole `matter` pack is a preview and moves no total, until measured evals with error models stated in advance exist |
| D1 | **`fluid4d`'s dot is a union of other rows' answers, and a union is cheap to describe** | the fixture `_patchwork`: no postulates, the same sectors stapled together. It lands on `fluid4d`'s dot |
| D2 | the page's default order and its headline switch put the lead's and the collaborator's rows first | rows ordered by the headline measure whatever their kind; the headline list rebalanced |
| D3 | the fork charged itself for the asserted 1/2π in a₀; `fluid4d`, using the same factor, did not | charged |
| G2 | an eval added because a theory's hit was known (Koide and the tau mass) is selection on the outcome | `selected_for` in the eval; such a pass is not counted among the passes that could have failed |
| H2 | two new lensing evals scored the same lenses as an eval already counted, over nested radii | shown, not counted: one survey, one count |
| I1, K1 | on those uncounted evals the galaxy laws of `fluid4d` and the fork read TENSION and FAIL where they pass the counted reduction; the reviewer then corrected his own finding: with the stellar-mass systematic treated as one common offset they read PASS and TENSION | both READMEs carry the corrected sentence and the numbers under both treatments; nothing was retuned. What is robust: the zero point is low by 14 to 15% in speed (MOND: 9 to 10%), and the tie of a₀ to cosmology makes it worse than MOND's fitted a₀ in every reduction |
| I4 | the status quo's answer on the vortex-dipole eval is the data paper's own model with the data paper's own constant | the pack stays a preview |
| J1 | the column that ordered the page was topped by TeVeS and the polarizable vacuum, for passing Mercury like everyone else with answers that differ in the fourth decimal | an own firm pass counts only where the status quo does not also pass firmly |
| J2 | "closeness of the answers that differ" put Newton on a frontier for differing by being wrong | only answers whose verdict is not worse than the status quo's count there |

## Evals from papers that were on the machine and unused

Twenty-two PDFs among the uploads had no eval. A third wave of helpers read them; the reviewer re-read
every number typed from those PDFs (six data files; no mismatch in a value; one page reference was corrected by its builder). The tau and top masses come from the PDG extract and were not re-read in a PDF.

| eval | source | counted | what it shows |
|---|---|---|---|
| `particle/neutrino-oscillations` | NuFIT 6.0 | yes | the Standard Model as first written fails (no masses); tri-bimaximal mixing fails on θ13 by 37σ; for the status quo the five numbers are inputs: out of scope |
| `particle/tau-mass`, `particle/top-mass`, `particle/gauge-coupling-unification` | PDG | yes, flagged `selected` | places to check three known claims: Koide's relation (passes), the multiple-point principle (top passes inside its own error, its Higgs mass fails), unification (minimal SU(5) fails at 61σ; supersymmetry depends on an undetermined scale) |
| `nuclear/neutron-skin` | PREX-II, CREX | no | two numbers; a blind draw passes one time in 24 |
| `galaxies/lensing-btfr`, `lensing-circular-velocity`, `lensing-rar-deprojected` | Mistele et al. 2023, 2024 | no (same lenses as `kids-lensing-rar`) | see I1, K1 above |
| `matter/bec-vortex-dipole` | Middelkamp et al. 2011 | no | a measured superfluid; the answer is the paper's own model |
| analogue Hawking temperature | Muñoz de Nova 2019, Steinhauer 2016 | not built | the measured temperature is only in a figure |
| disks at redshift 4 to 5 | Rizzo 2020, Lelli 2021 | not built | one tabulated velocity; masses from the same fit |

## What "unified" means on this board

The honest result of the session is negative, and it is the most useful thing in it.

`fluid4d` now answers atoms and nuclei as well as gravity, cosmology and galaxies. Its closeness over
the packs went up. It has no new firm pass. Sector by sector it is: general relativity (borrowed),
ΛCDM with the same two fitted numbers (borrowed), Starobinsky's tilt, MOND's function with a₀ tied
to Λ, Dirac and Welton and Hylleraas as postulates, the liquid-drop formula (borrowed, fitted). Two
of the sectors still contradict each other. The fixture `_patchwork`, which has no postulates at all and
staples the same published pieces together, lands at the same place on both Pareto panels.

So the chart as first drawn would have shown the power of stapling. A union of theories costs few
bits because each piece is cheap, and no eval on the board asks for two sectors in one calculation.
What the postulates of `fluid4d` add to the union is one tie, a₀ from Λ, which saves one number at
the price of a worse fit than MOND's fitted a₀, and a reading of general relativity as a fluid, which
predicts nothing new. The fork is in the same position: what survives of the collaborator's model as
its own is the static one-body sector, which is Schwarzschild's; the supernova distance law, which passes the pooled tests and is in tension or fails on the binned ones; and the relation a₀ = cH₀/2π.

The board cannot show unification until it has evals that need it: a white dwarf's radius (Pauli,
special relativity and gravity in one formula), primordial abundances, a neutron interferometer in
the Earth's field, a Bell test. Those are section 1 of the data wish list. The one such measurement
found on this machine, analogue Hawking radiation, could not be built: the papers print the predicted
temperature and show the measured one only in a figure.

## The first cross-sector slot, and a proposal the reviewer refused

With forty minutes left the lead proposed to add the first eval that needs two sectors in one
calculation, a white dwarf's radius from its mass, with four targets typed from memory and labelled
as such, because no measured masses and radii are on the machine. The reviewer refused before it was
built: a coloured cell is read as a result whatever its label; his memory is the same model's memory
as the lead's, so his agreement would be the same reading twice; and the verdict would be decided by
recalled error bars. He was right, and nothing typed from memory entered the repository.

What was built instead is the slot. `cross/white-dwarf-mass-radius` states the question and its error
model before any number is seen, and the harness skips it until `data/white-dwarfs/measured.yaml`
exists and every value in it has a second reader. The status quo's calculation is written
(`theories/status-quo/modules/stars.py`: degenerate electrons and hydrostatic equilibrium in one
integration) and checked without data: the radius goes to zero at a limiting mass of 1.456 solar
masses for two nucleons per electron, and scales as M^(−1/3) at low mass.

Who could answer it today, from what each row has:

| row | can it answer? | why |
|---|---|---|
| `status-quo` | yes | one integration that uses the exclusion principle, special relativity and gravity |
| `fluid4d` | no | gravity is there; its electrons are one electron in an atom (P8) and two with exchange postulated (P10). The statistics of N electrons is not among its postulates, and nothing gives its matter a pressure. One more postulate would be the status quo's |
| `asymmetric-tensor-fork` | no | gravity and level formulas for atoms; no equation of state for dense matter. If the continuum supplied its own, that would be a prediction of the model that this eval could fail |
| `_patchwork` | no | its lenders are sector modules: orbits and light around one body, one- and two-electron atoms. No combination of them contains an electron gas or a star. It can answer only by stapling in the status quo's finished module |

So the slot does what the board lacked: it separates rows whose sectors compose from rows whose
sectors do not. It will not by itself separate a unified theory from a union, since a union can borrow
the finished calculation and is then drawn as the status quo's.

## Methods that held up, and the ones that changed

- Helpers with owned paths, committing in parallel, reporting in fifteen lines. Seven ran at once.
- The reviewer in parallel with the builders, findings forwarded verbatim, fixes reported back. The
  median time from finding to fix was a few minutes, and nothing was built on a finding left open.
- Fixtures as arguments. The first session's `_noise` and `_oracle` show an eval is a test; the red
  team's cheats showed the harness could be gamed; `_patchwork` shows what a union scores. When a
  number on the board needs a caveat, a fixture that earns the same number is the caveat.
- Every builder was asked what data would make its own row shine or fail. The answers are the wish list.
- A cold read. After the reviewer had signed the first screen, a context that had seen nothing but the
  two pictures and the README was asked what the page claims and what misleads. It got the claim right
  and was still misled: the visible, labelled points on the charts were the borrowed scores; the rows
  were ordered by a column of 0.2, 0.1 and 0.0, which floated the rows built here to the top; the
  status quo's zero on atoms read as a bug; five words were undefined where first used. A reviewer who
  knows the repository cannot see these. The cold read is now a step of its own, after the review.
  A second cold reader, after the first round of changes, still took the rows built here for runners-up:
  their labels were the saturated ones and every legible point was a borrowed score. The charts now name
  only the status quo, its parts, the fixtures and rows that add something; the rest are grey circles.
- What did not work: a commit message cannot be corrected. The message of `fluid4d` 0.4 still says
  "nothing borrowed"; the README changelog records the correction.

## The numbers of the final run

52 counted evals in 8 packs, 79 evals in all; 64 theories and 5 fixtures (one of them, `stellar-structure`, answers nothing until the slot has data). "Adds" is the closeness over
answers that are the row's own, pass or are in tension, and stand where the status quo is silent or does
worse; "own firm passes" are firm passes among those, unqualified. All 79 evals pass `./pe selftest`.

| row | closeness | adds | firm passes | own firm passes | answers | identical to status quo | bits told |
|---|---|---|---|---|---|---|---|
| `status-quo` | 89% | – | 30 | – | 43 | – | 1392 |
| `lambda-cdm` | 60% | 0 | 25 | 0 | 30 | 30 | 206 |
| `general-relativity` | 39% | 0 | 20 | 0 | 20 | 20 | 0 |
| `standard-model` | 25% | 0 | 8 | 0 | 13 | 13 | 718 |
| `fluid4d` | 77% | 0.1% | 26 | 0 | 37 | 27 | 220 |
| `_patchwork` (fixture) | 76% | 0 | 27 | 0 | 37 | 27 | 252 |
| `asymmetric-tensor-fork` | 60% | 0.1% | 22 | 0 | 31 | 20 | 51 |
| `asymmetric-tensor` (untouched) | 45% | 0.1% | 14 | 0 | 26 | 12 | 40 |
| `string-theory`, `loop-quantum-gravity` | 50% | 0 | 24 | 0 | 27 | 27 | 47 |
| `mond` | 12% | 0.1% | 2 | 1 | 3 | 1 | 27 |
| `starobinsky-inflation` | 0.2% | 0.2% | 1 | 1 | 1 | 0 | 23 |

On the whole board two cells are a theory's own firm pass where the status quo has no firm pass: `mond`
on the weak-lensing relation and `starobinsky-inflation` on the primordial tilt. Neither is the lead's.

The answer scan, run over every theory: no typed answer. It found the fitted n_s that the status quo and
its borrowers restate (already flagged), and one coincidence across a unit prefix.

## Open at the end of the session

- No eval needs two sectors in one calculation. Until one does, the board cannot tell a unified theory
  from a stapled one, and the Pareto chart should be read with `_patchwork` in view.
- The matter pack is a preview. Its water tables obey thermodynamics by construction, its glass eval's
  error model was set after the data were seen, its superfluid eval is answered by the source's own model.
- The two lensing Tully-Fisher evals flip verdicts on the treatment of one systematic. They are uncounted;
  a common-mode treatment should replace the scored one before they are ever counted.
- `carries-answer` compares from four digits (three for parameters): a three-digit target typed as a
  three-digit literal is not seen. The neutrino and neutron-skin evals are guarded by reading only.
- Benchmarks of the new alternative rows (the supersymmetry scale, the number of e-folds, the
  linear-dispersion coefficient) were fixed by someone who knew the measured answers, and their
  literature coefficients are typed from memory; each README says so.
- The fixes of this session were made within minutes of each finding and were not themselves reviewed
  line by line; the reviewer re-read the ones listed in section 7 of `review/REPORT-2.md`.
- The collaborator has not been asked whether T(z) = T₀ is what his static cosmology implies. The fork's
  FAIL on `cosmology/cmb-temperature` is the lead's reading; his own row abstains.

**Note added in the third session (2026-12-15).** The reading in B1 and in the last item above was wrong, and
it was the lead's. The collaborator's manuscripts describe a coasting expansion (R_h = ct), not a static
universe; the third session's reviewer ruled that "static, T = T₀" was a misreading and that the 53σ failure
had been charged to the model by it. The fork now answers T₀(1 + z), declared the status quo's statement,
listed under `changed_after_data` and flagged on the board; it is not a pass that could have failed. The text
above is left as it was written. [journal/0008](0008-ages-entanglement-codes-and-what-a-complexity-score-can-punish.md).
