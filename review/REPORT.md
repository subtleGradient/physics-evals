# Independent review of physics-evals

Reviewer: audit-review (a context that built none of the repository). Date: 2026-12-15.
Reviewed against the tree as it moved from commit fcad2d3 to the final full run, commit 1196374;
all numbers below are from the final run (scoreboard/scoreboard.json and results/ of that run) unless a
line says otherwise. Everything here can be re-run: the scripts are in this directory and their outputs
in [out/](out/).

The lead asked for five things, in this order: the typed numbers; the fairness of the evals; the fairness
between theories; the lead's own theory; the board as a reader meets it. Twenty-one findings (F1-F18 and A1-A3 in the messages; renumbered by rank below) were sent
in six batches while the work was going on. The lead accepted all of them and changed the repository
within minutes each time, so most of what follows is a record of things that were wrong and are now
corrected. Section 1 is what is still wrong or still open at 1196374. Read that first.

## 1. Still open at the final commit

**O1. The picture at the top of README.md still shows what the first table no longer does.**
scoreboard/matrix_headline.png draws fluid4d and superfluid-dark-matter as columns of dark green PASS that
cannot be told from the status-quo column next to them. 27 of fluid4d's 31 counted answers and 27 of
superfluid-dark-matter's 29 are the status quo's answers to one part in 10⁴ of χ² (first table of
SCOREBOARD.md, column "identical to status quo"). The table says so; the picture, which is what a visitor
sees first, does not. Correction: draw a cell that is identical to the status-quo cell in a neutral tint
with a mark ("=") instead of the green PASS, in matrix_headline.png and matrix.png, and say so in the
caption.

**O2. The first table is sorted by a number that the next columns tell the reader to discount.**
It is sorted by closeness over all cells: status-quo 90%, fluid4d 63%, superfluid-dark-matter 61%,
asymmetric-tensor 45%. Read left to right, the lead's model is ahead of the collaborator's by 18 points
and by 26 firm passes to 14. The columns that qualify this come after. What the differing cells contain
(see 4.1): fluid4d has one firm pass among its four differing answers (the primordial tilt, from
Starobinsky's inflation); asymmetric-tensor has two among fourteen (cosmic chronometers; the distance
ladder, to which its author fitted its scale). Correction: put "answers / identical / differ" before
closeness, add a column "firm passes among the answers that differ", and either sort by it or do not
sort the alternatives at all.

**O3. "Differ: better / same / worse" counts cells whose status-quo side is flagged.** fluid4d is shown
as 3 / 1 / 0. The three: kids-lensing-rar (its own PASS is marginal, 2.2σ; the status-quo FAIL is flagged
`approximate`); sparc-rotation-curves (marginal PASS against marginal TENSION, status-quo
`approximate`; one fitted number closes the gap, finding 7); planck2018-primordial (a derived
value given a postulated N, against a status-quo cell flagged `restated`). asymmetric-tensor is
2 / 3 / 8: shoes-distance-ladder (in-sample, by its author's fit) and kids-lensing-rar (marginal TENSION
against the same approximate FAIL). Every "better" cell of every alternative on the board has
marginal, approximate, restated or in-sample on one side or the other (the cleanest are mond and teves on
kids-lensing-rar: a firm PASS against the approximate FAIL). The caption should say that, or the three
numbers should be split into "unqualified" and "qualified".

**O4. Prose that disagrees with the final run** (file:line, quoted → run):

| where | says | final run |
|---|---|---|
| evals/galaxies/README.md:74 | fluid4d on sparc-outer-from-inner: TENSION, 73.6%, pooled 13, median 3.69, "0.00 of 7.6 points" fitted | PASS (marginal), 81.6%, 6.34, 1.97, one number per galaxy |
| evals/galaxies/README.md:83 | mond on sparc-btfr: 90.2%, χ²/dof 1.94, median 0.668 | 94.1%, 1.13, 0.541 |
| evals/galaxies/README.md:82, :88 | status-quo on sparc-btfr 4.28; fluid4d 1.23 | 4.37; 1.20 |
| evals/galaxies/README.md:102 | fluid4d on sparc-rar-binned: TENSION, 2.02 | PASS (marginal), 1.85 |
| evals/galaxies/README.md:116 | fluid4d on kids-lensing-rar: 1.55, flag borrows:mond | 1.54, no such flag |
| evals/galaxies/README.md:141-143 | mond's "Tully-Fisher speeds are 8% low at all masses" | written for the asymptotic reading (1.94); with the reading mond now uses the eval gives 1.13 |
| theories/fluid4d/README.md:143; journal/0004:64 | weak-lensing relation "passes at 1.55" | 1.54 (1.544) |
| theories/fluid4d/README.md:155; journal/0004:65 | tilt "0.9650 ± 0.0032" | 0.96498 with the module's own σ = 0.0031 |
| journal/0004:64 | "e^(−770) of extra pull at Saturn" | e^(−850) for the model's own a₀ = 8.94 × 10⁻¹¹ (770 is for a₀ = 1.1 × 10⁻¹⁰) |
| scoreboard/SCOREBOARD.md:7 | Newton "failing every galaxy eval" | it fails two and is in TENSION on the third (slacs, 3.7σ); "passing none" |

review/readme_vs_board.py prints the first six; re-run it after any run.

**O5. The particle pack's error models were committed in the same second as the answers they judge**
(8d6d22f and d3ed0ce, both 21:44:36). docs/PROCESS.md's rule that error models are justified before
theories are run cannot be shown for w-mass, electron-anomaly, higgs-mass and leptonic-decay-rates. Two
status-quo passes there sit at 2.6σ and 2.75σ under those models (finding 10). This cannot be repaired
after the fact; it is recorded in journal/0005 and the W cell is now marginal. A second person should
restate the two error models without looking at the status-quo answer.

**O6. Smaller.**
- superfluid-dark-matter borrows status-quo whole and is charged 588 knob bits for literals in atomic and
  particle modules it never runs; fluid4d names the files it borrows and is charged 0 for the same four
  modules. Make every borrower name files.
- docs/PROCESS.md says "fit on the dev split only". The cosmology pack fits jointly to every counted
  cosmology eval, all of it (evals/cosmology/README.md says so, and the cells are now `in-sample`).
  PROCESS.md should state the exception.
- The holdout of the two SPARC evals is not clean for the ν function used by mond, teves and fluid4d
  (fitted by its authors to all 153 galaxies). Now stated in evals/galaxies/README.md; the holdout column of
  the board does not carry the caveat.
- theories/asymmetric-tensor/README.md:3 "A minimal extraction of the Asymmetric Metric-Tensor model by its
  author" reads as if the author made the extraction. "…of its author's Asymmetric Metric-Tensor model".

## 2. Typed numbers (priority 1)

**No mismatch.** 60 rows, about 270 numbers, read against the PDFs by searching the extracted text for the
printed string and reading the lines around it, independently of the packs' own check scripts:
[typed_numbers_checked.md](typed_numbers_checked.md). For each: file, key, value as typed, value in the
source, where, and whether unit, sign and meaning (1σ or limit; statistical or total) match what the eval
does with it. Covered, among others: every target and error of the single-number evals (perihelion:
Will Eq. 65, β, γ, J2; light deflection; Cassini; redshift: Delva, Herrmann, GP-A; GP-B Table II and the
abstract; LLR K_gp; EHT Tables 1, 2 and 7; GW170817 Eq. 1; both binary pulsars, Table 2 / Table IV and
Eqs. 39-48; W, Z, H masses, a_e and lepton lifetimes against the RPP 2024 PDF; n_s, r limits, θ*, z*,
z_drag, r*, r_drag, ω_b; the Chen-Huang-Wang priors and correlation matrix); all Lorentz and free-fall
bounds (Herrmann's ten amplitudes, Nagel Table 1, Pruttivarasin, Sanner, Botermann, Schlamminger,
MICROSCOPE, Vasileiou Table I); all 45 T_CMB(z) rows; Fienga & Minazzoli Table 10 with its unit; the eight
PDG review numbers; Will's Tables 4 and 5; the KiDS bin masses and gas relation; the SPARC adopted values;
the thirteen CODATA constants in harness/constants.py against the vendored NIST file.

Items their authors said came from memory, all right as far as I can tell without the papers: the
four-loop QED coefficient −1.912245764926 (Laporta 2017, to every typed digit) and five-loop 6.7
(6.737(159) and 6.793(90) in the two evaluations); the KEDR systematic column is absolute (KEDR quote
about 2.4% and 2.1%, that is 0.05 on R = 2.2; first point 2.226 ± 0.139 ± 0.158); the liquid-drop
C_λ and D_λ are Bohr and Mottelson's; Verlinde's a₀ = cH₀/6 and regime; Berezhiani and Khoury's
m = 0.6 eV, Λ = 0.2 meV, α = 2.5 and P ∝ ρ³; the exponential metric's shadow (2e/3√3 = 1.046). These are
my memory against theirs, not a check against a file.

## 3. Findings, ranked by how much they would have misled a reader of the scoreboard

Status "fixed" means the change is in the tree at 1196374 and I have looked at it.

| # | finding | evidence | status |
|---|---|---|---|
| 1 | **The first table credited a theory with cells answered by another theory's code**, then (first repair) with cells that merely re-typed the lender's formula. fluid4d read 63% against asymmetric-tensor 45%; on the cells where fluid4d's answer differs from the status quo's it has 4 answers. The first repair ("own cells") ranked the lead's failed draft fluid3d-river and visible-matter Newton above fluid4d, because asymmetric-tensor's areal metric and the river model's acoustic metric are the Schwarzschild metric under other names and counted as "own". | borrowed_share.py; same_as_status_quo.py: fluid4d 31 answers, 27 identical; asymmetric-tensor 26, 12 identical; fluid3d-river 17, 14 | fixed in kind: the table compares answers, not code. O1-O3 remain |
| 2 | **fluid4d contradicts itself between two packs.** P5 makes five sixths of the matter a pressureless excitation that must cluster for the borrowed ΛCDM acoustic scale and BAO ruler; the galaxy module gives that component no gravity at all (theories/fluid4d/modules/galaxies.py, speed_kms and lensing_acceleration). It passes cosmology as ΛCDM and galaxies as MOND; no one set of equations in the repository does both. superfluid-dark-matter, which keeps the halo, fails kids-lensing-rar at 16.8σ. | reading of the modules; Ω_m = 0.295 against ω_b = 0.0224 | stated first under "Known failures" in its README; the board cannot show it |
| 3 | **The status quo's galaxy cells are a recipe used outside its stated range.** Halo mass from the Genzel et al. 2020 Eq. A13 fit ("works well for z > 0.5") at z = 0 and 0.25, one concentration for all masses, one halo, no selection. These are the two counted evals on which any alternative does better than the status quo. | status_quo_halo_sensitivity.py; manifest note; KiDS README (the source paper's ΛCDM mock fits) | cells flagged `approximate`; text under each eval table |
| 4 | **The rotation-curve gap between the status quo and mond/fluid4d is one fitted number.** With the halo-mass normalisation fitted on the dev split by the same pooled χ² that mond's a₀ is fitted with, status-quo goes from median 2.11 (TENSION) to 1.91 (PASS; holdout 2.07): mond 1.87, fluid4d 1.82. The fitted shift (−0.5 dex) makes kids-lensing worse (10.7σ): the one-halo recipe cannot satisfy both, which is a real statement about the recipe. The KiDS FAIL is robust to the recipe's two numbers (5.8 to 9.4σ for c = 7 to 10.9 and −0.3 dex; TENSION only at c = 5). | status_quo_one_number_fit.py | in evals/galaxies/README.md |
| 5 | **PASS and TENSION were separated by a band edge that the holdout did not respect.** sparc-rotation-curves medians: fluid4d 1.82, mond 1.87, status-quo 2.11 against an edge of 2.0; on the held-out galaxies 2.08, 2.20, 2.22: all TENSION. fluid4d and mond run the same code on sparc-outer-from-inner and differ only in a₀: 1.97 PASS against 2.13 TENSION. | results, 'all' and 'holdout' | fixed: `marginal` (verdict changes with errors ±10%, or bootstrap interval of a median straddles an edge, or a holdout of 20+ cases disagrees); marginal passes are not counted |
| 6 | **The collaborator's headline row was given the static metric under which it fails**, on quantities he never computed. The Cartesian matrix of the Preprint (and Lean) gives 57.3″ for Mercury and a shadow 54% too large; the line element he prints in four of his five documents (Cheat Sheet L761, L4092-4100; Cavitation Mechanics L1165; Nuclear Geometry L1047-1049, with the anisotropy explained; CLE L652) is Schwarzschild's. | manuscripts at 1e07bee | fixed: main row uses the printed line element; the matrix is the variant asymmetric-tensor-isotropic; both are flagged `implied` |
| 7 | **"Preregistered predictions of the asymmetric-tensor model" were registered by the lead, not the author, and PR-001 was not blind.** registry.jsonl: registered_by "Claude (audit lead)" on all eight; PR-001's own uncertainty_model records "The analyst recalls published zero-points (about 47 ± 6…)", and log₁₀(47/68.2) = −0.16 is outside the ±0.11 band being set. The same rule fails canonical MOND (−0.11), and galaxies/sparc-btfr scores the same formula PASS. PR-002 (sign of the high-redshift Tully-Fisher shift; 0.6 to 0.8 dex off) is the author's statement and stands. | the registry; pr001 / pr002 outputs; Übler et al. Table 2 checked | fixed in both READMEs; the lead says he will correct what he told the owner |
| 8 | **fluid4d beat mond on Tully-Fisher by reading different inputs with the same law.** Asymptotic V⁴ = a₀GM: mond 1.94, fluid4d's a₀ 2.95 (TENSION). Local law at the outermost radius: mond 1.13, fluid4d 1.20. The board had mond 1.94 against fluid4d 1.20. | btfr_same_law_two_readings.py | fixed: both use the local reading |
| 9 | **An eval that re-uses the rotation-curve points was counted** although its pack README said it was not (sparc-outer-from-inner; fluid4d 4/4 in galaxies). Then, once it was uncounted, its fit charges were still summed while its matched bits were not, which set the order of asymmetric-tensor and fluid4d in net bits. | eval.yaml; harness/scoreboard.py | fixed, both |
| 10 | **Two status-quo passes rest on the width of an error model written by the author of the answer** (and see O5). electron-anomaly: −1.79 × 10⁻¹² off, σ 6.9 × 10⁻¹³ (experiment plus half the Rb-Cs spread of α): 2.61σ. With the experiment and the Rb determination's own error, 12σ; with the full spread, 1.3σ. The residual is the hadronic loop the module leaves out and declares. w-mass: 80.4057 against 80.3692 ± 0.0133, 2.75σ with the top loop and running α only (the complete calculation quoted by the PDG gives 80.356). I would accept both error models as a referee. | out/ask_status-quo_particle.txt | W cell marginal; σ printed in the picture; O5 open |
| 11 | **Cells that could not have failed were counted as passes.** planck2018-primordial for status-quo (n_s typed from the number it is compared with; the eval's own note asks for it to be shown as fitted); planck2018-acoustic-scale for every theory that fits H₀ to it (one datum); asymmetric-tensor's distance-ladder PASS is in-sample by its author's fit. | in_sample_passes.py | fixed: `restated` (not a firm pass) and `in-sample` flags |
| 12 | **Net bits as "one number" ranked a model that fails everything second.** status-quo 43,336; liquid-drop 25,582 (0 pass, 7 fail); fluid4d 10,384; asymmetric-tensor 9,025; mond 8,538; Newton 5,253. Bits are added per datum on wide priors; knob and fit charges of tens to hundreds cannot offset thousands. A string-packed lookup table (_cheat_smooth_table v2) cost 0 bits and topped the column while the caption said tables score below zero; redteam/README listed it as fixed. | scoreboard.json; out/ask_cheat_smooth_table.txt | net bits is now labelled a diagnostic; strings are charged (1.84 × 10⁶ bits for the fixture); fixtures in their own table |
| 13 | **fluid4d's manifest and README.** "Shares no decision with the Asymmetric Metric-Tensor model": its a₀ = c²√(Λ/3)/2π is that model's cH₀/2π times 0.84, with the same underived 1/2π. response_law was 'postulated' though selected among four on the dev split and by a solar-system bound. P7 (ℓ²R²) contradicts P3 as worded. "ΛCDM fits n_s; here it follows": it follows from Starobinsky's inflation with N postulated, which the status quo could equally use. The n_s module changed from 1 − 2/N (0.9636) to full slow roll (0.96498) after its first score; both pass. | the files | fixed: all five; the law is 'fitted' and charged 12 bits, mond 10; status-quo's two halo prior widths (also selected on a dev split) are 'fitted' |
| 14 | **asymmetric-tensor was branded `circular`** for implementing as a prediction a passage (Cheat Sheet L4468-4476) that "reveals the classical definition" of α. | manuscript | fixed: it abstains, as the status quo does |
| 15 | **Answers the author never printed read as failed predictions** (Higgs mass v/2 = 123.1 GeV from the printed μ_EW; perihelion; shadow; Shapiro delay; geodetic precession). | manifest notes | fixed: `implied` flag from `stated: false` |
| 16 | **"Excluded by supernovae" is one compilation of four** for the CLE law: Pantheon+ nodes 5.35σ (FAIL), DES-Dovekie 3.4, DES-SN5YR 3.8, Union3 3.5 (TENSION). | results | cell marginal; sentence in cosmology README |
| 17 | fluid4d's sparc-rar-binned verdict depends on another pack's fit: PASS (1.85) with the distance ladder in the cosmology fit, TENSION (2.08) without it, 2.19 at Planck's values. Its other four galaxy verdicts do not move for H₀ from 67.4 to 73.5. | fluid4d_a0_sensitivity.py | in its README; cell marginal |
| 18 | Minor: scoreboard.json contained bare NaN; harness/constants.py cited a provenance file that does not exist; a fake parameter (response_shape_bits: 1024) carried a charge. | | fixed |

## 4. The questions, answered

### 4.1 What do the two contenders say that the status quo does not, and how does it fare?

Counted evals, final run. "Identical" means the same χ² against the data to one part in 10⁴.

fluid4d: 31 answers, 27 identical. The four that differ:

| eval | fluid4d | status-quo | note |
|---|---|---|---|
| cosmology/planck2018-primordial | PASS (0.0σ) | PASS, restated | fluid4d: Starobinsky slow roll at N = 55 ± 5 (postulated); passes for any N in 50..60 |
| galaxies/kids-lensing-rar | PASS, marginal (2.2σ) | FAIL, approximate (7.9σ) | MOND's ν with a₀ from Λ; contradiction of finding 2 applies |
| galaxies/sparc-rotation-curves | PASS, marginal (median 1.82) | TENSION, marginal, approximate (2.11) | same as mond; one fitted number closes the gap (finding 4) |
| atomic/hydrogen-levels | FAIL (47% closeness) | FAIL (87%; passes within its own ±) | Schrödinger without spin |

asymmetric-tensor: 26 answers, 12 identical (the classical tests with the printed line element, the
kinematic null tests, wave speed, free fall, the solar-system null, SLACS). The fourteen that differ:
PASS on cosmic-chronometers (0.8σ) and on shoes-distance-ladder (in-sample); TENSION, marginal, on
des-dovekie-nodes and kids-lensing-rar; PARTIAL on gyroscope-precession (abstains on frame dragging);
FAIL on pantheonplus-nodes (marginal, 5.3σ), desi-dr2-bao (25σ), sparc-rotation-curves, gw-polarization
(9σ), alpha-s-running, electron-anomaly, helium-ionization, hydrogen-levels, and higgs-mass (implied; the
status quo abstains).

Neither contender has an unqualified better verdict than the status quo on any counted eval.

### 4.2 Is the asymmetric-tensor extraction faithful? (thirteen statements read at 1e07bee)

| statement implemented | board | manuscript lines | a fair reader would say |
|---|---|---|---|
| gravitational waves are longitudinal (scalar only) | FAIL 9σ | Preprint L825-830; Cheat Sheet L3444-3449 | faithful |
| α_s = m_e c²/E is the strong coupling | FAIL | Cheat Sheet L1855, L1863-1867 | faithful to the Cheat Sheet; the Preprint does not call it that (the module says so) |
| a_e = α/2π | FAIL | Cheat Sheet L727, L1803 | faithful |
| d_L = (1+z)K[z/2 + ln(2z+1)/4]; D_M = r_opt; D_H = K/(1+z) | FAIL/TENSION on supernovae; FAIL on BAO | CLE L263-272, L474 | faithful; the author concedes the D_H misses in the same paragraph |
| H(z) = (c/K)(1+z) for chronometers | PASS | derived from τ(z), CLE L530-533; equals the author's H_BAO, L697 | a reading in the author's favour; fair |
| static metric | was FAIL on Mercury and shadow | two inequivalent forms | contested: see finding 6; now the printed line element, PASS, implied |
| Higgs mass v/2 | FAIL 18σ | Cheat Sheet L3817-3821 prints λ = 1/8 and μ_EW = 87.05 GeV and stops | implied, not stated; now flagged. 1.7% from the measurement either way |
| fine-structure constant | was ERROR, circular | Cheat Sheet L4468-4476 | not a claimed derivation; now abstains |
| rotation curves: Newtonian inside r_t, flat beyond | FAIL, median 7.52 | Preprint L1670-1716 | faithful; the FAIL survives every reading that keeps "Newtonian, then flat" (6.34, 5.02); only the pointwise reading the module itself uses for the RAR evals reaches TENSION (2.28). at_rotation_curve_readings.py |
| frame dragging | abstain | Preprint L2262, roadmap table | faithful |
| Michelson-Morley null, 'postulated' | PASS, asserted-null | Preprint L2240, roadmap | faithful |
| hydrogen levels without reduced mass | FAIL 31% | Cheat Sheet L4026-4039 (the printed 1.6349 × 10⁻¹⁸ J is the infinite-mass value) | faithful |
| helium: (1157/1280) μ_M α² m_e c² at Z = 2 only | FAIL 42% | Cheat Sheet L4054-4064 | faithful |

The pin is right: the uploaded repository's HEAD is 15 commits past 1e07bee and they touch no manuscript.
Nothing the author states that would help him is left out, with the exception now repaired (the line
element). What he is made to answer without having stated it is now flagged.

### 4.3 fluid4d (the lead's theory)

- Statuses, after the corrections: honest. Gravity, Lorentz, dynamics 'derived … borrows' given P1-P4 and
  Lovelock (cited, not checked); cosmology 'fitted' with ΛCDM's two numbers; galaxies 'postulated' with a
  'fitted' law; atoms 'postulated'; free fall 'postulated'.
- The README no longer claims what the board does not bear out. Residual wrong digits: O4.
- Borrowing is visible in the flags and, now, in the first table's "identical" column. Not in the picture
  (O1).
- The choice among four response laws: disclosed (derivations/03, journal 0004), now status 'fitted' with
  fitted_on, charged 12 bits (10 for one shape parameter's worth, 2 for the choice). The charge is
  immaterial against 10,000 matched bits; the label is what matters. The tie to Λ was not selected by fit
  (it is the worst of the three ties tried, 4.75 against 4.69 on the dev split), but all three candidates
  come from knowing a₀ ≈ cH₀/2π; that is said in P6 now.
- Evals on which fluid4d's good score was owed to a choice of the lead's rather than to the theory:
  sparc-btfr (finding 8); the counted sparc-outer-from-inner (finding 9); the first table twice (finding 1);
  the median rule on the two rotation-curve evals, disclosed from the start in the eval README and now
  qualified by `marginal`. I found no other.

### 4.4 Verdict flips under a reasonable alternative choice (all that I found)

| cell | as on the board | alternative | then |
|---|---|---|---|
| fluid4d, mond, status-quo on sparc-rotation-curves | PASS, PASS, TENSION (all marginal) | holdout galaxies only | TENSION, TENSION, TENSION |
| status-quo on sparc-rotation-curves | TENSION 2.11 | one halo number fitted on the dev split | PASS 1.91 |
| status-quo on sparc-btfr (uncounted) | FAIL 4.37 | halo mass −0.15 dex, c = 9 | PASS 1.96 |
| fluid4d / mond on sparc-outer-from-inner (uncounted) | PASS 1.97 / TENSION 2.13 | same code, the other's a₀ | swapped |
| fluid4d on sparc-btfr (uncounted) | PASS 1.20 | the asymptotic reading mond had | TENSION 2.95 |
| fluid4d on sparc-rar-binned (uncounted) | PASS 1.85 | cosmology fit without the distance ladder | TENSION 2.08 |
| asymmetric-tensor on sparc-rotation-curves | FAIL 7.52 | pointwise reading (its own RAR module) | TENSION 2.28 |
| asymmetric-tensor on mercury-perihelion, black-hole-shadows | PASS (printed line element) | Cartesian matrix of the Preprint | FAIL 4192σ, 5.6σ |
| asymmetric-tensor on pantheonplus-nodes | FAIL 5.35σ | errors 10% larger, or any other compilation | TENSION |
| asymmetric-tensor on kids-lensing-rar | TENSION 3.4σ | errors 10% larger | PASS |
| status-quo on electron-anomaly | PASS 2.6σ | α error of the Rb determination alone | FAIL 12σ |
| status-quo on w-mass | PASS 2.75σ | error 12.2 MeV instead of 13.3 | TENSION |
| status-quo on shoes-distance-ladder | TENSION 3.9σ | ladder left out of the joint fit | FAIL 5.0σ (disclosed in the pack README) |
| status-quo on kids-lensing-rar | FAIL 7.9σ | concentration 5 | TENSION 4.3σ |
| PR-001 (BTFR zero-point of the asymmetric-tensor law) | FAIL at ±0.11 dex | ±0.2 dex stellar-mass systematic, as kids-lensing uses | pass |

### 4.5 Evals that cannot separate the three theories the owner will compare

By design these kill historical theories and give identical cells to status-quo, fluid4d and
asymmetric-tensor: solar-system-extra-acceleration, gw170817-speed, free-fall-universality,
vacuum-dispersion-grb, light-speed-isotropy, time-dilation-ives-stilwell, cassini-shapiro-delay,
solar-light-deflection, gravitational-redshift, slacs-light-vs-matter (χ² = 0.399 × 5 for everyone who
answers 1; only Newtonian corpuscles differ, at 3.7σ), and, with the printed line element,
mercury-perihelion and black-hole-shadows. cosmic-chronometers passes every expansion law on the board,
including H ∝ (1+z) and Einstein-de Sitter (χ²/dof 0.42 to 1.36). In black-hole-shadows the M87* case
decides nothing by the eval's own account. None of this is wrong; the "identical" column now says it.

## 5. What survived review

- Every typed number checked (section 2).
- The data reductions declare what they assume. I read the theory_laden lists and builders of 34 of the 67
  evals (all of gravity and galaxies, seven each of cosmology and particle, and a sample of the rest) looking for an undeclared use of the standard theory and found none: the gravity pack says in so
  many words that its targets are a general-relativistic formula times a fitted multiplier and that GR
  "reproduces the team's predictions by construction" (gyroscope); Mercury quotes Fienga and Minazzoli's
  warning against exactly what it does; alpha-s-running opens with "Nobody measures α_s"; np-total-cross-section
  with "THE TARGETS ARE NOT MEASUREMENTS". Recomputed by hand and agreeing: Mercury 42.9807″ from the ERFA
  elements; Cassini 90.73 μs; limb deflection 1.7512″; the GW170817 window (+1.22 ± 1.08) × 10⁻¹⁵; the
  r limit 0.058/1.96; the asymmetric-tensor BTFR zero-point 68.2; the Saturn bound 1 × 10⁻¹⁴ m/s².
- The two rule changes made after seeing scores (median over galaxies; strict verdict with "within its
  own ±") are disclosed completely, with every theory tabulated under both rules. The reasoning for the
  median holds (a per-galaxy fit with 447 numbers reaches pooled χ²/dof 3.0). What was missing was the
  band-edge caveat on the board itself, now there.
- The cosmology pack's loaders reproduce published single-data-set fits (its README table); its one fit
  rule is applied alike to status-quo, Chaplygin, R_h = ct, Milne and Einstein-de Sitter.
- status-quo declares what it adjusted: I listed every multi-digit literal in its run-time source
  (literals.py): all are coefficients of closed-form results, none a fitted value; the 65 parameters carry
  statuses that match their derivation scripts, with the two exceptions of finding 13, now corrected.
  The SDK modules contain no physical literal.
- mond, verlinde-emergent, superfluid-dark-matter, teves, chaplygin-gas, rh-ct, polarizable-vacuum: fitted
  and from-memory numbers are declared; TeVeS fails GW170817 as it should; Verlinde's law abstains in the
  solar system rather than being made to fail there.
- harness/scoring.py: the marginal rule does what its comment says; the 48 harness unit tests pass at 1196374.

## 6. What I did not get to

- The nuclear pack beyond np-total-cross-section (the AME2020 and charge-radius evals, their error floors,
  the liquid-drop and status-quo fits). Neither contender answers it.
- The atomic pack's NIST flag reading (which values are measured) and the 161-term Hylleraas calculation.
- The probes themselves (jitter, fit rank, off-grid) and the sandbox: the first review's territory.
- Per-eval READMEs other than the galaxies pack and Mercury for stale numbers; the Lean derivations of
  fluid4d; scoreboard/economy.png.
- Whether Lovelock's theorem applies as P1-P3 state it (cited by the theory, not checked by anyone).
- einstein-aether, brans-dicke, dark-matter-emulator, maccullagh-ether: arrived late; only their board
  rows were read.
- The three papers I could not read because they are not on this machine (Laporta 2017, KEDR 2018,
  Bohr and Mottelson): those three checks are from memory.

## Scripts

| script | question |
|---|---|
| same_as_status_quo.py | how many of a theory's counted answers are the status quo's; verdicts on the rest |
| borrowed_share.py | the first table with borrowed cells as abstentions (the repair that was superseded) |
| where_they_differ.py A B | evals on which two theories get different verdict words |
| btfr_same_law_two_readings.py | one law, two readings of the Tully-Fisher eval's inputs |
| at_rotation_curve_readings.py | four readings of the asymmetric-tensor galactic statement |
| fluid4d_a0_sensitivity.py | fluid4d's galaxy verdicts against the cosmological numbers that set its a₀ |
| status_quo_halo_sensitivity.py, status_quo_one_number_fit.py | how much of status-quo's galaxy verdicts is the halo recipe |
| in_sample_passes.py | passes on evals that a theory's own fitted_on names |
| readme_vs_board.py | score tables of evals/galaxies/README.md against the last run |
| literals.py, ask.py, direct.py, board.py | tools: list literals; ask one cell without writing results; call a theory in-process with parameters overridden; compact view of the board |

## Status at c4584e9

Checked against the commit: the two pictures (looked at matrix_headline.png), the first table of
SCOREBOARD.md, README.md, docs/PROCESS.md, evals/galaxies/README.md (review/readme_vs_board.py: 0 rows
disagree), theories/fluid4d/README.md, theories/asymmetric-tensor/README.md, journal/0004.

| | status |
|---|---|
| O1 picture | **closed.** Identical cells are blue-grey "= pass"; fluid4d's column now shows four coloured cells (hydrogen levels, primordial tilt, kids-lensing, rotation curves), asymmetric-tensor's fourteen. README caption says what "=" means. |
| O2 order of columns | **closed.** Comparison columns come first, with "firm passes among those that differ" (fluid4d 1 of 4, asymmetric-tensor 2 of 13, superfluid-dark-matter 0 of 2). Still sorted by closeness; the caption says the order carries no meaning. |
| O3 qualified "better" | **closed.** "better (unqualified)": 0 for every theory on the board. |
| O4 stale prose | **closed.** All ten lines now agree with the run (1.54; ± 0.0031; e^(−850); "passing no galaxy eval"; galaxies tables regenerated; mond paragraph rewritten). |
| O5 particle error models committed with the answers | **open**, by its nature. |
| O6 | PROCESS.md exception and the asymmetric-tensor README line: **closed.** superfluid-dark-matter's 588 borrowed knob bits: **open** (diagnostic column only). |

New, both minor:

- **N1. In the pictures green still reads as good on cells that fail.** Colour is closeness, so
  asymmetric-tensor's FAIL on sparc-rotation-curves (86%, 200σ) and on pantheonplus-nodes (92%) and
  status-quo's FAIL on kids-lensing-rar (90%) are mid to dark green. The caption says colour is closeness;
  the eye does not read captions. A border or hatch by verdict would fix it.
- **N2. "Differ" is decided at 10⁻⁴ of χ², which is finer than the data.** Answers that differ from the
  status quo's only by truncation or at second post-Newtonian order count as differing and, when they
  pass, as "firm passes among those that differ" (teves 4 of 8 and polarizable-vacuum 3 of 5 are mostly
  the classical tests; asymmetric-tensor-isotropic's Cassini cell). A tolerance tied to each eval's error
  (say a tenth of a σ per datum) would class them as identical, which is what they are at the precision of
  the measurement. It does not change the rows of status-quo, fluid4d or asymmetric-tensor.

Nothing else in the first screen of the scoreboard or in the README misleads, as far as I can see.

---

*Note added by the lead, not by the reviewer (commit 3bd4291, after the reviewer had finished): N1 is
acted on, the two board pictures frame FAIL cells in dark red and tension cells in orange. N2 is stated
in the caption of the first table and otherwise unchanged. Neither was re-checked by the reviewer.*
