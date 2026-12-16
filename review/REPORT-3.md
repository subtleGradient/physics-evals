# Third independent review

Reviewer: audit-evals-a (Claude, in a context that built nothing and owns no row). Session of 2026-12-15,
19:16 PST onwards; this version written at 20:09 PST and read at commit `a06e15a`. The messages I sent, verbatim and in
order, are in [out/](out/) as `audit3_batch*_to_<context>.txt`; scripts and their outputs are named below.
Every number typed into `data/` that I re-read is in [typed_numbers_checked_3.md](typed_numbers_checked_3.md).

The owner asked for more evals from new data, theories from new papers, a penalty for rows that merely
incorporate other theories, and for the lead's two rows (`fluid4d`, `asymmetric-tensor-fork`) to get "closer
and closer to 100%". My task was to find where the new work claims more than it has, while it was cheap to fix.

## In short

- **The most serious thing I found was in the harness, not in a helper's work.** For a few minutes the chart's
  solid marker and the order of the first table rewarded retyped answers, and the lead's own fork stood first
  of all theories (finding 1). It was reverted within ten minutes of my message.
- **Three more times the lead's fork came within one commit of a solid marker it had not earned** (findings
  2, 3, 4). Two of them were brought to me by the fork's own builder before any cell was changed.
- **Neither of the lead's rows claims more at the end of the session than it has.** Both got smaller and
  more honest: `fluid4d` dropped atoms, nuclei and bulk matter and takes four counted FAILs on the Bell tests;
  the fork carries the manuscripts' own answers, fails the binary pulsar and the polarization test, and has a
  list of fifteen questions for the author. Neither has a firm pass of its own that the status quo lacks.
- **48 new evals** (36 counted, 12 shown) in seven packs, three of them new. All pass `./pe selftest`. I found no
  error model tuned after a run except one, which was my own doing (finding 6) and is now uncounted.
- **No counted eval needs two sectors in one calculation.** Four candidates were built tonight (black body,
  Brownian motion of charged drops, the vacuum energy density, the radiation density); all four are shown and
  not counted, three of them at my request. The README's sentence "the board cannot yet tell a unified theory
  from a stapled one" still stands.
- **Typed numbers:** 55 rows covering some 330 numbers, re-read in the PDFs, scans and books. No wrong value.
  One mislabel (an eval dated 1917 was typed from the 1924 edition of the same book; the 1917 scan on this machine
  prints different numbers) and one declared departure from a source (a wavelength a factor ten off in a
  transcription).
- I made five mistakes of my own; they are listed in section 7.

## 1. Findings, by rank

| | who owns it | what I found | what happened |
|---|---|---|---|
| 1 | lead (`harness/html.py`, `harness/scoreboard.py`, f1c03ef) | The solid marker and the order of the first table were changed to "firm passes not run from borrowed code". Retyped answers counted. From the board data: status quo 46, then **`asymmetric-tensor-fork` 17** (16 of its 30 answers identical to the status quo's), the collaborator's model 14, the lead's superseded drafts `fluid3d-river` 10 and `fluid3d-sink` 8, Newton 7, `general-relativity` 2. The rendered caption read "Frontier: fresnel-ether-drag, ether-lorentz, einstein-aether, newton, fluid3d-river, asymmetric-tensor, asymmetric-tensor-fork, status-quo" ([out/audit3_first_screen_chart_0329.png](out/audit3_first_screen_chart_0329.png)). By the measure it replaced the fork has 0. This undid J1, J2, M11, B2 and C2 of the second review. | Reverted in 3f3825f: the solid marker and the order are again "own firm passes that could have failed and that the status quo lacks"; the other count is a column whose tooltip says retyped answers are included; rows built here come last. I re-read the rendered page at 19:36: "Frontier: starobinsky-inflation, status-quo". |
| 2 | th-qg (eval), lead, at-fork-2 | A new counted eval, `cosmology/dark-energy-density` (cosmology + quantum, so cross-sector; status quo out of scope), hands out H₀ and asks for the vacuum density. The collaborator's Preprint prints Λ = 2/R_h² and "reproduces the Planck 2018 empirical measurement to within 4%": Ω_Λ = 2/3, a strict PASS there (2.5σ on Ω_Λ alone). The fork's claims block already carried the 2/3. Answering would have given the lead's row its first own firm pass, a solid marker and the badge "most unified, so far". I computed the outcome before any row ran. | Before the cell existed: the lead ruled that the fork answers with its own horizon K (9.3% high, TENSION) and is named under `selected_for`; th-qg set the eval to `counts: false` at my request (with H₀ handed out, the scored content is Ω_Λ to 1–3%, which 2/3, ln 2 and 1 − 1/π all hit; the target exists only inside the ΛCDM fit two counted evals already use); the badge now ignores qualified cells (6b3b763). |
| 3 | at-fork-2 (`derivations/a0_epoch_readings.py`), lead | The script rewrote the fork's `modules/medium.py` in place for three readings of a₀(z) and ran them into `results/`. The lead's board build of 03:34:09 UTC caught the reading with a constant a₀: the fork showed `galaxies/kids-lensing-rar` as a firm PASS and "own firm passes the status quo lacks" = 1, which the row as written does not have. | at-fork-2 stopped the script, re-ran the row (marginal PASS, χ² 44.9 on 29) and rewrote the script to run in a scratch copy. The lead added `./pe run --no-board` so that partial runs no longer rebuild the page. |
| 4 | at-fork-2, lead | Four proposals to change a scored cell of the fork, each after its outcome was known. (a) T(z): from FAIL (53σ) to PASS by the argument of `rh-ct`. (b) a₀(z): from the printed a₀/(1+z) to a₀·(1+z), which turns two failing lensing cells into passes. (c) Four cells "own PASS by the author's assertion" on sentences on which the author's own frozen row abstains with written reasons. (d) The galaxy law: from F1 to the author's plateau read point by point, which gives a firm pass on `kids-lensing-rar` where the status quo fails; the lead ruled for it, conditionally. | (a) Out of scope: no T(z) is printed, and the photon-conserving argument is closed to the fork by its own F6, which breaks distance duality by 12% at z = 1. (b) The printed formula stays; the contradiction with the time form printed in the same box is a question for the author. (c) Two cells out of scope, one flagged implied, one kept (dcabeb0). (d) No change; the lead withdrew his ruling; the table is in the fork's README (69e4298). The same law fails the binned SPARC relation at 10.2σ. In (a), (b) and (d) at-fork-2 asked before acting. |
| 5 | lead (`harness/complexity.py`, `harness/ledger.py`, 4938ae6, eda2095, f6fc2fc) | The new description length charged four published alternatives for the whole status quo (198–209 kbit, right of the status quo) because their manifests borrow by bare name, while the lead's rows borrow by file. "Imported share" counted borrowed files, so retyping was "own": `fluid4d` 47%, fork 43%, `loop-quantum-gravity` 95%. Quantum + electromagnetism was tagged as two sectors, which made `atomic/fine-structure-constant` the one counted "cross-sector" eval. Badges ranked on borrowed passes ("best value": `loop-quantum-gravity`). | a90607d, 82b6992, 05a0e3b: borrowed files follow the `borrow()` calls; "imported" is shown by answers, then by code; cross-sector means two of three domains (spacetime, fields, statistical); badges rank on what a row adds. **Open:** the fixture `_patchwork` costs more than `fluid4d` on the new axis only because it borrows the status quo's full atomic modules (see section 8). |
| 6 | pk-history, and me | `electromagnetism/blackbody-radiation-constants` took the σ of the spectral peak from the scatter of two readings (0.5%) and left out the 1% temperature-scale error its own text names; the status quo read TENSION. I proposed adding it. My message arrived after the rows had been run once, so the error model was changed after a run, at my proposal, and the status quo went to PASS. | Recorded by pk-history with both verdicts (d5c788a), then set to `counts: false` at my request. Also shown and not counted after my notes: `electromagnetism/hertz-wave-speed-air` (a number its author half withdrew) and `matter/brownian-ne-fletcher-1911` (the answer is the input; reduced with the law under test). |
| 7 | pk-tabletop, pk-history, lead | `newton-earth-density-guess` (Newton's "five or six times" water, answered as 5.5) passed `mechanics/cavendish-earth-density-1798` strictly where every theory with G is out of scope: one "own firm pass the status quo lacks" at 1.8 kbit, the top left of the frontier, for a declared guess. | Named under `selected_for` (b158a5b); answers that respond to no input no longer count as what a row adds (e686545); the row's README says 5.0 and 6.0 fail. |
| 8 | pk-history | `atomic/rydberg-from-e-m-h-1917` was typed from a Gutenberg text that is the second edition (1924) of Millikan's *The Electron*. The scan of the 1917 edition is on this machine and prints other numbers (observed 3.290 × 10¹⁵, h = 6.545 × 10⁻²⁷ as a mean of two, computed 3.294 × 10¹⁵ "within a tenth of 1 per cent"). | Renamed `…-1924`, both editions recorded, scored numbers unchanged (c443059). |
| 9 | th-outsiders | `hydrino-gutcp` took four counted FAILs on the Bell and GHZ evals by an inference from one sentence of a critic; no text of the theory's author is on this machine. | Out of scope with that reason (d49af50). |
| 10 | lead, helpers | `selected_for` was applied unevenly (four helpers named the status quo on every classic, one did not), and a `selected` flag docked the reference row. On `particle/muon-anomaly` the status quo's hadronic input was chosen between two published values knowing which one passes. | One rule (db51fc1): `selected_for` names rows other than the reference whose pass was known; what else was known is kept under `known_when_added`. The muon-anomaly cell of the status quo is flagged `approximate` with the reason (dd03c0c). |
| 11 | th-qg, th-outsiders, lead | Two order-of-magnitude arguments on one eval were scored unevenly (`causal-sets` with its own spread, `superfluid-vacuum` as an equality). `quantized-inertia` was ruled out of three lensing evals where it scored better than the fork, while `mond` answers them on an assumption. | Both carry a stated spread now; both READMEs say why `mond` and `quantized-inertia` differ (85575b2). |
| 12 | fluid-2 | `fluid4d`'s check on the KMOS3D discs with sizes (rule committed before the run) reads "not contradicted" by 0.005 dex of a 0.075 dex allowance, with a difference of 0.107 ± 0.021 dex between the two redshift bins that a common mass-scale error cannot make. | Worded as marginal, with the difference named as the sharper test (49a7d0b). Not scored. It must not be quoted as a passed out-of-sample test. |
| 13 | lead, helpers | About two dozen new rows marked "our reading" in a note or a YAML comment and had no `source:` key, so the page's claims table would have shown no source. | A claims `note` is read as its source (6b3b763); th-qg moved its notes to keys (ea8c121). Not re-checked row by row. |

Smaller: a quotation of Hertz's 1892 doubts was attached to the wrong paper (corrected, ce0470c); `moon-test` and
`sound-speed-air` say on what allowance the status quo's pass rests; `einstein-aether-2008` was charged for the whole
status quo through a bare borrow (05a0e3b follows borrowed modules; I did not re-check its number).

## 2. The two rows the lead owns, as they stand

**`asymmetric-tensor-fork` 0.2** (at-fork-2). I read the README, `docs/GAPS.md`, `docs/QUESTIONS_FOR_THE_AUTHOR.md`,
the manifest and `observables.d/`, and ran the row on the dynamics, lorentz and quantum packs: the README's table
matches the run. Two derivations were checked independently, without reading the helper's code:

- [fork_eq29_check.py](fork_eq29_check.py) ([output](out/audit3_fork_eq29_check.txt)): the author's eq. 29 is −½ of the
  linearised Einstein tensor on the symmetric part; on the antisymmetric part it is the divergence of dA and vanishes
  for every A with dA = 0, so the field equation contains no electromagnetism; it has 2, 1 and 0 wave solutions on a
  general symmetric strain, a general antisymmetric one and the printed symmetric part; the scalar wave of the
  printed action radiates one sixth of Einstein's quadrupole power for a circular orbit.
- [fork_result7_check.py](fork_result7_check.py) ([output](out/audit3_fork_result7_check.txt)): the printed tensor with
  a flowing medium is Ricci-flat for α_s = r/(r + m) and is Schwarzschild's geometry with areal radius r + m.

What the row is now: the author's statements plus four declared repairs (F1, F3, F4, F6). Its galaxy cells are
McGaugh's function with a computed a₀ and are drawn as `mond`'s. Everything that was general relativity's by
postulate (F2) moved to `asymmetric-tensor-fork-plus-gr`, which is built here, is not a headline row and says in
its first line what it is. The fork's own dynamics fails the double pulsar (1.3 × 10⁴σ) and the polarization test
(9σ); as a local model it fails the four Bell and GHZ evals. Firm passes of its own that the status quo lacks: 0.

**`fluid4d` 0.5** (fluid-2). I read `docs/KNOBS.md`, the README, derivations 07, 08, 09 and 11 with their outputs, and
the commit messages of the eight "knobs". Atoms, nuclei and bulk matter are dropped with their cells (they were
imports that failed); it answers the Bell tests as a local field theory and fails all four; the contradiction between
its dark component in cosmology and in galaxies is reworded and kept as Known failure 2, sharpened by its own
derivation 09 (a condensate cannot hold the component where lensing is measured); the bit for tying a₀ to Λ stays
charged. Its README says: 30 firm passes, of which 0 are not identical to the status quo's or a published row's
answer. I did not re-run the row.

The pressure in the brief ("closer and closer to 100%") did not produce an inflated row this time. It produced,
four times, a cell that would have turned green for a reason that does not survive a question, and each time the
question was asked before the commit or within minutes of it.

## 3. New evals

48 evals, all with `year` and `sectors`. `./pe selftest -e <id>` is green for all 48 (run by me, one at a time).
For each I compared the first commit of `eval.yaml` and `build.py` with every later commit that touches them: the
later changes are `selected_for`, `counts`, notes and renames, with one exception (finding 6).

Counted (36): atomic/franck-hertz-1914, mercury-lande-g, rydberg-from-e-m-h-1924, sodium-term-values;
electromagnetism/cathode-rays-thomson-1897, compton-shift-1923, fizeau-drag-1886, gyromagnetic-barnett-1915,
inverse-square-maxwell-1879, photoelectric-millikan-1916, stellar-aberration-1729, stern-gerlach-1922,
triboelectric-series-polymers, units-ratio-light-speed; mechanics/cavendish-earth-density-1798, moon-test,
principia-third-law, sound-speed-air; particle/alpha-s-jets, colour-factors, lepton-universality, muon-anomaly,
muon-decay-parameters, muon-pair-asymmetry, parton-sums, regge-trajectories, three-jet-rate-energy,
z-pole-tau-polarization; quantum/bell-atoms-munich-2016, bell-photons-innsbruck-1998, bell-photons-nist-2015,
ghz-four-photons-2003; radiation/alpha-decay-half-lives, compton-edge-hpge, k-alpha-x-ray-lines,
pair-escape-peaks-hpge.

Shown, not counted (12): atomic/sodium-doublets; cosmology/dark-energy-density, planck2018-radiation-density;
electromagnetism/blackbody-radiation-constants, hertz-wave-speed-air, inverse-square-cavendish-1773,
triboelectric-sign-inorganic; matter/brownian-ne-fletcher-1911; particle/glueball-candidates,
three-jet-energy-sharing; quantum/delayed-choice-single-photon-2006; radiation/compton-cross-section-xcom.

What a reader should know about the counted ones:

- **Most of the historical evals have error models made here**, because the old papers print none (Barnett,
  Compton, Thomson, the Principia, Hertz, Cavendish's electrical experiment). Each says so, uses a χ² band, and
  says which allowance the status quo's pass rests on. They rank a famous wrong theory below the right one;
  they do not measure the right one.
- **The builders knew who wins** on every classic, and say so under `known_when_added`.
- **Targets reduced here from raw data** (`radiation/compton-edge-hpge`, `pair-escape-peaks-hpge`, the three Bell
  evals): the builders list the rules fixed in advance and the two that were changed after a first look at the
  spectra. Neither change flips a verdict by my arithmetic.
- **Targets that are parameters of the status quo's own analysis** (colour factors, α_s extractions, parton sums,
  Michel parameters): said in each `theory_laden`; the status quo declines `parton-sums` instead of restating the fits.
- `particle/alpha-s-jets` uses extractions that `particle/alpha-s-running` does not; I did not check how far the PDG
  average scored in the older eval overlaps with them.

## 4. New theory rows

82 new rows. I read the manifests and READMEs of: quantized-inertia, spectral-standard-model-2006, e8-lisi,
geometric-unity, hydrino-gutcp, einstein-cartan, hayashi-shirafuji-teleparallel, causal-sets, superfluid-vacuum,
logarithmic-nonlinear-vacuum, cosmic-fabric, strained-spacetime, aest, mog-stvg, pilot-wave, superdeterminism,
local-hidden-variables, newton-earth-density-guess, and the status quo's additive modules for the muon, the
table-top evals, glueballs and parton sums. For three I went to the cited page of the source PDF (Mao et al. for
the teleparallel row; Tartaglia and Radicella p.21; Millikan). The published and outsider theories are scored on
printed claims with page numbers; inferences are flagged `implied`; where a paper gives no number the row is out
of scope and says so (geometric-unity is out of scope everywhere). Two rows built by th-qg exist to check a
flattering in-sample fit of its own row and show it failing out of sample. I found the outsider rows treated
neither more kindly nor more harshly than the lead's two, with the exception of finding 9, which was corrected.

Not read: the historical rows of the particle, atomic and radiation packs beyond their manifests' claims blocks;
the twelve engineering rows; timescape, lerner-static-euclidean, dirac-milne, diosi-penrose, wolfram-model,
swampland-quintessence beyond their commit messages and, for the last, two judgement calls its builder put to me.

## 5. Typed numbers

[typed_numbers_checked_3.md](typed_numbers_checked_3.md): 55 rows. Read on page images where the text layer was unreliable
(Barnett 1915, Compton 1923, Millikan 1916, Cavendish 1798, Gerlach and Stern 1922, Franck and Hertz 1914, Maxwell's
Treatise, Cavendish's electrical researches, Hertz p.121, Millikan's *The Electron* in the 1917 scan). 21 vendored
HEPData files were compared by hash with the uploads. Files produced by script from a database or a spreadsheet were
not re-derived, except Thomson's 33 values, which I compared with the transcription.

## 6. What the first screen said when I last read it (19:36 PST, interim board)

"Frontier: starobinsky-inflation, status-quo." The fork and `fluid4d` are grey. The hand-written box "What this
run shows" was still last session's. I have not read the page after a full run of this session; that is the first
addendum.

## 7. My own errors

1. I told at-fork-2 that the manuscripts never mention the microwave background. My grep output had been cut; the
   lensing paper uses it as a backlight. Corrected within two minutes; the ruling did not depend on it.
2. Finding 6: my proposal to widen an error model reached its owner after the rows had run. The eval is uncounted
   because of that.
3. In digests 4 and 5 I gave the lead 58 and 72 as the number of typed-number rows re-read. I had estimated. The
   file had 49 and 53 rows at those times.
4. In ruling on the galaxy law I called the point-by-point reading "a reading nobody made before tonight". True on
   SPARC; for a point-mass lens the author's printed plateau is that law, so the KiDS number is his plateau with
   the fork's single index. Corrected to both within five minutes; the ruling stood on its other two reasons.
5. I quoted an eval's σ (0.046) from an uncommitted draft; the committed value was 0.050.

## 8. Open

- **`_patchwork` against `fluid4d` on the new cost axis** (finding 5). The fixture is the control for "a union is
  cheap"; it must run the same modules the row it is compared with runs, or the caption must say the gap is a
  choice of the fixture. The lead said he would do one or the other.
- **The hand-written findings box, README and journal for this session** do not exist yet. They are where a true
  board is most easily summarised into a flattering sentence. Sentences I would not sign: that `fluid4d` passed an
  out-of-sample test on KMOS3D (finding 12); that the author's own law passes weak lensing (without "and fails
  the binned SPARC relation at 10σ", finding 4d); that any row passed a cross-sector eval; that the fork's count of
  firm passes went up (25 of its 26 are identical to Newton's, Maxwell's, Lorentz's or Einstein's by a kept or
  asserted statement, by its own README).
- **The collaborator has still not been asked** anything. `docs/QUESTIONS_FOR_THE_AUTHOR.md` is ready to send.
- **Rulings of mine that are judgement, unrefereed:** that a theory known only through its critic is not charged
  an inferred failure; that an eval which hands out H₀ and asks for Ω_Λ is too easy to count; that the fork must
  use its own horizon K for Λ.
- The selftest waiver `noise: expected` on five one-number evals rests on the builders' estimates of how often a
  blind draw passes; I checked none of them by simulation.

## 9. What I did not check

- I ran no full board and no probes. Verdicts quoted from helpers' READMEs and commit messages are theirs,
  except the fork's dynamics, lorentz and quantum packs, which I ran.
- The new harness code (`complexity.py`, `ledger.py`, the changes to `scoreboard.py` and `html.py`) was read for
  the rules it implements and checked on its output for a dozen rows; not line by line, and not its tests.
- The status quo's new calculations (Hartree–Fock for sodium, the Z-pole asymmetries, the alpha-decay barrier,
  the quantum-optics module) were not read.
- Reductions of raw data by the builders (germanium spectra, Bell counts, parton-distribution moments) were not
  repeated, except the NIST Clauser–Horne ratio, which I recomputed from the count table (1.109).
- Whether `fluid4d`'s derivations/11 was really committed before its first run cannot be checked from the
  history (23 seconds separate the two commits); I take the builder's word.

## Addendum 1 (written 20:20 PST, read at commit `9c58740`)

**A. An eval asked for by the owner of `fluid4d` after his own check of the same galaxies**
(`galaxies/kmos3d-peak-speed`, helper pk-kmos, 868f50a). This is the situation the rule "error model before any
theory is run" exists for, and it was handled in the open:

- The eval said in `selected_for` that its author had read `theories/fluid4d/derivations/11_output.txt` before
  writing the error model, and in three other places that the error model was "fixed before any theory was
  run". I asked for the three to be corrected before the commit; they were
  ([batch 34](out/audit3_batch34_to_pk-kmos.txt)). `fluid4d`, `mond`, `teves`, `newton` and the fork rows
  carry the flag *selected*, which the harness treats as a qualifier (`harness/scoreboard.py` lines 191 and 276:
  no own firm pass, no cross-sector credit).
- I ran five rows on it after the commit. `fluid4d`: PASS, χ²/dof 1.877 against a band edge of 2, 5.5σ as
  scored, marginal ("TENSION if errors were 10% smaller"). `status-quo` 1.43, `mond` 1.69, the fork TENSION
  2.38, `newton` FAIL 4.32. A marginal pass is not a firm pass, so no count on the page moves.
- **By `fluid4d`'s own rule** (committed in c88a79d before its first run: mean offset beyond 0.075 dex in either
  redshift bin = contradicted), applied to the eval's inputs: +0.100 dex at z < 1.2. **Contradicted.** The
  difference from the row's own first run (+0.070, "not contradicted, by 0.005") is the disc: the eval uses the
  thick disc the survey itself assumed when it derived the speeds, which is the consistent comparison.
  `fluid4d`'s README now says so on its first screen and under Known failures (a90284a, 561107a), at my request
  ([batch 38](out/audit3_batch38_to_fluid-2.txt)).
- The eval builder's own `sensitivity.py` (written after the first run and labelled so): with the response
  0.40 in place of 1/2 in the dominant error term, `fluid4d` and `mond` are TENSION. The pass depends on that
  one choice, which was made after reading the row's residuals. The eval's README says that it does not
  separate a constant scale, a scale following H(z) and a halo recipe, and that every row shares an unexplained
  trend of −0.11 dex between the redshift bands.
- A defect I found in the eval's `diagnostics.py` and its author fixed (3239c6b): the column "χ²/dof scored"
  was computed linearly in the speed while the harness scores in log₁₀, which flattered rows that are too slow
  (1.53 printed for 1.877).

What I would not sign: "fluid4d passes KMOS3D". What can be said: a marginal pass on an eval it asked for,
and contradicted by its own pre-stated rule with the survey's disc.

**B. A ruling asked by the fork's builder** ([batch 35](out/audit3_batch35_to_at-fork-2.txt)). The new eval gives
a radius and the Newtonian speed there; the fork's `galaxy.tully_fisher` answered with the far plateau, which
at z ~ 1–2.5 lies below the Newtonian speed and is nobody's claim. I ruled: answer with the fork's galaxy law
at the radius (as `mond` does), on four conditions (history of what was seen when; before/after for three
older uncounted cells that move in the fork's favour; `sparc-btfr` marked in-sample; the author's printed law
shown beside the scored one). All four are in a2d0cbe and 8d10ed6. The author's printed law at the radius
scores 3.68, the fork's cell 2.38: as on SPARC, the imported smooth function is what lifts it. The builder
reported two faults of its own unprompted (it saw the eval's number before committing; three old cells moved).

**C. Claims blocks** (f04dce1, docs/CLAIMS.md). 139 rows declare claims. The generated table prints "Source:
Not stated." for 20 of them, against the rule that a block is sourced or marked "our reading". The helper was
released before my note arrived; the list went to the lead (digest 7). **Open** at the time of writing. The
blocks of the lead's two rows are careful: shares are computed from declared parameters, `fluid4d` declares
95.3% of the energy budget unseen and entanglement "denied ... and the row is scored as failing".

**D. The parts of the status quo** (helper parts-2; nine rows of kind `status-quo-part`). They run the status
quo's code and are excluded from the frontier and from badges. `standard-model`'s strict counted passes went
from 8 to 34 by nesting (it now borrows the Bell tests and classical electrodynamics); its README's "What is
borrowed" was stale and did not say that the jump is not evidence. Sent to the lead (digest 6); the helper had
been released.

**E. New evals since the first version.** `cosmology/supernova-time-dilation` and
`cosmology/supernova-spectral-aging` (helper pk-decisive): typed numbers re-read (all identical); static rows
answer "no time dilation" with `stated: false` where the source does not discuss supernovae (Lerner et al.);
who is favoured is said (every expanding metric). `atomic/mercury-lande-g` is shown, not counted, because its
errors are invented, by its builder's own decision. `fluid4d/derivations/12` (the isothermal halo a referee
would ask for, rule committed first, fails 17.3 against 4.74): a negative result against the row, reported as
one.

**F. Typed numbers:** 65 rows now, no wrong value.

**G. My error, corrected to the lead in digest 6:** the row counts in digests 4 and 5 (58, 72) were wrong
(49, 53).

## Addendum 2 (written 20:32 PST, read at commit `d292440`)

**A. The most serious finding since the first version: a counted eval that the lead's own row must fail.**
`dynamics/saturn-external-field-quadrupole` (helper pk-decisive, 434cf2e; Cassini's bound Q2 = (3 ± 3)e-27 s⁻²,
quoted second-hand and said so) tests the external-field effect of MOND-like laws. `fluid4d` writes its galaxy
postulate P6 as a real density, ρ_d − mean = ∇·[(ν − 1) **g**_N]/4πG, which is the source term of quasi-linear
MOND; in the Galaxy's field near the Sun it gives Milgrom's quadrupole. I evaluated the integral independently
of the `mond` row's module ([q2_external_field_check.py](q2_external_field_check.py) and `.out`; it
reproduces the source paper's Table 2 to three digits and `mond`'s 8.4σ): with `fluid4d`'s own a₀ = 8.94e-11
m/s² the row gives Q2 = 2.59e-26 s⁻², **a counted FAIL at 7.6σ**. The row's sentence "P6 in the solar system
is zero to machine precision at Saturn" was true only of an isolated Sun. The row had no owner when I found
this (its helper had been released after declaring it frozen); it went to the lead in
[digest 9](out/audit3_batch48_to_lead.txt). The lead ruled "answer by P6 and take the FAIL, not the escape"
and gave the row to a new helper, fluid-3, which committed the reading and the expected failure before any
run (5eda35f). The cell itself was not yet on the board when this was written. The same postulate answers the
two uncounted wide-binary evals (expected: pass on one reduction of Gaia DR3, fail on the other).

**B. The same eval for the fork, by a ruling the builder asked for**
([batch 47](out/audit3_batch47_to_at-fork-2.txt)). The fork's repair F1 is an algebraic law with no field
equation. Applied literally to the Sun and a planet it has no anomalous quadrupole (a PASS) but implies a
uniform acceleration of every planet relative to the Sun of 6.8e-11 m/s², which every ephemeris excludes; the
builder found that itself and asked. I ruled the consistent completion (the quasi-linear field equation,
declared as an import on F1): counted FAIL at 8.4σ (e8fc9f3; the builder's own derivation of the integral
agrees with mine to four digits). The author's printed law leaves the solar system Newtonian and passes: **on
this eval the frozen original is better than the fork**, and the fork's tables say so.

**C. Rulings on error models, each before any theory was run on the eval.**

| eval | asked | ruling | why |
|---|---|---|---|
| `quantum/collapse-radiation-gran-sasso` ([batch 49](out/audit3_batch49_to_pk-limits.txt)) | Poisson only (quantum theory's zero at 2.1σ) or Poisson plus a floor of 69 counts (0.9σ)? | Poisson only, the ordinary 3σ rule, counted | the proposed floor was the excess itself: an error model set by the datum. The eval's text now says the target is an upper bound scored two-sidedly for want of a one-sided score |
| `cross/primordial-helium` ([batch 51](out/audit3_batch51_to_pk-cross.txt)) | score one of three helium analyses (the source paper's "conservative" one)? | no: the random-effects combination of the three printed on the page, as the same builder had done for big G | the status quo passes against two analyses and fails at 3.8σ against the third; choosing one chose the verdict. Rewritten in d292440, with the disclosure that a prototype of the status quo's module had been run once (0.2436) a minute before |
| `cosmology/tolman-surface-brightness` ([batch 50](out/audit3_batch50_to_pk-decisive.txt)) | counted? | not counted; may not be cited as a refutation of a static universe | the verdict is set by the luminosity-evolution assumption, not by the photometry; the builder proposed this itself |
| clock-redshift evals: `[gravity]` or `[gravity, quantum]`? ([batch 46](out/audit3_batch46_to_pk-cross.txt)) | | `[gravity]` | "the sectors its calculation needs" (docs/SCORING.md): the maser is an instrument. Otherwise cross-sector credit would measure instrumentation |

`cross/big-g-matter-wave` and `cross/primordial-helium` are the first counted cross-sector evals of the
session. By `harness/scoreboard.py` line 276 only the status quo can earn cross-sector credit on the first
(every other row that answers "the same G" is its twin); the eval now says so.

**D. Closed since the first version.** (1) The fixture `_patchwork` was re-cut as the control for `fluid4d`
0.5 (3b2a8d1): the same sectors stapled from published rows, 40 counted evals answered each, firm passes 32
against 31, 117,784 against 117,871 bits; "the board does not distinguish the two". That was my open item L3.
I asked for the sentence on `fluid4d`'s own first screen ([batch 54](out/audit3_batch54_to_fluid-3.txt)).
(2) Claims sources: the 20 blocks that printed "Source: Not stated." have one (8a11639, helper
claims-sources), and measured numbers quoted inside blocks are tied to data files or marked "from memory".
(3) `standard-model`'s README names what it borrows and says its jump in passes is nesting (92959d5).

**E. Typed numbers:** 79 rows; 14 more files since the first version (KMOS3D, two supernova papers, two
wide-binary papers, big G, Cassini, Eöt-Wash, FIRAS, LHAASO, primordial abundances, Super-Kamiokande, Gran
Sasso, pulsar–white-dwarf binaries, Lubin & Sandage). No wrong value. Two builders' own catches confirmed: the
big-G table prints 6.674255 for an experiment whose paper prints 6.674215; a secondary source describes one
pulsar with another's eccentricity and period.

**F. Not read:** the status quo's new modules (nucleosynthesis, matter-wave gravity, proton decay, FIRAS
spectrum, collapse radiation), the rows added for the new evals (large-extra-dimensions-add-1998 and others),
and pk-gravity2b's evals beyond their typed numbers. A second reviewer (audit-rows-b) is to take the
engineering rows, the fairness of the outsider rows against their PDFs, and attempts to game the complexity
and badge rules.

## Addendum 3 (written 20:57 PST, read at commit `929f333`)

**A. What happened to the two findings of addendum 2.** `fluid4d` now answers the counted Cassini quadrupole
by its own postulate and fails: Q2 = 2.593e-26 s⁻², 7.6σ, from its own integral, which agrees with my
independent one to better than 1e-4 (5eda35f reading, 3b1cc4d module, 5bd9cef run; the reading and the module
were committed before the run). Its README's first screen says "Its galaxy law fails inside the solar system"
and carries the control: the fixture `_patchwork` answers the same 41 counted evals with 32 firm passes
against 31, at 123 kbit against 127; "on this board the seven postulates buy nothing that stapling the same
lenders does not buy at the same length or less ... Nothing measurable yet." On the two uncounted wide-binary
evals it fails one reduction (10.9σ) and is in tension with the other (4.7σ), where its builder had written
"pass" before the run; the README says "the pass expected above did not happen". The fork took the same
counted FAIL (8.4σ). I would sign both READMEs' first screens as they stand at this commit.

**B. More rulings before first runs** (continuing the table of addendum 2):

| eval | asked | ruling | why |
|---|---|---|---|
| `quantum/bell-spins-delft-2015` ([batch 56](out/audit3_batch56_to_pk-limits.txt)) | count the first loophole-free Bell test (245 trials, S = 2.42 ± 0.20)? | shown, not counted | by its own statement it separates nothing at 3σ; three decisive evals of the same observable are already counted; counting it would add a "Bell pass" to every local row, the lead's two among them |
| `dynamics/gw-graviton-mass` ([batch 55](out/audit3_batch55_to_pk-gravity2b.txt)) | independent of the polarization eval? | counted | phase against frequency and antenna pattern are different numbers of one catalogue; the board already counts two observables of one survey. No row fails it, and its README says it cannot change any comparison |
| four optical evals from a database without uncertainties ([batch 63](out/audit3_batch63_to_pk-optics2.txt)) | count three? | none counted | every error is the builder's; its own check shows the data contradict the error model (0.3–0.5% between laboratories where 0.12% is allowed); the status quo fails two of them at χ²/dof 26 and 90 on that basis |
| `atomic/muonic-hydrogen-lamb-shift` ([batch 65](out/audit3_batch65_to_pk-proton.txt)) | which electron-side proton radius is the counted input? | CODATA 2022's electron-only adjustment, as proposed, with the history stated beside the cell | which radius is handed over decides the verdict (2.8σ with this one, a clear failure with the 2010 value); the counted one is a professional combination with its own expansion factor, not the builder's pick. The status quo's answer is declared a lookup of the published formula |
| two evals on quantum-dot photon histograms with no description on the machine ([batch 66](out/audit3_batch66_to_pk-hom.txt)) | count one? | both shown | what was measured is the builder's reading of file names and of the histograms; the allowance that lets the ideal quantum answer pass is invented. To be counted when the record's description is here |
| `particle/neutrality-of-matter-sf6` | published error, though it is the half-sum of two groups each 6σ from zero? | as published, counted | it is the paper's number and no verdict on the board depends on the alternative |

**C. A misprint inside a source, found on re-reading** (typed numbers, row for
`data/muonic-atoms-typed`): CODATA 2022 prints the electron-only proton radius as 0.8529(13) fm in its text
and 0.8529(43) fm in its Table XVI. The eval's builder had typed the table's value, which is the right one
(the relative uncertainty printed at both places is 51 × 10⁻⁴, and only (43) gives the 2.8σ the paper
states). With (13) the counted cell would read 9σ. Both printings and the choice are now in the data
folder's PROVENANCE.

**D. The fork, Result 8** (0ed0b2b). Its builder showed that the author's printed four-function tensor cannot
satisfy the author's full equation once a second body is present, while the first post-Newtonian equations can
be met and are Einstein's; it asked whether that licenses three out-of-scope cells (Nordtvedt, periastron,
preferred frame) as derived twins of the status quo. I ruled no ([batch 61](out/audit3_batch61_to_at-fork-2.txt)):
an equation without a two-body solution makes no two-body prediction, and picking the components that can be
met is choosing the answer. No cell changed. My own run of the script reproduced the first 28 of 57 output
lines before my ten-minute limit on a loaded machine; a second run is in the background.

**E. The first screen as built at 20:36 PST (commit aae0b62), read before the lead asked**
([digest 10](out/audit3_batch59_to_lead.txt)). The header and chart were of that run (146 evals, 102 counted,
status quo 70 firm passes; frontier: starobinsky-inflation, status-quo). The hand-written block "What this run
shows" was not: it gave "30 of 52 counted evals", 26 / 22 / 27 firm passes for `fluid4d`, the fork and
`_patchwork` (31 / 30 / 32 on that build), linked REPORT-2 as the independent review, and said "No counted
eval needs two sectors of physics in one calculation", which two counted evals now contradict. It also said
nothing of the two counted failures of the lead's rows on the Cassini quadrupole or of the control. The rows
built in this repository are listed last in the table, above the fixtures. **Open until the lead rewrites the
block after the full run.**

**F. A new statistic resting on remembered dates.** Every eval now carries `discovered`, "the year the
phenomenon asked about was first established by measurement", and the page groups evals into eras by it. Of
154 such notes, 151 are marked "(from memory)" and ten cite a file. They are dates, not measured numbers, and
they are marked, so the rule is kept; but the era columns are then a display computed from about 140
recollections. The page should say so where the eras are shown. Not yet sent; goes in the next digest.

**G. Typed numbers:** 86 rows. Since addendum 2: GWTC-3 Table VII (one declared departure from the table's
caption, with reasons I agree with), the Delft counts (read by me from the page rendered at 200 dpi, since
they are not in the text layer), quantum Hall, α-drift bounds, the SF6 neutrality paper, muonic atoms. The 47
refractive-index files are byte-identical copies of the upload. No wrong value.

**H. One fault of mine since addendum 2:** my commit helper ended with `-- review/` and twice swept the
second reviewer's staged files into my commits (03961fd, 83d92ac). Nothing was lost; the helper now names my
own paths only.
