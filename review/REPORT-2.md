# Second independent review (round 2: the rows added on 2026-12-15, 16:00 to 18:00 PST)

Reviewer: audit-2, a context that built none of the theories or evals reviewed here and was told
that the lead has a conflict of interest in two of them (`fluid4d`, his own model, and
`asymmetric-tensor-fork`, his fork of a collaborator's model). The owner had asked the lead to
"really demonstrate the power of a unified theory and really push the Pareto frontier"; my brief was
to find where the new rows claim more than they have.

How it was done. I started when the first commits of the round landed, not after. Findings went to the
lead in twelve batches and three corrections (kept verbatim in [out/](out/): audit2_batch1.txt to audit2_batch12.txt, each with the time sent),
most serious first, each with file and line and a proposed correction. The lead and the helpers acted on
most of them within minutes; this report records what was found, what was done about it, and what is
still open. Where I was wrong it says so (twice: the direction of a correlated error, and an overstated out-of-sample result; sections 5 and 2.9).

Scripts (run from the repository root; they read `results/`, they change nothing):

| script | what it prints |
|---|---|
| [cells.py](cells.py) | verdict, closeness, σ, the theory's own-± verdict and vagueness, holdout verdict and flags, for chosen theories and packs |
| [scope_by_pack.py](scope_by_pack.py) | per theory and pack: how many evals pass / fail / are declined / are not implemented, and the pack mean |
| [identical_to_whom.py](identical_to_whom.py) | for one theory: every counted answer and every other row that gives the same χ² (the scoreboard tested identity against the status quo only) |
| [fluid4d_cutoff_sensitivity.py](fluid4d_cutoff_sensitivity.py) | the hydrogen Lamb shift of `fluid4d` 0.4 when the one chosen cutoff is halved or doubled |
| [lensing_btfr_common_mode.py](lensing_btfr_common_mode.py) | the two lensing Tully–Fisher evals re-scored with the mass-to-light systematic as one common offset instead of per stack |
| [own_firm_passes.py](own_firm_passes.py) | the cells behind the page's column of own firm passes, per theory, with their relation to the status quo's cell and their flags |
| [adds_stricter.py](adds_stricter.py) | the page's "closeness of what a row adds" recomputed with the rule of the firm-pass panel (only where the status quo is silent or does worse) |

## In one paragraph

The pressure in the owner's request did what the lead feared: early in the round the lead's own model
had acquired atoms "derived" from "the medium's own second-gradient law", which were Dirac's equation, the
Bethe–Welton estimate and Hylleraas's helium under new names, and the lead's fork of his collaborator's model
had acquired a pass on the CMB temperature from a postulate nobody had asked for. Both rows then sat up and
to the left on a Pareto chart whose height counted borrowed and relabelled answers. All of that was found
and reversed within the two hours, mostly within minutes of each finding, and the board now says the opposite
of what was asked for: **no row is unified; `fluid4d` lands where a fixture that staples published theories
together lands; neither of the lead's two rows has a firm pass of its own that the status quo lacks; the only
two such cells on the board belong to `mond` and to Starobinsky's inflation.** The new evals built during
the review were typed correctly (I re-read six data files against their PDFs: no wrong value) and their
error models predate the first run. What remains open is small and is listed in section 7.

## Findings, most serious first

"Status" is what I could verify in the tree at the commit named at the end of this report; "said fixed"
means the lead's commit message says so and I did not re-read every line.

### 1. The first screen measured borrowing, not unification (B2, B3, D1, D2, C1, C2)

| | finding | evidence | status |
|---|---|---|---|
| 1.1 | **`fluid4d`'s dot was a union of other rows' answers, and the chart could not tell a union from a theory.** Gravity, dynamics and the Lorentz tests are general relativity's modules, borrowed; cosmology is ΛCDM's with the same two fitted numbers; the primordial tilt is `starobinsky-inflation`'s answer bit for bit (χ²/dof 0.0058 in both rows), and that was its only firm cell that beat the status quo; the galaxy law is `mond`'s function with another a₀; atoms are `dirac` plus the Bethe–Welton shift plus `quantum-mechanics`' helium; nuclei are `liquid-drop` with its 11 fitted numbers; bulk matter is the status quo's thermodynamics. Two sectors contradict each other (dark matter in cosmology, none in galaxies). A union is cheap in "bits told", so it lands up and to the left of each of its parts. | identical_to_whom.py; the manifests | **fixed in kind.** The lead added the fixture `_patchwork` (no postulates, the same modules stapled together). It lands next to `fluid4d` (the README of `fluid4d` now says so with both numbers), the README opens with "it is a union of other rows' answers", and docs/PROCESS.md states the rule: a row that lands where the patchwork lands has shown stapling, not unification; unification needs an eval that requires two sectors in one calculation, and there is none yet. |
| 1.2 | **The y-axis of the Pareto chart counted borrowed and re-derived cells.** "Unified closeness" included every cell; the scoreboard already computed an "own" variant and the page did not use it; and "own" was defined by whether the code was borrowed, so a retyped copy of the status quo's calculation counted as the theory's own (the error the first review's finding 1 had already named). | harness/html.py:60,131 and harness/scoreboard.py:102 at b1d41a0 | **fixed:** solid marker = closeness over the answers that differ from the status quo's, hollow = with every answer, frontier through the solid ones; the firm-pass panel comes first (8975c49, b41a3da). |
| 1.3 | **"Differs from the status quo" still credits a truncation of the status quo, and identity was only tested against the status quo.** `fluid4d`'s atomic cells differ from QED's only by omitted orders; the fork's cells were identical to `dirac`'s, `tired-light`'s and `mond`'s, none of which is the status quo. | identical_to_whom.py (at 16:29 PST the fork had 31 counted answers, of which 29 had a twin in another row) | **fixed:** rows built here declare `built_here`; a lower-order copy declares `same_physics_as`; an answer identical to a published row's is drawn as that row's ("twins"); none of these counts as what the row adds (8e2aa9c, b41a3da). |
| 1.4 | **The default view favoured the home team.** Rows were ordered by kind with "continuum" (the lead's and the collaborator's families) directly under the status quo and above every published alternative; the "headline theories" switch listed five rows of those two families and none of the rows added today for comparison. | harness/html.py:19-23 at b1d41a0 | **fixed:** rows ordered by firm passes that differ; the headline list is the status quo and its parts, the popular alternatives, mond, one row each of fluid4d, asymmetric-tensor and the fork, newton, and the fixtures. |
| 1.5 | **Closeness flatters wrong answers, and inside a pack one big table owns the score.** Closeness is the share of digits reproduced. A mass formula that misses 2,477 nuclear masses by a per cent and fails at two million σ reads 51%; pack closeness is bit-weighted (matched/available), so the nuclear pack is three tables of 11,000 numbers. Every atomic and every nuclear cell of `fluid4d` is a strict FAIL. | cells.py fluid4d atomic,nuclear | **mitigated:** firm passes first; caption. It remains true of the measure and should be said wherever a closeness is quoted. |

### 2. `fluid4d` 0.4 (the lead's own model)

| | finding | evidence | status |
|---|---|---|---|
| 2.1 | **"Derived" was a relabel.** Commit 0616e97 changed both atomic observables from `postulated` to `derived` and its message said "atoms from the medium's own second-gradient law ... nothing borrowed". What it added was three new postulates that are the textbook results themselves: P8 = Dirac's equation (Takabayasi's hydrodynamic variables are a rewriting of it, not a consequence of a Korteweg fluid), P9 = the zero-point electromagnetic field acting on a charge (Welton), P10 = the two-electron Schrödinger equation with Pauli's exchange rule. Nothing in P1–P7 leads to any of them. | observables.d/atomic.yaml at 0616e97; git show 0616e97 | **fixed** (ed6b84e): both observables `postulated`; module headers say "none of this follows from P1–P7 ... no answer here can differ from QED's except by omission". |
| 2.2 | **P9 had the wrong medium.** The README's own table says the medium's transverse waves are the two gravitational polarizations. P9 then let "each transverse mode of the medium" shake the electron with coupling α. Those are photons. The model has no electromagnetism and no charge; zero-point gravitational waves would couple with G m²/ħc ≈ 2×10⁻⁴⁵ where the electromagnetic coupling is α ≈ 7×10⁻³. The Lamb-shift cell was Welton's QED estimate with the photon renamed. | modules/atomic.py:20-26 at 0616e97 | **fixed:** P9 now postulates the electromagnetic field as an additional field, "not a mode of the medium". |
| 2.3 | **"Computed cutoff" was half true.** The lower end of the logarithm (Bethe's mean excitation energy) is computed honestly: the module gives ln k₀ = 2.98407 (1s) and 2.81172 (2s) against the textbook 2.98413 and 2.81177, with no literal. The upper end, ω_max = mc²/ħ, is a chosen form: Bethe's choice of 1947, known since then to land within 2%. With it the 2S–2P interval is 1045.9 MHz (−1.1%); with mc²/2ħ it is 952 MHz (−10.0%), with 2mc²/ħ 1140 MHz (+7.8%). The stated σ was 4.9%, smaller than the effect of the factor of two that the argument cannot fix; and with the exact QED constant in place of ln 2 the module would be at −1.9%, so part of the 1.1% is a cancellation against the omitted 2P shift. | fluid4d_cutoff_sensitivity.py | **fixed:** wording "lower cutoff computed, upper cutoff CHOSEN"; σ now includes (4/3) ln 2 of the unit (8.9% on this interval). |
| 2.4 | **The same calculation got opposite "within its own ±" verdicts on two rows.** `quantum-mechanics` (historical row) and `fluid4d` P10 give the same helium ionization energy (χ² 9.19e7 and 9.06e7). `quantum-mechanics` stated only its numerical truncation and read own-±: FAIL. `fluid4d` stated σ = (Zα)² of the value "for relativity and radiation left out" and read own-±: PASS, with a σ 22 times its actual error. An uncertainty may cover what a theory's postulates leave uncomputed; it may not cover an effect the postulates do not contain, known from the theory that does. The same held for the l > 0 levels ("QED's, not computed") against `dirac`, and for the liquid-drop σ's, which are declared as the fitted rms residual (own-±: PASS by construction, vagueness 0.52 to 0.99). | cells.py quantum-mechanics,fluid4d,dirac atomic | **fixed** (f32c21a), and the rule is in docs/PROCESS.md. The liquid-drop σ's are `liquid-drop`'s own and remain a fitted residual: an own-± PASS there means nothing, for either row. |
| 2.5 | **"Nothing borrowed" was true of the files and false of the method.** `modules/twoelectron.py` is the status quo's `atomic_twoelectron.py` retyped and truncated (same Hylleraas basis, same second root for 1s2s, same quantum defect held constant along the series, same first-order penetration and exchange, same "1/Z of itself" error rule); `fluctuations.py` is `atomic_bethe.py`'s idea. Because the numbers differ by the omitted orders, the identity test did not mark them. | reading both | **fixed:** said in the module headers, the manifest (`same_physics_as: status-quo`) and the README. |
| 2.6 | P11 is `liquid-drop` whole. It was labelled honestly (fitted, borrowed) from the start; one sentence said the asymmetry and pairing terms "are not in this one" while the borrowed module uses both. | observables.d/nuclear.yaml:5-6 | said fixed (ed6b84e, A6) |
| 2.7 | The 1/(2π) in a₀ and the choice of Λ in place of H₀ were not charged, while the fork charged itself 3 bits for the same 1/(2π). | observables.d/galaxies.yaml at 0616e97 | **fixed** (ff6f10e): 3 + 1 bits. |
| 2.8 | `in-sample` was set on one SPARC eval only; the response law is the function McGaugh et al. fitted to the binned relation and to the same galaxies. | cells.py | said fixed (ed6b84e), for `fluid4d`, `mond`, `teves` and the fork alike. |
| 2.9 | **The galaxy law's first out-of-sample evidence: the shape holds, the zero point is low, and the tie a₀(Λ) is what makes it lower than MOND's.** Three evals built during the review from two later reductions of the KiDS-1000 lenses (error models committed before any theory ran; none counted, because the same lenses are counted once already through Brouwer et al.'s reduction). On the deprojected acceleration relation, where a 0.1 dex common mode is profiled, `fluid4d` passes (χ²/dof 0.62; `mond` 0.57). On the two Tully–Fisher evals as scored it reads TENSION (3.64) and FAIL (4.68); `mond` reads PASS (1.75) and TENSION (2.40). Those two verdicts depend on one modelling choice, the authors' 0.1 dex mass-to-light systematic added per stack as if independent; with one common offset instead, `fluid4d` reads PASS (1.64) and TENSION (2.13), `mond` PASS and PASS. Robust under both: every V⁴ = a₀GM law answers low, `mond` by 9–10% in speed, `fluid4d` by 14%, which is 2.6–2.7 times the quoted systematic. I first reported this to the lead as "did not pass its only out-of-sample test" (batch 8) and corrected myself three minutes later (batch 10) when the third eval and the sensitivity calculation were in. | lensing_btfr_common_mode.py; the three eval READMEs | **stated** as corrected in both READMEs (b346b92, 32698f9), with the sensitivity table in the eval READMEs. a₀ must not be retuned after this. |
| 2.10 | Fine: `./pe scan` finds no literal of `fluid4d` equal to a scored number; nothing in the atomic sector is fitted; the particle pack is declined observable by observable with reasons and is not borrowed; the old contradiction between P5 and P6 is still stated first under Known failures, and a new derivation (06) makes it quantitative. | ./pe scan; README | fine |

### 3. `asymmetric-tensor-fork` (the lead's fork of the collaborator's model)

| | finding | evidence | status |
|---|---|---|---|
| 3.1 | **An added postulate gave the fork a pass that a theory of the same kind is charged a failure for.** F7 ("Tolman's relation in the static medium") made T(z) = T₀(1+z) and passed cosmology/cmb-temperature. `tired-light`, also a static universe with redshift acquired in transit, answers T(z) = T₀ and fails the same eval at 53σ. After F6 the fork's three BAO cells are `tired-light`'s and `rh-ct`'s bit for bit (D_M = K ln(1+z), D_H = K/(1+z)). Tolman's relation needs one static potential with a centre; here every observer is the centre of his own exp(r/K), so the local temperature at an absorber is T₀ by homogeneity, which is what the eval measures. F7 was not a repair of anything the author wrote. | modules/cosmology.py:100-111 at bbcb921; cells.py | **fixed** (1f7d6b5): F7 withdrawn, the fork answers T₀ and fails. |
| 3.2 | **F4 "Sommerfeld for every level" was Dirac by assignment.** The module said k = j + 1/2 "is the one that makes the formula agree with Dirac's". Sommerfeld's k is the orbital number; a circulation model has no j; with k = l + 1 the fine-structure question gets zero. The fork's hydrogen cells were `dirac`'s, to the last digit of σ. | modules/atomic.py:24-25 at 77ecf06 | **fixed** (cabb5c2): the level formula withdrawn; F4 is now only the reduced mass. |
| 3.3 | **No `in-sample` flag on the SPARC cells**, although the manifest itself says F1 is the function fitted to those galaxies, "holdout included". | theory.yaml charge 1 | **fixed** (cabb5c2). |
| 3.4 | **After the repairs, what passes is other rows' physics.** F2 imports general relativity for everything that moves (declared, borrowed, drawn as such). F1 makes the galaxy sector `mond`'s function; with a₀ = 1.1036e-10 from the author's K against `mond`'s fitted 1.1e-10, the rotation-curve χ² is 11977.5 against 11977.2. F6 makes BAO `tired-light`'s. What remains that is the author's and is not some other row's answer: the supernova distance law (fitted by him; passes the pooled tests, tension or failure on the binned ones), the coincidence a₀ = cH₀/2π with its (1+z), the helium closure with its asserted 9/160, and a_e = α/2π. On the out-of-sample lensing evals (2.9) the fork follows `mond` where a common offset is allowed (0.57) and is the lowest of the V⁴ laws on the two Tully–Fisher evals (FAIL and FAIL as scored, PASS on the edge and TENSION with a common offset; 15% low in speed), and the a₀/(1+z) is part of why. | identical_to_whom.py asymmetric-tensor-fork | **stated** in the fork's README (af733a9). This is the honest answer to "how much of the baby survives": the kept core passes where it coincides with MOND and does worse where it departs from it. |
| 3.5 | The README's list of departures stopped at F5 while the manifest had F6 and F7. | README.md at bbcb921 | fixed (af733a9) |
| 3.6 | Fine: every repair is documented as kept / changed / dropped with permalinks; the first line of the README and the manifest summary say the fork is Claude's and "not endorsed by the model's author"; F6 and the 1/(2π) are charged, and the prior knowledge of the BAO score is admitted in the charge; nothing is fitted by the fork; `theories/asymmetric-tensor` is untouched (last commit c4584e9, from the first round). One thing the board cannot show: the row name does not say whose the fork is. The tooltip and README do. | git log -- theories/asymmetric-tensor | fine |

### 4. Even treatment of rows nobody here is fond of

| | finding | evidence | status |
|---|---|---|---|
| 4.1 | **`general-relativity` was charged 19 failures for questions on which its rivals were silent.** The status-quo part was made to answer cosmology and galaxies "with the matter that is seen, no dark matter and no cosmological constant" (with a fitted H₀ of 6.6 km/s/Mpc, "absurd and that is the result"), and failed 14 + 5 evals. `string-theory`, `loop-quantum-gravity` and `asymptotic-safety`, whose classical limit is the same theory, were out of scope on the same evals. Λ belongs to Einstein's equations; "GR = no Λ" is a straw man. | scope_by_pack.py at 16:26 PST | **fixed** (aa1aab8): the row declines with the reason its rivals give. |
| 4.2 | **Who may fit Λ.** The three rows above scored zero on cosmology because Λ and Ω_m are "inputs, not predictions". `fluid4d` takes the same two numbers as fitted inputs and collected the whole pack; so does the status quo. | manifests | **fixed** (0d0e7b1): the three borrow ΛCDM's background with its fitted inputs, flagged, cells identical to the status quo's. |
| 4.3 | `lqg-linear-dispersion`: its summary said Fermi-LAT "excluded" a linear term at the Planck scale; the eval, which uses the paper's conservative intervals, gives ξ = 1 only TENSION (2.1σ). Not unfair to the row; the two sentences needed each other. | cells.py | fixed (0d0e7b1) |
| 4.4 | Fine: `asymptotic-safety` (Higgs mass strict FAIL at 24.8σ, own-± PASS with vagueness 0.53, flagged approximate; the status quo is silent and the table has a column for that; the three-loop coefficient typed from memory is right: 190.595 − 26.655·5 + 0.6527·25 = 73.64); `w0wa-cdm` (four numbers declared fitted jointly, in-sample, gain stated as Δχ² = 8 for 2); `susy-mssm` (a range, midpoint, strict FAIL); `conformal-gravity` (the three published constants typed from memory are the published ones: 5.42e-41 cm⁻¹, 3.06e-30 cm⁻¹, 9.54e-54 cm⁻²); `string-theory` and `loop-quantum-gravity` decline with reasons. | manifests, cells.py | fine |

### 5. The matter pack and the evals added during the review (third wave)

Each new eval was read by me against its source, as the first review did for the first 68 typed entries.
"Re-read" means I compared every typed number with the `pdftotext` output of the PDF in `~/Uploads`.

| eval (commit) | typed numbers | error model before theories? | who is favoured | verdict of this review |
|---|---|---|---|---|
| matter/water-clausius-clapeyron, water-sound-speed | (first round of this session) | yes | the status quo, by construction: the IAPWS-95 tables obey both identities | `counts: false`, as the lead had asked (4b7ff13): done |
| matter/glass-maxwell-loss-peak | not re-read | **no**: the eval says its error model was fixed after the author had seen the measured ratios | nobody in particular; the status quo is in TENSION | `counts: false` (aff82d8): right |
| matter/bec-vortex-dipole (402da8a) | re-read, all match (35.8(2) and 101.2(5) Hz, ~17 µm, 0.432(17), 1.66(5), b = 1.35, 0.436, 1.52; ⁸⁷Rb mass from AME2020) | yes, the paper's errors, nothing added | Gross–Pitaevskii theory: the status quo's answer is the source paper's own model with the source paper's own number b = 1.35 (with the uniform-fluid b = 2 the separation is 5.4σ off). The manifest says "not an independent test" | uncounted (b0b8315): right. The cell is a restatement of the paper's comparison |
| (no Hawking-temperature eval) | — | — | — | right not to build it: the PDF on this machine (arXiv:1809.00913v1) prints a predicted temperature, 0.35 nK, and no measured temperature with an error; a target would have had to come from memory |
| particle/tau-mass (3f08d50), `koide` | 1776.93 ± 0.09 MeV agrees with harness/constants.py; not re-read in a PDF | yes | Koide's relation, and the eval says so: it was written by someone who knew the relation reproduces the value | fine as a place to check a claim; the pass is flagged `selected` (27a1478) and is not a firm pass that could have failed |
| particle/top-mass (0fc8d74), `multiple-point-principle` | 172.56 ± 0.31 GeV agrees with harness/constants.py; not re-read | yes | theories that fix the top Yukawa at the Planck scale; `selected` | fine. The strict PASS (172.45) is a hit inside a stated truncation error of 1.69 GeV, not a 0.1 GeV prediction; the same row fails the Higgs mass strictly (127.85, 22.8σ) |
| particle/gauge-coupling-unification (b284057), `susy-gut`, `su5-gut` | re-read, all three match (127.930 ± 0.008, RPP 2024 p.186; 0.23129 ± 0.00004, Table 10.2 p.188; 0.1180 ± 0.0009, QCD review 2025 Eq. 9.25); one- and two-loop coefficients typed from memory are the standard ones and the outputs reproduce the literature (MSSM with M_S = M_Z: 0.1166 and 0.1298) | yes | supersymmetric unification, said in the eval | fine. The superpartner scale was declared at 1 TeV for another cell before this eval existed, and it is not the value that would pass (1 TeV: 0.1209, 3.2σ; 3 TeV: 0.1173). The helper moved the cell to its own row when it noticed `susy-mssm` consumed α_s (5281f85) |
| particle/neutrino-oscillations (aad7f3c) | re-read, all 25 numbers of Table 1 of arXiv:2410.05380 match | yes, with the choice of variant and the treatment of "no mixing" | nobody; the status quo is out of scope (inputs) | fine |
| nuclear/neutron-skin (ba972d5) | re-read, match (0.283 ± 0.071 fm; 0.121 ± 0.026 ± 0.024 fm; PREX-2 alone 0.278 ± 0.078 ± 0.012) | yes | nobody; "no skin" is 4.0σ and 3.4σ off, together just inside TENSION | fine; later set `counts: false` by its builder because a blind draw from the prior passes about one time in 24 (two numbers with wide errors): right |
| galaxies/lensing-btfr, lensing-circular-velocity (044db11) | re-read, all 22 rows of Table 2 of arXiv:2406.09685 and the text numbers match | yes; first-run tables added afterwards "with no change to data or error model" (8baf187) | the MOND family, by construction of the question; said in the eval after my note | uncounted (same KiDS-1000 lenses as the counted kids-lensing-rar; the two are nested ranges of one table): right, and see finding 2.9 for what that does |
| galaxies/lensing-rar-deprojected (9be2505) | re-read, all 15 rows of Table 1 of arXiv:2310.15248 match | yes | the MOND family; the status quo is out of scope | uncounted, same lenses: fine |

One error of mine. In batch 7 (H2e) I wrote that adding a common systematic per case in quadrature makes a
normalisation error look less significant. It is the other way round (more significant for a common offset,
less for a shape error). I corrected it within two minutes and the eval's text has the right statement.

**Should the matter pack be counted?** No, not in this run. It holds two identities, one eval whose errors
were set after seeing the data, and one two-number eval that the status quo answers with the source paper's
own model and parameter. It becomes countable when it has measured targets with published errors for which
the status quo's answer does not come from the paper that reports the datum.

### 6. The first screen of index.html and README.md, after the final run

Read at commit 6485761 (final run: 52 counted evals in 8 packs, 63 theories and 5 fixtures), from
`scoreboard/scoreboard.json`, `scoreboard/FINDINGS.md`, `scoreboard/index.png` and `index_board.png`.

**What the first screen now says**, in order: a hand-written box "What this run shows" whose first
sentence is "No row is unified"; then two Pareto panels, firm passes first and closeness second, each with a
solid marker for what a row adds and a hollow one for everything it answers; then one row per theory, ordered
by the firm passes a row has that the status quo lacks.

The numbers behind it, which I checked against the JSON:

| row | unified closeness | firm passes | bits told | answers | identical to the status quo's | another row's to the digit | own firm passes the status quo lacks |
|---|---|---|---|---|---|---|---|
| `status-quo` | 89.2% | 30 | 1392 | 43 | – | – | – |
| `fluid4d` | 76.8% | 26 | 220 | 37 | 27 | 5 (the tilt is `starobinsky-inflation`'s; four nuclear cells are `liquid-drop`'s) | 0 |
| `_patchwork` (fixture, no postulates) | 75.7% | 27 | 252 | 37 | 27 | – | 0 |
| `asymmetric-tensor-fork` | 60.3% | 22 | 51 | 31 | 20 | 10 (six the original's, kept as printed; one `bohr`'s; two `tired-light`'s; one `mond`'s) | 0 |
| `asymmetric-tensor` (untouched) | 44.9% | 14 | 40 | 26 | 12 | – | 0 |
| `string-theory`, `loop-quantum-gravity` | 49.5% | 24 | 47 | 27 | 27 | – | 0 |
| `mond` | 11.7% | 2 | 27 | 3 | 1 | – | 1 (weak lensing) |
| `starobinsky-inflation` | 0.2% | 1 | 23 | 1 | 0 | – | 1 (primordial tilt) |

The five answers of `fluid4d` that are nobody else's: three atomic cells that are strict FAILs (the status
quo's calculation at lower order), the weak-lensing cell (a marginal PASS) and the rotation curves (in-sample,
marginal). The one answer of the fork that is nobody else's: the weak-lensing cell (marginal PASS). Of the
fork's 11 counted answers that differ from the status quo's, 5 get a worse verdict, 3 the same and 3 a better
one, none of the three unqualified.

**Does the first screen flatter `fluid4d` or the fork? No, not as it stands.** Two hours earlier it would
have: `fluid4d` at 77% with 220 bits is up and to the left of every row but the status quo, and the fork at
60% with 51 bits beside it. What changed is that the chart now draws `_patchwork` on the same spot, draws
both rows hollow, counts zero own firm passes for each, and says so in words above the chart.

**What a sceptical physicist would still object to in one glance:**

1. *The closeness panel names Bohr and TeVeS on a Pareto frontier* ("polarizable-vacuum, bohr, mond, teves,
   status-quo"). The solid closeness still counts answers that get the same verdict as the status quo's: Bohr's
   hydrogen levels (FAIL at 47% where the status quo FAILs at 87%), the classical tests of TeVeS and the
   polarizable vacuum (PASS where the status quo passes, different in the fourth decimal), `w0wa-cdm`'s
   in-sample fits. With the rule the firm-pass panel already uses (a cell adds only where the status quo is
   silent or does worse, and the cell is the row's own), adds_stricter.py gives `mond` 11.7%, `fluid4d` 11.6%,
   the fork and the original 0.6%, `starobinsky-inflation` 0.2% and everything else nothing. Sent to the lead
   as M11; the firm-pass panel (frontier: `starobinsky-inflation`, `status-quo`) is right.
2. *Closeness itself.* It is the share of digits. A row can be 77% "close" with every atomic and nuclear cell a
   strict FAIL. The caption says so; the axis label cannot.
3. *"Bits told" does not charge postulates.* `fluid4d` has eleven, four of which import a textbook theory in
   one sentence at zero bits; `_patchwork` is the repository's answer to that, and it is a good one, but the
   x-axis still reads as "economy".
4. *One survey decides the only own firm pass of a modified-gravity row.* `mond`'s weak-lensing cell is a firm
   PASS against a status-quo recipe flagged approximate; the source paper finds that a full ΛCDM mock
   reproduces the measurement (first review, finding 3). The box says "approximate halo recipe"; it should not
   be read as MOND beating ΛCDM.
5. *Three of the four counted particle evals added today exist because a hit or a miss was known.* They are flagged
   `selected` and excluded from the own-pass count, which is the right treatment; they still make the particle
   pack look busier than the evidence is.


### 7. What is still open, and what I would not sign

Not fixed, or fixed after the commit this report was read at (the lead said he would act until 18:05 PST):

| | item | where |
|---|---|---|
| O1 | The closeness panel's frontier (item 1 above). | harness/html.py; sent as M11 |
| O2 | Four sentences of scoreboard/FINDINGS.md, which is the box at the top of the page: "no firm pass on any atomic or nuclear eval" needs "counted"; "its galaxy cells equal mond's" is true of the rotation-curve cell only, and the paragraph omits that 5 of the fork's 11 differing answers are worse than the status quo's; "three later reductions" are three evals from two reductions, and the 14–15% is from the two Tully–Fisher ones; "the matter pack (its data cannot yet disagree with its status quo)" is false for the glass eval, where the status quo is in tension. | sent as M1–M4 |
| O3 | journal/0007: "couple 10⁴⁵ times too weakly" (the ratio to α is 4×10⁴²); "re-read every typed number" (every number typed from the PDFs of the third wave); and the sentence on what survives of the collaborator's model omits his supernova distance law, the one sector that is his and nobody else's. | sent as M6–M8 |
| O4 | The fixes were made within minutes and were not reviewed line by line. I re-read these: the statuses and headers of `fluid4d`'s atomic modules and manifests (2.1–2.6); its `fitted_on` and charges (2.7, 2.8); the fork's `fitted_on` (3.3) and the withdrawal of F7 and of the level formula by their effect on the cells (3.1, 3.2); the own-± verdicts of `fluid4d` after the rule of 2.4 (helium, helium-like ions, term values and fine structure now read FAIL; the Lamb shift, the hydrogen levels and the one-electron ionization energies read PASS through the cutoff term, with vagueness 0.68, 0.38 and 0.41); the scope changes of 4.1 and 4.2 by their effect on the rows; the README and PROCESS edits. I did not re-read the new code in harness/scoreboard.py and harness/html.py (twins, `built_here`, `same_physics_as`, `selected_for`, the solid-marker rule) beyond checking its output on the rows above. |  |
| O5 | The collaborator has not been asked whether T(z) = T₀ is what his static cosmology implies. His own row abstains; the fork's FAIL is the lead's reading on my advice. | theories/asymmetric-tensor-fork |
| O6 | The two lensing Tully–Fisher evals flip two verdicts on the treatment of one systematic. They are uncounted. A common-mode treatment should replace the scored one before they are ever counted, and a₀ must not be retuned in either of the lead's rows in the meantime. | evals/galaxies/lensing-btfr, lensing-circular-velocity |
| O7 | No eval needs two sectors in one calculation. Until one does, nothing on this board can show unification, and the honest summary of the session's request is the first sentence of the box: no row is unified. | docs/DATA_WISHLIST.md, section 1 |
| O8 | The commit message of 0616e97 ("atoms from the medium's own second-gradient law ... nothing borrowed") cannot be corrected; the README changelog does it. Anyone reading `git log` alone is misled. |  |

What I would sign as they stand at 6485761: README.md "What the board says about unification" and "Where to
look"; the ten rules added to docs/PROCESS.md; the READMEs of `fluid4d` and of the fork, including the
corrected out-of-sample sentence; the first screen apart from O1 and O2.


### 8. Limits of this review

- I read the new rows and evals and their histories; I did not run the whole board (four cores were shared) and
  I did not re-run the red-team suite. Numbers quoted from `results/` are the lead's runs; where a finding was
  made on interim results it says so.
- Typed numbers: I re-read against PDFs the six data files of the third wave (section 5) and checked four sets
  of numbers typed from memory against what I know. I did not re-read the PDG tau and top masses in a PDF, the
  reduction of the Roskilde glass data, or the numbers typed for the first-wave rows (the fit of `w0wa-cdm`,
  the supersymmetry benchmarks, the references marked "from memory"). The first review's table
  ([typed_numbers_checked.md](typed_numbers_checked.md)) is not extended by this one.
- Physics judgements here are mine and unrefereed: that Tolman's relation does not apply to the fork's static
  medium (3.1), that an uncertainty may not cover an effect the postulates lack (2.4), that a common systematic
  should be one offset (2.9). The second is now a rule of the repository; the lead may have accepted the other
  two too quickly, and the collaborator should be asked about 3.1 before anyone reads the fork's failure on
  cosmology/cmb-temperature as his.
- I was wrong twice in two hours (the direction of a correlated error; the strength of the out-of-sample
  statement), both caught by me within minutes and both corrected in the batches. A reviewer under time pressure
  overclaims too; the batches are kept verbatim so that this can be checked.
- The lead acted on almost every finding within minutes. That is the process working, and it is also a reason
  for caution: fixes made that fast were not themselves reviewed line by line. Section 7 lists the ones I
  re-read.

---
Read at commit 6485761 (final run of the second session) with 87cb657 on top. Batches 1 to 12 as sent are in [out/](out/) (audit2_batch*.txt); outputs of the scripts on the final results are audit2_*.txt in the same folder.

## Addendum, 17:10 PST: re-read at fbb7dd7

After this report was committed the lead changed the items of batch 12 (fbb7dd7, "One rule for what a row
adds, on both panels; findings and journal as the reviewer would sign them"). I re-read
`scoreboard/FINDINGS.md`, the sections "The numbers of the final run" and "Open at the end of the session" of
journal/0007, `scoreboard/scoreboard.json` and `scoreboard/index.png` at that commit.

- **O1 is closed.** Both panels now use one rule: a cell adds only if it is the row's own, not borrowed, not
  flagged, passes (or, for closeness, is at least in tension), and stands where the status quo is silent or does
  worse. Both captions read "Frontier: starobinsky-inflation, status-quo". Closeness added, from the JSON:
  `starobinsky-inflation` 0.19%; `mond`, `fluid4d`, the fork and `verlinde-emergent` 0.12% each (the one
  weak-lensing cell); the original `asymmetric-tensor` 0.10%; every other real theory nothing. Own firm passes
  the status quo lacks: `mond` 1, `starobinsky-inflation` 1, nobody else. Bohr, TeVeS and the polarizable
  vacuum are no longer named on a frontier.
- **O2 is closed.** The four sentences of the findings box read as proposed (M1 to M4), with "Neither is a row
  built here" added to the sentence on the two own firm passes. One number in it is mine and is loose: "original:
  8 worse of 14" should be "8 worse of the 13 that differ (and one more where the status quo is silent)".
- **O3 is closed.** journal/0007 has the corrected coupling, "every number typed from those PDFs", the
  collaborator's supernova distance law among what survives of his model, and the two lines I asked for under
  "Open" (fixes not reviewed line by line; the collaborator not asked about T(z) = T₀).
- **Still open:** O4 (I did not read the new harness code, only its output), O5, O6, O7, O8.

The first screen at fbb7dd7 says, in its first words, "No row is unified", and I would sign it.

## Addendum, 17:19 PST: the white-dwarf slot (9b12761), and one thing that was not built

The lead asked my judgement on a plan to add the first eval that needs two sectors in one calculation, a
white-dwarf mass–radius relation, as an uncounted preview whose four targets would be typed from his memory
(no such data are on this machine), and to have me check them against my memory of the same papers.

I advised against it (batch 13) and it was dropped before anything was committed. The reasons, for the
record: a coloured cell is read as a result whatever its label; every other data file of the session says
"nothing here was typed from memory"; and I cannot check such numbers, because the reviewer and the builder
are the same model, so agreement between our memories is one reading made twice, not two.

What was committed instead (9b12761), which I read: `evals/cross/white-dwarf-mass-radius` as a slot that every
run skips until `data/white-dwarfs/measured.yaml` exists; `data/white-dwarfs/TEMPLATE.yaml`, which names four
stars and the papers to fetch by author and year and holds no value; and the status quo's zero-temperature
Chandrasekhar integration with checks that need no data (limiting mass 5.825/μ_e² solar masses from the
module and from the closed form with the Lane–Emden constant integrated in the repository, not typed;
R ∝ M^(−1/3) at low mass; the exact n = 1 solution as a test of the integrator). I searched the new files, the
journal, the wish list and the findings box for measured white-dwarf masses, radii or temperatures: there is
none. The one recalled number, 5.83/μ_e² for the limiting mass, is mine, is a property of the theory and not
a measurement, is labelled as recalled in the test that uses it, and agrees with the computed value to 0.1%.
Small: docs/DATA_WISHLIST.md calls the eval `stars/white-dwarf-mass-radius`; the slot is `cross/…`.

So the board still has no eval that needs two sectors, and says so. That is the right state to end in.
