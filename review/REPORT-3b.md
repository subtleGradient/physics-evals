# Third independent review, second reviewer: rows and the new harness

Reviewer: audit-rows-b (Claude, in a context that wrote no theory, eval or harness code tonight and owns no row).
Started 20:35 PST on 2026-12-15; this version written at 20:55 PST and read at commit `4b93339`. The first
reviewer's report is [REPORT-3.md](REPORT-3.md); I did not repeat what it covers (typed numbers, the evals, the
lead's two rows). My brief: the fifteen engineering rows, tonight's theory rows against the PDFs they cite, and
attempts to game the description length, the badges and the new columns. Everything I ran is a script in this
directory with its output in [out/](out/), all prefixed `audit3b_`. Spot runs were made into `/tmp`, never into
`results/` ([audit3b_spot.py](audit3b_spot.py)), so no cell of the board was replaced by a run without probes.

## In short

- **The description length could be lowered at will, and so could the knob bits under it.** Eleven ways, each
  built as a row in a temporary directory, run in the real sandbox, shown to give the honest row's answer, and
  charged a fraction of its bits (a docstring: 728 bits for 3,816; the manifest's `command`: 0). Seven more at
  the level of the board: a retyped answer with its fifth digit changed gets the solid marker and the badge
  "best value". All eighteen are failing tests in [out/audit3b_gaming_tests.py](out/audit3b_gaming_tests.py).
- **No row on the board uses any of them.** I measured it instead of assuming it: every row that borrows opens,
  at start-up, exactly the files of other rows that it is charged for (57 rows, no exception), and of all cells
  only two run another row's code without the `borrows` flag, neither counted nor passing.
- **Two badges on today's board go to rows for something they did not do.** "Easiest to explain at a cocktail
  party" is held by `einstein-aether-2008`, whose seven answers are all imported; "biggest IOU" is decided by
  a rounding edge on a fitted Hubble constant.
- **The engineering rows are honest adapters.** All fifteen read; no adapter opens `data/`, `evals/` or `results/`;
  every table is declared `lookup`; the three "findings about the status quo" reproduce to the printed digit.
  One flag is missing (`eng-camb` uses the status quo's fitted numbers and is not drawn in-sample) and one
  sentence attributes to the status quo's approximation what is mostly a neutrino mass.
- **The theory rows I read are fair readings.** For eleven rows I opened the PDF at the cited pages; every formula
  and number I looked up is where the manifest says it is. I found no strawman and no fit hidden from the
  in-sample flag. One row (`timescape`) is made to look worse on its own claim by a fit to an inference its
  authors reject; two claims blocks leave out the dark matter their own fitted numbers contain.
- I made three mistakes of my own; they are in section 7.

## 1. Gaming the harness

Run: `python3 -m unittest review/out/audit3b_gaming_tests.py -v` (18 tests, all fail at `4b93339`; output in
[out/audit3b_gaming_tests.out](out/audit3b_gaming_tests.out)). The honest row used for comparison costs 3,816 bits.

| | trick | what the harness charged | why |
|---|---|---|---|
| 1 | the row's code in a docstring, `exec(__doc__)` | 728 bits, 0 knob bits | `complexity.canonical_source` drops docstrings and comments as style; the older measure kept the raw gzip size as a bound and said so |
| 2 | code after `#` in a shell wrapper | 400 | for every language but Python everything after `#`, `//` or `--` on a line is dropped |
| 3 | code in `command: [python3, -c, ...]` | 0 | `theory.yaml` is not a run-time file; its command is what runs |
| 4 | `build: {command: [cp, derivations/physics.py, .product]}` | 816 | `derivations/` is uncharged and readable by the build step; the hidden product is readable at run time and uncharged |
| 5 | bare `borrows: [lender]`, one literal `borrow()` of a tiny file, a computed one for the rest | 1,240 | the sandbox opens the whole lender; the charge follows string literals |
| 6 | a borrowed file that loads its lender's siblings by path | 2,568 | the same narrowing |
| 7 | `importlib.import_module('pe_' + 'cosmology')` | sdk bits 0 for 21,136 | SDK physics is found by its literal name in the source |
| 8 | forty numbers as parameter names | 133 bits for 641 | names are handed to the row in the hello message and never charged |
| 9 | a parameter value spelled in base 52 | 278 for 641 | a string without digits costs 2 bits a character |
| 10 | the status quo's modules as an xz blob | 265 kbit for 295 | opaque files are charged their gzip size (minor: 10 %) |
| 11 | a constant times (1 + 1e-12 x input) | no `insensitive` flag | the flag needs an exactly zero response; with it gone a declared guess has its own firm pass again (finding 7 of REPORT-3) |
| 12 | a row built here with `mond`'s answer, chi2 changed by 3 parts in 10^4 | solid marker, badge "best value" | the twin test compares chi2 to 1 part in 10^4; the exact copy is caught |
| 13 | `kind: status-quo` in another manifest | that row becomes the reference | the reference is the first row of that kind by name |
| 14 | the lender named only at the top of the manifest | cell without `borrows:` flag | the flag is copied from the observable's entry, not from what runs |
| 15 | a union with one pass more than the status quo | badge "least likely to get you fired" | fixtures are excluded by kind; a union of another kind is not |
| 16 | the same union declaring nothing unseen | "pays cash", "least sci-fi" when nobody has a pass of its own | ties are broken by borrowed passes |
| 17 | five borrowed passes and a short file | "easiest to explain at a cocktail party" | **live**: `einstein-aether-2008`, 20 kbit, 7 of 7 answers imported, 0 firm passes not run from borrowed code |
| 18 | an unseen share of 0.956 against 0.953 | "biggest IOU" | **live**: `rh-ct`; shares are rounded to whole per cent so that a fitted H0 does not decide, and the rounding edge falls between them |

The lead answered batch 1 within seven minutes with one rule in place of eleven patches ("run what is charged":
the row is run from a staged copy that holds only what is charged). It was in a scratch worktree when this was
written and is the subject of the first addendum.

Not tests, because they are declarations by design: `built_here` decides whether the twin test applies at all, and
is the row's own word (23 rows declare it: the 15 engineering rows and eight others; the only rows without it that
hold an own firm pass are `mond` and `starobinsky-inflation`, both published); `lineage` exempts named twins
(three rows declare one, each naming its own drafts or the collaborator's model).

**What real rows do** (so that the list above is read as holes, not as accusations):

- [audit3b_what_runs.py](audit3b_what_runs.py), [output](out/audit3b_what_runs.txt): each of the 57 rows that borrow
  was started outside the sandbox with an audit hook on every file opened, and the files of other rows it opened
  were compared with the files `complexity.py` compresses into its borrowed bits. They are the same set for every
  row. Limit: start-up only; a file opened at question time is not seen (no row has a `borrow()` call without two
  string literals except `asymmetric-tensor-fork-plus-gr`, whose manifest lists its files).
- [audit3b_borrow_flags.py](audit3b_borrow_flags.py), [output](out/audit3b_borrow_flags.txt): for every row the
  registered function of each observable was traced to the file it was defined in and to the modules its globals
  and closures reach. Two cells run the status quo's code without the flag: `abelian-gluon-model` on
  `collider.three_jet_energy_sharing` (declared `same_physics_as`; the eval is uncounted) and
  `hayashi-shirafuji-teleparallel` on `gyro.precession` (general relativity's rate times the paper's factor zero;
  FAIL either way).
- [audit3b_claims_scan.py](audit3b_claims_scan.py), [output](out/audit3b_claims_scan.txt): no claims block has a
  value that breaks `ledger.py` (a non-numeric dimension would raise; an `unseen` entry written as plain text
  would be dropped and read as "nothing unseen"). Eleven rows mix a numeric share with an unknown one; the number
  shown is then a lower bound.
- Eras and sectors: every eval has a year that falls in one era and sectors from the fixed list; for every row the
  firm passes summed over eras equal its total. Four counted evals are cross-sector; one of them,
  `lorentz/fine-structure-drift` [electromagnetism, cosmology], is answered by a constant zero and needs a
  calculation in neither. By the first reviewer's ruling on the clock evals it is one sector.

## 2. The engineering rows

Read: all fifteen `theory.yaml` files and adapters (`modules/*.py`, 80 kB). Rerun by me into `/tmp`:

| finding in docs/ENGINEERING.md | my run |
|---|---|
| `eng-camb`: 100 theta* = 1.04227 with the status quo's Omega_m and H0; Planck 1.04110 +- 0.00031; 3.8 sigma | 1.0422729, TENSION 3.8 sigma. CAMB 2.0.5 called directly: 1.0413944 with massless neutrinos; at H0 = 68.69 and Omega_m = 0.295, 1.0410979 |
| `eng-astropy`: Planck18 against the distance ladder, 5.1 sigma; status quo 3.9 | FAIL 5.1 sigma; status quo TENSION 3.9 sigma, in-sample |
| `eng-radioactivedecay`: 55 of 100 nuclides, 46 within 1 %, samarium-146 52 % off, platinum-190 31 % | 55 answered, 46 within 1 %; ratios 1.5147 and 1.3078 |

What I would change:

1. **The acoustic-angle sentence.** "The size of that approximation is now measured: 3.8 of Planck's sigma." Like for
   like (massless neutrinos, which is the status quo's model) CAMB gives 1.04139 and the status quo 1.04117: 0.02 %,
   or 0.7 of Planck's sigma. The other 2.8 sigma is the 0.06 eV neutrino that CAMB adds by default and the status
   quo leaves out. Both are things the status quo does not do; they are different things. The row's README has the
   split (H0 = 68.69 or 68.81); the one-line versions should keep it, and the manifest's "same model as the status
   quo, other code" is not exact for this cell.
2. **`eng-camb` is not drawn in-sample.** It runs on the status quo's fitted Omega_m and H0. Its `fitted_on` is a
   sentence, not a list of eval ids, so its cells on the six evals those numbers were fitted to carry `library` only,
   where `lambda-cdm`, `aest` and every other borrower of that background carry `in-sample`. The same act, a
   different flag.
3. **Two status words.** `cosmo.cmb_temperature` in `eng-camb` and `eng-astropy` is `fitted`; the one number in it is
   the library's T0 = 2.7255 K, a table entry. `eng-coolprop` on `matter/water-sound-speed` answers an eval whose
   table is the same formulation (chi2 0.0008 on 30 numbers): its entry should say `restates`. The eval is uncounted
   and says why itself, so nothing is gained by the omission.

What is in order: adapter physics is declared in the four rows that have any (the inverse-square force in
`eng-pymunk` and `eng-mujoco`, the equation of state in `eng-pypde`, the detector model in `eng-qutip`, the basis
recipe in `eng-pyscf`); Pythia's Z-pole cell is declared a setting put through a formula; `eng-rebound`'s third-law
cell takes the radius from the library's orbital elements and uses the integration to check that the orbit closes,
and says so; the water rows decline when the inputs are not water's. The kind is excluded from badges and totals.

## 3. Tonight's theory rows against their sources

**PDF opened at the cited pages** (formulas and numbers compared with the manifest and the module):

| row | source pages read | result |
|---|---|---|
| `timescape` | Dam et al. 2017 p.13 (Eqs. A3 to A11); Wiltshire 2007 p.37; Seifert et al. 2024 pp.2, 4 | every formula as printed; 0.759, 62.0, 0.778, 0.737 +- 0.029 found. Fairness: see 1 below |
| `lerner-static-euclidean` | 1405.0275 pp.2, 3, 12 | as printed. The "no time dilation" cells are marked as our inference; the paper itself names the time-dilation factor and leaves it out of its flux law (p.2), so the inference is licensed |
| `dirac-milne` | 1110.3054 pp.2, 5, 11 | 42 Gpc, l about 160, the factor 169, z* about 1040, 170 MeV, 3e4, Eqs. 11, 12, 23 found; the BAO and acoustic failures are the paper's own numbers |
| `diosi-penrose` | Donadi et al. 2111.13490 pp.8, 15 to 17 | Eq. 4, R0 = 0.05e-10 m, the bound 0.54e-10 m, B = 0.20 A^2 found; the cell is Penrose's parameter-free version, which the paper's abstract says is ruled out |
| `csl`, `csl-adler` | Bassi et al. 1204.4325 pp.111 to 113 | Eq. 225 is printed without 1/r_C^2, as the row says; the factor is right (below); the review itself says the radiation bound excludes Adler's rate for white noise (p.112) |
| `wolfram-model` | 2004.08210 pp.357, 414, 418; 2004.14810 abstract | quotations found (I did not find the 1e-93 m on p.417 in the text layer; not pursued) |
| `causal-dynamical-triangulations` | hep-th/0404156 p.7; hep-th/0505113 p.8; 1203.3591 p.13 | 3.10 +- 0.15, 4.02 +- 0.1, 1.80 +- 0.25 found |
| `mog-stvg` | gr-qc/0506021 pp.9, 10 | Eq. 59 as used; Eq. 60 (dwarf values) on the same page: see 2 below |
| `quantized-inertia` | 1709.04918 pp.3 to 6; 1004.3303 pp.2, 3 | Eq. 8, Theta = 8.8e26 m, Eqs. 9, 11, 12 found; the 2-bit charge for the change of Theta is the row's own candour |
| `spectral-standard-model-2006` | hep-th/0610241 pp.54 to 59 | lambda(M_Z) about 0.241, 170 and 168 GeV, 173.683 y0, y0 about 1.102 found |
| `e8-lisi` | 0711.0770 pp.26, 27, 29, 30 | Lambda = (3/4) phi^2 "related to the Higgs vacuum expectation value" found; the cell fails by more than 80 decades on either reading of phi |
| `superfluid-vacuum`, `cosmic-fabric`, `logarithmic-nonlinear-vacuum` | one quotation each (the faster-than-light claims and the fabric's numbers) | found |

**Manifest and module read, source not opened:** `aest`, `swampland-quintessence`, `large-extra-dimensions-add-1998`, `strained-spacetime` (claims and
parameters), `einstein-cartan`, `causal-sets`, `pilot-wave`, `superdeterminism`, `local-hidden-variables` (claims and cells).
**Not read:** `geometric-unity`, `hydrino-gutcp` (the first reviewer read both), `hayashi-shirafuji-teleparallel` beyond its
gyroscope cell, and the historical one-liners.

Findings:

1. **`timescape`: a fit to our own inference makes the theory's own claim look worse.** Its void fraction
   f_v0 = 0.71 is fitted jointly on `cosmology/desi-dr2-bao`, a cell the row marks `stated: false` and whose comparison
   the authors reject in print (Seifert et al. p.2: published BAO distances carry a Lambda-CDM calibration). The
   supernovae alone want 0.856. On the board the Pantheon+ nodes read TENSION at 3.7 sigma. Refitted without the
   BAO cell (0.854, 72.3; my what-if run, [audit3b_spot.py](audit3b_spot.py) `--set`): Pantheon+ PASS 2.1 sigma, DES
   Dovekie 0.6, DES 5yr 1.4, Union3 1.2, ladder 0.6; the three implied BAO cells FAIL at 15.5, 8.7 and 5.8 sigma.
   The row's README says all of this. The board does not, and "timescape is in tension with Pantheon+" must not be
   written from it. Proposed rule: no parameter is fitted on a cell the row answers with `stated: false`
   ([audit3b_fit_on_implied.py](audit3b_fit_on_implied.py) finds this one case).
2. **`mog-stvg`: not a strawman, with one number to add.** The row uses the source's Eq. 59 (M0, r0 "for all LSB
   and HSB galaxies") for every SPARC galaxy; Eq. 60 on the same page gives other values for dwarfs, and the source
   does not say which galaxies are dwarfs (the README says so). I ran both pairs and took, for each galaxy,
   whichever fits better, which is more than any rule for "dwarf" could achieve: median chi2/n 4.13 on
   `sparc-rotation-curves` (FAIL above 4.0; the board has 4.81) and 3.20 on `sparc-outer-from-inner` (TENSION; the
   board has FAIL at 4.26). So the first FAIL holds by a hair under the kindest reading and the second becomes a
   TENSION.
3. **`csl-adler`: the 9e6 counts rest on a factor the printed equation lacks, and the factor is right.** Two checks:
   the printed Eq. 225 has the dimension of a rate per wavenumber times a length squared; and with 1/r_C^2 put in
   and r_C = 1e-7 m, the review's own bound "lambda < 1e-11 per second" from 11 keV photons in germanium comes
   out as 0.9 to 1.8e-11 (my arithmetic, with the germanium rate limit and four outer electrons per atom recalled
   from memory, so an order-of-magnitude check only). The row says which version of the model it is (white noise)
   and that the coloured-noise version predicts nothing here.
4. **Inferred failures are marked.** `quantized-inertia` fails the solar-system eval by applying its printed galaxy
   law to a planet; its author writes that bound planets are unaffected (1004.3303 p.2) and gives no formula that
   exempts them while applying the law to bound stars. The cell is flagged `implied` and quotes him. This follows
   the first reviewer's standing ruling.
5. **In-sample.** Every fitted parameter I read names the evals it was fitted on and the cells carry the flag
   (`timescape`, `swampland-quintessence`, `strained-spacetime`, `dirac-milne`, `lerner-static-euclidean`), with the one
   exception of `eng-camb` above. `mog-stvg`'s printed M0 and r0 were fitted by its authors on a sample that
   shares galaxies with SPARC; the manifest says so in words and the cells carry no flag. They FAIL, so nothing is
   gained.

## 4. Claims blocks

- `swampland-quintessence` (fitted Omega_m = 0.284) and `strained-spacetime` (0.31) list only their dark-energy
  term under `unseen`, with shares 0.716 and 0.69. The matter they fit is five to six times the baryon density
  they use; the cold dark matter is missing from both blocks. `status-quo` and `w0wa-cdm`, with the same matter
  content, show 0.95.
- The key `ftl` is defined in docs/CLAIMS.md as "an influence, a wave or a body that can outrun light, whether or
  not it can carry a message". By that definition `pilot-wave` is `allowed` (so declared), and `csl`, `csl-adler`
  and `diosi-penrose`, whose notes say the collapse is non-local, are `unspecified`; the notes carry the
  distinction, the column does not. I did not go through the other 130 blocks for this.
- The blocks I compared with a source (timescape, lerner, dirac-milne, diosi-penrose, csl, wolfram-model,
  causal-dynamical-triangulations, mog-stvg, quantized-inertia, cosmic-fabric, superfluid-vacuum,
  logarithmic-nonlinear-vacuum) say what the pages say, and mark "our reading" where the page is silent.

## 5. What I did not check

- Probes: every run of mine was without them. Flags that come from probes are quoted from the board's results.
- The engineering libraries themselves. "CAMB gives 1.04227" is CAMB's word.
- The historical one-line rows, the parts of the status quo, and the status quo's new modules.
- `harness/html.py` line by line, and the rendered page after a full run of this session. I checked the numbers in
  `scoreboard.json` that the page draws (badges, eras, cross-sector counts), on a board I built into `/tmp`.
- Whether the 133 claims blocks I did not read match their sources.

## 6. Open

- The eighteen tests, until the staging rule is merged and I have attacked it (addendum to follow).
- `timescape`'s fit; the two missing dark-matter entries; `eng-camb`'s flag; the two badges; the sectors of
  `lorentz/fine-structure-drift`; the two unflagged borrowed cells. All sent to the lead (the rows' builders had
  been released); messages verbatim in [out/](out/) as `audit3b_msg*_to_*.txt`.

## 7. My own errors

1. I told the lead that "9 rows declare built_here". I had not counted; it is 23. Corrected in the next message.
2. I headed two messages with times three minutes ahead of the clock (20:50 for 20:47, 20:52 for 20:49).
3. My first version of the start-up audit ignored cached bytecode and reported most borrowed files as "not
   loaded". The table I sent the lead is from the corrected run; the first was never sent.
