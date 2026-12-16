# Third review, part 1: the new evals and their typed numbers

Reviewer: audit-3 (independent; builds nothing, owns no theory or eval). 2026-12-15, from 19:30 PST, while the
evals were being written. State described: commit b2b3133 (22:07 PST, the final board); status-quo verdicts are those of
results/status-quo as the full run had left them at that time. A second reviewer (audit-4,
review/REPORT-3-theories.md) has the theories, the scoring and the page. Typed numbers:
review/typed_numbers_checked.md, section "Session 3".

## 1. Summary

**What was read.** Every eval added in the session: 86, of which 38 are counted and 48 are shown and not
counted. For each: the typed numbers against their sources; what kind of thing the target is; when the
error model was written and whether a verdict turns on it; double counting; circularity; who is favoured;
the selftest; the era tag. Late in the night, on the lead's request, every counted eval of the repository,
old and new, was scored with three trivial answers (addendum 2).

**What was found.** The builders typed carefully and wrote down their own weaknesses. No typed number was
found wrong: about 1,250 strings are machine-checked in 30 data directories, eight tables or figures were
re-read by me on the page images and seventeen more sources against the text. What went wrong was at the
joints:

- Twice an eval was shaped around the status quo's answer after that answer was known: cases removed until
  it passed (finding 1), an error model chosen after the numbers were seen (finding 2).
- Five times a target was built at the status quo's answer: an error equal to the residual, a verbal bound
  or a one-sided limit centred on zero (findings 3, 10, 16, 17). Such a target gives every row that says "no
  effect" a pass at chi-squared zero, the two rows with a conflict of interest among them.
- The counting was uneven. Which evals were counted tracked the status quo's verdict (finding 5). One number
  was asked nine times under nine labels (finding 11). A pack reached the three counted evals it needs by
  asking one relation twice (finding 23). The column "firm passes" counted cells on evals added by people who
  knew the answer (finding 15).
- Closeness was not checked against trivial answers. One eval paid 94 % to a two-point extrapolation rule of
  1903 (finding 24); on another the textbook model scored 19 % and "zero for every nucleus" 15 % (finding 25);
  and on nine counted evals, old and new, a constant is a firm pass with no handle to tell an asserted
  constant from a derived one (finding 26).

Each was reported while the work was in flight and was corrected or ruled on the same night (section 4).

**What the board may say after the corrections.** All 29 of the status quo's PASS cells on the new counted
evals (27 in counted packs, 2 in the thermal preview) are on evals whose author knew its answer ("selected",
printed on the final board as "known beforehand"). Nothing the status quo gained tonight could have
come out otherwise on the day the eval was added. What did come out otherwise is in the evals it fails or is
in tension with: atomic/xray-k-lines, atomic/sodium-valence-levels, nuclear/alpha-decay-half-lives and
particle/three-jet-rate-running (counted), and, shown and not counted, the muonic Lamb shift, the proton radius, Kaufmann, the laboratory
values of G, the NIST Bell runs, the Zeeman levels, photon attenuation, the wide binaries, the nuclear
magnetic moments. On the final board fluid4d and asymmetric-tensor-fork each have six new counted
passes; all twelve are "selected" and counted as borrowed. The fork answered the two evals that test its own galactic law near the Sun
and fails both (finding 20).

**Where I was wrong.** Finding 8: I repeated a README's word "tension" for Wien's law at a 5 % error without
computing it. It is a pass. In two messages I wrote "I read both" of numbers I had at that moment only seen in
the typed file; I opened the PDFs afterwards and they are right (rows 14, 15 and 18 of the typed-number
list). In the message that carried finding 26 I wrote that the dynamics pack has 5 counted evals; it has 7. In the
spot check I wrote that the status quo declines seven of tonight's counted evals; it declines five.

## 2. What I would not trust yet

1. **A pass of the status quo on any eval added tonight as evidence for the status quo.** All 29 are
   "selected". They show that the implementation reproduces textbook results; they could not have failed on
   the day they were added. The page must print them apart (it now does: N (+S selected)), and no sentence
   should add them to the 30 firm passes of the last session.
2. **A pass on an eval that a constant passes.** Addendum 2: on nine counted evals (four of the seven in
   dynamics, three of the seven in lorentz, and quantum/millikan-charge-quantization and
   galaxies/slacs-light-vs-matter) answering zero, or one, is a firm pass, and the eval has no handle that
   tells an asserted constant from a derived one. Seventeen to twenty-three rows pass each of the older ones.
   Such a pass says "this row predicts no effect". The harness now counts them apart (27d2af8); read the dynamics and
   lorentz columns with that split, not as the single number they were.
3. **Closeness, wherever a trivial answer scores high.** The table of addendum 2 gives, for every counted
   eval, what zero, the centre of the prior and an input handed back score. Eight evals give a trivial answer
   more than half the status quo's closeness without a pass. A row's closeness on an eval should be read
   against that column.
4. **The counted evals whose error model is the builder's and not a published one.** They are tests at the
   precision the builder assigned, by a rule stated beforehand, and in every one the rival row fails by a
   wide margin, but the status quo's pass says little:
   mechanics/hist-kepler-third-law, hist-moon-test, hist-jupiter-oblateness;
   electromagnetism/hist-cathode-ray-rigidity, hist-light-speed-from-units, sagnac-earth-rotation (the error
   is the residual), barnett (its 1915 case), fizeau-drag (in part; "half drag" also passes it);
   thermal/radiation-constants-to-electron-charge, hist-brownian-charge-per-mol;
   quantum/franck-hertz, stern-gerlach (the beam count), millikan-charge-quantization, photoelectric-h (Table
   II), ghz-mermin and bell-chsh (the added term for the source);
   nuclear/gamma-spectrum-features (the builder's own reduction of raw spectra);
   dynamics/solar-system-perihelion-residuals (intervals read as standard deviations; scored as a band).
5. **"Fixed before any theory was run" for 44 of the 86 evals, 23 of the 38 counted.** The commit that
   adds the eval also touches theories/, so git cannot show the order; it rests on the builder's statement.
   The 23 counted ones: electromagnetism/barnett, electromagnetism/charge-neutrality, electromagnetism/faraday-rotation, electromagnetism/fizeau-drag, electromagnetism/hist-light-speed-from-units, electromagnetism/sagnac-earth-rotation, matter/triboelectric-polymers, mechanics/hist-kepler-third-law, mechanics/hist-moon-test, particle/colour-factors, particle/exotic-hadrons, particle/lepton-pairs-above-z, particle/muon-anomaly, particle/tau-polarisation, particle/three-jet-rate-running, quantum/bell-chsh, quantum/bell-human-choices, quantum/franck-hertz, quantum/ghz-mermin, quantum/photoelectric-h, quantum/quantum-hall-universality, quantum/quantum-hall, quantum/stern-gerlach.
   Where it was checkable it did not always hold (findings 1, 2; bell-chsh's README says one answer was
   computed first). The evals added after 20:00 PST have separate red commits. Script: review/eval_history.py.
6. **The new packs as packs.** quantum (9 counted), electromagnetism (7) and mechanics (3) enter the means.
   In each, every pass of the status quo is "selected", and its failures in the same subjects are among the
   evals shown and not counted (section 3). mechanics became a counted pack at 20:26 on its third eval, one
   number whose answer depends on a postulated interior of Jupiter. thermal (2 counted), matter (2 counted,
   nobody answers) and devices (none counted) are previews: thermal because its third eval asked the second
   one's question; devices because its errors are rounding steps or scatter about the law under test; matter
   because no row computes a contact charge and the optical evals use tabulated constants.
7. **11 counted evals are one number.** dynamics/solar-system-quadrupole, electromagnetism/charge-neutrality, electromagnetism/sagnac-earth-rotation, mechanics/hist-jupiter-oblateness, mechanics/hist-moon-test, particle/muon-anomaly, quantum/franck-hertz, quantum/quantum-hall-universality, quantum/quantum-hall, thermal/hist-brownian-charge-per-mol, thermal/radiation-constants-to-electron-charge.
   For three of them (franck-hertz, hist-moon-test, radiation-constants) a blind draw from the prior is not a
   FAIL 2 to 3.5 % of the time, and their READMEs now say so.
8. **Evals where the answer is the input.** electromagnetism/hist-light-speed-from-units,
   thermal/hist-brownian-charge-per-mol, quantum/bell-human-choices, and the Munich cases of quantum/bell-chsh.
   A row that returns what it is given passes. They test an equality between two measurements, which is real
   physics, but they cannot tell a derivation from an assertion.
9. **Targets that are fits or reductions, not measurements.** particle/colour-factors (parameters of a gauge
   theory), particle/tau-polarisation (hemisphere means rebuilt from fitted asymmetries; the pooled pass hides
   3.2 sigma on the three precise experiments), cosmology/supernova-time-dilation (one fitted exponent, plus 35
   measured rates), dynamics/solar-system-quadrupole and -perihelion-residuals (parameters fitted inside a
   general-relativistic ephemeris). Each eval says so. And particle/muon-anomaly: the status quo's answer is
   typed from the 2025 white paper with the lattice value; the data-driven value fails.
10. **The sorting of finding 5.** On the new evals the status quo passes 29 of the 33 counted ones it answers
    and 27 of the 44 shown ones. Every uncounted eval has a stated reason and I accept them one by one. The
    pattern remains, and a reader who sees only pack percentages does not see it.
11. **Typed numbers read by the typist and a script only.** Rows 26 to 29 of the typed-number list: the Planck,
    Maxwell, Millikan and Thomson (cathode rays) numbers, the two patents, Pierce's Table XII, the glueball
    masses, the muon g-2 pieces, the quantum-gravity claims. The checker proves the string is in the source,
    not that it is the right quantity.
12. **Anything quoted from the board before the full run finishes.** My tallies are from result files written
    during the run.

## 3. Counted and shown, by pack, at b2b3133

New evals only. "Answered" leaves out the evals the status quo declines or has not yet been run on.

| pack | new evals: counted / shown | status quo on the counted: PASS of answered | status quo on the shown: PASS of answered |
|---|---|---|---|
| atomic | 2 / 5 | 0 of 2 (sodium-valence-levels: fail; xray-k-lines: fail) | 1 of 5 (muonic-lamb-shift: tension; proton-radius: fail; sodium-fine-structure: fail; sodium-series-terms: fail) |
| cosmology | 1 / 2 | 1 of 1 | 0 of 1 (tolman-surface-brightness: fail) |
| devices (preview) | 0 / 4 | none counted | 3 of 4 (hist-coupled-circuit-wavelengths: fail) |
| dynamics | 2 / 1 | 2 of 2 | 1 of 1 |
| electromagnetism | 7 / 3 | 6 of 6 | 2 of 3 (kaufmann-1906: fail) |
| galaxies | 0 / 1 | none counted | 0 of 1 (wide-binaries: fail) |
| gravity | 0 / 1 | none counted | 1 of 1 |
| lorentz | 1 / 0 | 1 of 1 | none |
| matter (preview) | 2 / 2 | 0 of 0 | 1 of 1 |
| mechanics | 3 / 5 | 3 of 3 | 2 of 5 (boys-1895: fail; newtonian-constant: fail; pipe-friction-oregon: fail) |
| nuclear | 3 / 1 | 1 of 2 (alpha-decay-half-lives: fail) | 0 of 1 (magnetic-moments-odd-a: fail) |
| particle | 6 / 5 | 4 of 5 (three-jet-rate-running: tension) | 4 of 4 |
| quantum | 9 / 14 | 9 of 9 | 9 of 13 (bell-nist-raw: fail; double-slit-electrons: tension; photon-attenuation: fail; zeeman-lande-g: fail) |
| thermal (preview) | 2 / 4 | 2 of 2 | 3 of 4 (hist-mechanical-equivalent: tension) |
| all | 38 / 48 | 29 of 33 | 27 of 44 |

Old evals changed tonight: dynamics/preferred-frame-gravity and dynamics/solar-system-extra-acceleration went
from counted to shown (finding 17). No other old eval changed except for its era tag and note (checked with
git diff against 3d709f0), and no build.py of an old eval changed. harness/scoring.py, evalspec.py and
selftest.py are unchanged since 3d709f0; the changes to the scoreboard code are audit-4's part.

## 4. Findings that were accepted, and what was done

| # | finding | what was done |
|---|---|---|
| 1 | atomic/muonic-lamb-shift was being cut from six cases to the four the status quo passes | withdrawn before commit; six cases, TENSION, not counted (235c363) |
| 2 | particle/three-jet-angular counted on an error model chosen after the numbers were seen | not counted (9599f31) |
| 3 | electromagnetism/sagnac-earth-rotation: the error is the residual | passing rows named in selected_for; README says the pass could not have failed (8de0ae3); still counted |
| 4 | selected_for missing on the evals of two builders | added on every classic eval (a54b1c7, 8de0ae3) |
| 5 | counted or not tracks the status quo's verdict | the page prints the selected part of every count and the split by pack (329387d and the page); the sorting itself stands |
| 6 | ghz-mermin and leggett-inequality treat one kind of error in opposite ways | both treatments tabulated in both; leggett-inequality not counted (1f13d8c) |
| 7 | bell-chsh: the Munich cases are a chain | stated in scoring.note, verdicts given with Munich as one block (1f13d8c); the cases stay three |
| 8 | thermal/radiation-constants: Wien's failure rests on an understated error | both treatments in the README (cb057f2); my own wording corrected |
| 9 | one-number evals where a blind draw passes by luck | a README line each (bedef09, 6cf9929); a second case for the Millikan eval (3ebc413) |
| 10 | electromagnetism/michelson-morley gave 17 rows a counted pass at chi-squared zero | not counted (8de0ae3) |
| 11 | one number asked N times under a label | quantum-hall one case (2753288), photoelectric-h six (6b43659), stern-gerlach two (1659fa8), colour-factors two (032f534); rule in docs/PROCESS.md |
| 12 | git cannot show red before green | rule in docs/PROCESS.md (263dc2e); later evals comply; the earlier ones rest on the builders' word |
| 13 | tau-polarisation: the pooled verdict hides the precise data | README says so (d1645b9) |
| 14 | devices/hist-condenser-discharge-wavelength: error is the scatter about the law | not counted (7c2acb8) |
| 15 | "firm passes" counted selected cells | harness: counted_PASS_selected per row and pack; the flag is inherited by identical answers (329387d) |
| 16 | quantum/collapse-spontaneous-radiation: a limit centred on zero, counted | not counted (3083366) |
| 17 | two old dynamics evals built like the five uncounted tonight | both not counted (4c8c6f9); replaced by dynamics/solar-system-perihelion-residuals with the fitted values (99a181e), band verdict by my ruling (b988324) |
| 18 | cosmology/supernova-time-dilation: three corrections | made (0dce196); a second case with 35 measured rates added (971735f) |
| 19 | smaller points (stern-gerlach error of the mean, a probe changed after a flag, labels, era tags) | made (032f534 and the READMEs) |
| 20 | the fork had not answered the two evals that test its own law | it wrote its expectation first, then answered: FAIL on both |
| 21 | thermal/hist-latent-heat-steam counted on an unstated choice of calorie | not counted (fb94cce) |
| 22 | mechanics/hist-jupiter-oblateness: three notes | in its README (ea30a5b); counted |
| 23 | thermal reached three counted evals by asking one relation twice | hist-ion-diffusion-charge not counted (332592a); the pack stays a preview |
| 24 | atomic/sodium-series-terms: the two given members carry the answer (Ritz's rule scores 94 %) | not counted, the table in its README; replaced by atomic/sodium-valence-levels, which gives no neighbour (d606935) |
| 25 | nuclear/magnetic-moments-odd-a: closeness does not separate the textbook model from a constant | not counted, the table in its README; "Score the trivial answers first" is now a rule in docs/PROCESS.md |
| 26 | a trivial answer is a firm pass on 18 counted evals, 9 of them without a handle | harness: a firm pass by a constant that nothing probed is counted apart for every row (27d2af8, c835af8); a fixture that answers zero to everything is on the board |

Not accepted: none. Two were answered rather than changed (7: the cases stay three, with the chain stated;
5: the sorting stands, displayed).

## 5. Every eval of the session, one line each

"Red commit without a theory" is whether the commit that added the eval touches theories/ (yes means it does
not, so the order is on record).

**atomic**

| eval | counted | status quo | red commit without a theory | verdict of this review |
|---|---|---|---|---|
| sodium-valence-levels | yes | FAIL | yes | Sound. The replacement for sodium-series-terms: no neighbour is given. Trivial answers: hydrogen with sodium's labels 30 %, the centre of the prior 8 %; three typed quantum defects would reach 58 % and must be charged as fitted. |
| xray-k-lines | yes | FAIL | yes | Sound. NIST direct measurements read by script (column checked), published errors. Every row fails at parts in a million; that measures the implementations. |
| deuteron-radius | no | PASS | no | Radii by method, a view of the same comparison as the muonic Lamb shift. Fine as shown. |
| muonic-lamb-shift | no | TENSION | no | Finding 1. Six cases stand; the status quo is in tension (4.8 sigma against the Mainz radius). The verdict depends on which electron-based radius is asked, so it is rightly not counted. |
| proton-radius | no | FAIL | no | The record of the electron-based radii that disagree. Fine as shown. |
| sodium-fine-structure | no | FAIL | yes | A view of the levels that sodium-valence-levels counts (13 doublet splittings). Fine as shown. |
| sodium-series-terms | no | FAIL | yes | Finding 24. The two given members carry the answer to a part in ten thousand or better; an extrapolation test. Shown. |

**cosmology**

| eval | counted | status quo | red commit without a theory | verdict of this review |
|---|---|---|---|---|
| supernova-time-dilation | yes | PASS | yes | Sound (finding 18). A published fit and 35 ageing rates. No Robertson-Walker row can fail it; every pass is "selected". |
| cosmological-constant-magnitude | no | declines | yes | The target is a fitted parameter of Lambda-CDM; written for the causal-set estimate and says so. Fine as shown. |
| tolman-surface-brightness | no | FAIL | yes | A record of a dispute, one paper from each camp, neither corrected for evolution. Fine as shown. |

**devices**

| eval | counted | status quo | red commit without a theory | verdict of this review |
|---|---|---|---|---|
| hist-condenser-discharge-wavelength | no | PASS | yes | Finding 14. The error is the scatter about the law under test; shown. |
| hist-coupled-circuit-wavelengths | no | FAIL | yes | The ideal formula misses by a few per cent at the wave meter's precision. One misprint of the book dropped and declared (confirmed on the page). Fine as shown. |
| hist-cyclotron-resonance | no | PASS | yes | Three printed numbers of a patent checked for consistency; rounding errors only. Fine as shown. |
| hist-tesla-oscillator-frequency | no | PASS | yes | One number from a patent; a blind draw is not a FAIL 2.3 % of the time. Fine as shown. |

**dynamics**

| eval | counted | status quo | red commit without a theory | verdict of this review |
|---|---|---|---|---|
| solar-system-perihelion-residuals | yes | PASS | yes | Counted by my ruling, verdict as a band: the printed intervals are not standard errors. The six values come from one fit. |
| solar-system-quadrupole | yes | PASS | yes | Sound (finding 20). A measured value with its published error; one number, second-hand, from a general-relativistic ephemeris. |
| graviton-mass-bound | no | PASS | yes | A one-sided limit centred on zero by the builder; shown by the builder on that ground. |

**electromagnetism**

| eval | counted | status quo | red commit without a theory | verdict of this review |
|---|---|---|---|---|
| barnett | yes | PASS | no | Four modern values from a review (read in the PDF) and Barnett 1915 with an error that is the builder's; no verdict depends on it. |
| charge-neutrality | yes | PASS | no | Sound. A measured null with its published error and a handle (the number of electrons). One case. |
| faraday-rotation | yes | declines | no | Sound. Published errors; the status quo declines and the classical electron theory fails. |
| fizeau-drag | yes | PASS | no | One experiment, three series, a common error that is the paper's. It cannot separate relativity from Fresnel's ether, and says so. |
| hist-cathode-ray-rigidity | yes | PASS | yes | A test to a factor of two (the error is the scatter of Thomson's four apparatus, a rule of the builder). It separates the electron from the ion by a factor of a thousand. |
| hist-light-speed-from-units | yes | PASS | no | A test at 5 %. A row that returns its input passes; the eval says so. |
| sagnac-earth-rotation | yes | PASS | no | Finding 3. Counted, but the error is the residual itself: the passes could not have failed. Only the carried ether's failure is evidence. |
| hist-cathode-ray-crossed-fields | no | PASS | yes | Thomson's second table, shown beside the counted one. |
| kaufmann-1906 | no | FAIL | no | Data known to be wrong (the fastest rays exceed c); both theories fail. Rightly shown. |
| michelson-morley | no | PASS | yes | Finding 10. Targets are verbal bounds around zero and the modern eval asks the same question far more sharply; shown. |

**galaxies**

| eval | counted | status quo | red commit without a theory | verdict of this review |
|---|---|---|---|---|
| wide-binaries | no | FAIL | yes | Two analyses of one catalogue that contradict each other, one case each. Rightly shown. |

**gravity**

| eval | counted | status quo | red commit without a theory | verdict of this review |
|---|---|---|---|---|
| inverse-square-short-range | no | PASS | yes | Limits centred on zero by the builder; shown by the builder on that ground. |

**lorentz**

| eval | counted | status quo | red commit without a theory | verdict of this review |
|---|---|---|---|---|
| vacuum-dispersion-lhaaso | yes | PASS | yes | Sound. Published best fit and interval; sharper than the older eval, whose cell it repeats for every row that answers zero. |

**matter**

| eval | counted | status quo | red commit without a theory | verdict of this review |
|---|---|---|---|---|
| triboelectric-polymers | yes | declines | no | Published standard deviations are repeatability of one laboratory. Nobody answers; it lowers every row alike. |
| triboelectric-series | yes | declines | yes | As above; the work-function rule is tested on the data that suggested it (selected) and fails. |
| drude-metals | no | declines | yes | Read at the level of the README. A preview; the error model was fixed before any theory. |
| kramers-kronig | no | PASS | yes | Read at the level of the README. Tabulated optical constants, not measurements with errors; shown. |

**mechanics**

| eval | counted | status quo | red commit without a theory | verdict of this review |
|---|---|---|---|---|
| hist-jupiter-oblateness | yes | PASS | yes | Finding 22. The data leave the interior free; the status quo's answer rests on a postulated polytrope. One number. |
| hist-kepler-third-law | yes | PASS | no | Errors from the scatter between observers (a rule of the builder, generous: chi-squared 0.17 per degree of freedom). The vortex fails by four orders. |
| hist-moon-test | yes | PASS | no | One number at 3 %. The input is the mean of five astronomers and not Newton's chosen 60. A blind draw is not a FAIL 2.2 % of the time. |
| boys-1895 | no | FAIL | no | Boys's G is 0.25 % below today's and his error did not cover it. Rightly shown. |
| cavendish-1798 | no | PASS | no | All 29 densities confirmed on the page. The status quo's verdict turns on an error the builder chose; rightly shown. |
| hist-pendulum-collisions | no | PASS | yes | Three worked examples in round numbers. Rightly shown. |
| newtonian-constant | no | FAIL | no | Seventeen measurements that disagree among themselves; no constant passes. Rightly shown. |
| pipe-friction-oregon | no | FAIL | yes | Numbers copied from a software package, errors from their own scatter. Rightly shown. |

**nuclear**

| eval | counted | status quo | red commit without a theory | verdict of this review |
|---|---|---|---|---|
| alpha-decay-half-lives | yes | FAIL | yes | Sound. 133 emitters read by script, published errors, stated selection; closeness separates a constant (4 %) from Gamow (48 %) from a fit (60 %). |
| gamma-lines | yes | declines | yes | ENSDF evaluated energies; nobody answers. One of 59 cases is also a case of nuclear/excitation-energies. |
| gamma-spectrum-features | yes | PASS | yes | The builder's own reduction of raw spectra, with search windows centred on the status quo's answers (selected). Careful; chi-squared 0.16 per degree of freedom examined in the README. |
| magnetic-moments-odd-a | no | FAIL | yes | Finding 25. Closeness does not separate the single-particle model (19 %) from zero (15 %). Shown. |

**particle**

| eval | counted | status quo | red commit without a theory | verdict of this review |
|---|---|---|---|---|
| colour-factors | yes | PASS | no | Targets are fitted parameters of a gauge theory, and the eval says so. Two cases after the merge. The abelian row fails on any reading. |
| exotic-hadrons | yes | declines | no | PDG masses; nobody answers. A slot. |
| lepton-pairs-above-z | yes | PASS | no | Sound. 104 numbers from HEPData; one block (DELPHI tau asymmetries) fits badly and the README shows it. |
| muon-anomaly | yes | PASS | no | The status quo's answer is typed from the 2025 white paper (lattice) and carried; the README says which choice that is. The data-driven row fails. |
| tau-polarisation | yes | PASS | no | Finding 13. The pooled PASS hides 3.2 sigma on the three precise experiments; the README now says so. |
| three-jet-rate-running | yes | TENSION | no | Sound. The status quo was left just outside the band (tension). |
| four-jet-angles | no | PASS | no | Values read off plots, without errors. Rightly shown. |
| glueball-spectrum | no | declines | no | Candidates are identifications, not measurements of "made of gluons". Rightly shown. |
| muon-lifetime | no | PASS | no | The inverse of particle/w-mass; a circular pair. Rightly shown. |
| proton-lifetime | no | PASS | yes | Limits centred on zero by the builder; shown by the builder on that ground. |
| three-jet-angular | no | PASS | no | Finding 2. Error model chosen after the numbers were seen; shown. |

**quantum**

| eval | counted | status quo | red commit without a theory | verdict of this review |
|---|---|---|---|---|
| bell-chsh | yes | PASS | no | Innsbruck's printed value is the best of four runs (the builder checked the raw time tags); the three Munich cases are a chain (finding 7). Local realism fails on any reading. |
| bell-human-choices | yes | PASS | no | By design the input holds the quantum answer: a null test of "does it matter who chooses". |
| franck-hertz | yes | PASS | no | One number, 4.9 V with half the printed range as its error. A blind draw is not a FAIL 3.5 % of the time. |
| ghz-mermin | yes | PASS | no | Finding 6. The status quo passes only with the builder's added 0.8 % for the source; both treatments are now in the README. |
| millikan-charge-quantization | yes | PASS | yes | The error rule is the builder's reading of a stated accuracy; two drops chosen by Millikan; the scale choice is declared. The continuous-charge row fails on either scale. |
| photoelectric-h | yes | PASS | no | Six cases after the rebuild; the 4 % on Table II is the upper end of a stated range (generous: chi-squared 0.17 per degree of freedom). |
| quantum-hall-universality | yes | PASS | no | Sound. A measured null with its published error and a handle. One case. |
| quantum-hall | yes | PASS | no | One case after the rebuild (finding 11). The status quo's answer is a constant fixed by definition of the units since 2019. |
| stern-gerlach | yes | PASS | no | Two cases after the rebuild; the error of the beam count (0.25) is the builder's. It cannot separate spin from the old quantum theory, and says so. |
| bell-innsbruck-raw | no | PASS | yes | The raw record behind one case of bell-chsh; one rule rewritten after a first look, and said. Rightly shown. |
| bell-munich-raw | no | PASS | no | The events behind two cases of bell-chsh. Rightly shown. |
| bell-nist-published | no | PASS | no | One number seen before the answer was computed. Rightly shown. |
| bell-nist-raw | no | FAIL | no | The published parameters over-predict five runs of six; both rows fail. Rightly shown. |
| collapse-spontaneous-radiation | no | PASS | yes | Finding 16. A limit centred on zero; the measured count is 70 above the simulated background. Shown. |
| compton-shift | no | PASS | no | Compton printed no errors; the errors are the builder's. Rightly shown. |
| delayed-choice | no | PASS | no | The quantum cell cannot fail here; errors are the builder's. Rightly shown. |
| double-slit-electrons | no | TENSION | no | A reading off a figure by script. Rightly shown. |
| hom-quantum-dot | no | PASS | yes | The layout of the experiment is inferred from the histograms. Rightly shown. |
| leggett-inequality | no | PASS | no | Finding 6. One number; shown. |
| molecule-diffraction | no | PASS | no | A reading off a figure by script. Rightly shown. |
| photon-antibunching | no | declines | yes | Same record as hom-quantum-dot; the status quo does not answer. Rightly shown. |
| photon-attenuation | no | FAIL | no | XCOM is a calculation, not a measurement. Rightly shown. |
| zeeman-lande-g | no | FAIL | no | No errors in the source file. Rightly shown. |

**thermal**

| eval | counted | status quo | red commit without a theory | verdict of this review |
|---|---|---|---|---|
| hist-brownian-charge-per-mol | yes | PASS | yes | Nine drops with the book's weights. A row that returns its input passes. |
| radiation-constants-to-electron-charge | yes | PASS | yes | Finding 8. The inputs are means of two experiments each; Wien's verdict goes from FAIL to PASS inside the range of error the README considers. |
| hist-ion-diffusion-charge | no | PASS | yes | Finding 23. The same relation as the Brownian eval; shown. |
| hist-latent-heat-steam | no | PASS | yes | Finding 21. The verdict turns on which calorie; shown. |
| hist-mechanical-equivalent | no | TENSION | yes | Errors are rounding steps only. Rightly shown. |
| hist-steam-specific-heat | no | PASS | yes | The error is one reading of how many digits of "1740" are significant. Rightly shown. |

## 6. Typed numbers

review/typed_numbers_checked.md, section "Session 3", lists 29 rows: eight sources read on the rendered page
(Millikan 1916 Table II; Gerlach and Stern's table; Compton's Table I; Cavendish's 29 densities; the GINGERINO
figure legends; Boys p.69; Pierce's Table XIII; Thomson's ion tables), seventeen read in the text of the PDF
or HTML, and four groups checked by machine only. No mismatch. One misprint of a source (Pierce, "465") had
been found and dropped by its builder. Two things the machine check cannot see were checked by hand where it
mattered: which column of a table a number comes from (CODATA Table XVI, LHAASO Table I, the NIST X-ray
pages) and whether a number is a value or a limit.

## 7. The record of the night

The batches and addenda below are as they were written, with the state of each finding in its heading.

## Batch 1 (19:30 to 19:40 PST): 50 new evals read

### 1. atomic/muonic-lamb-shift was being cut to the cases the status quo passes. FIXED (235c363)

- Commit 7cd1dac had six cases; its README table printed status-quo chi-squared 34.5, 4.6 sigma, TENSION
  (4.8 sigma against the Mainz 2010 radius).
- The working tree then moved the two electron-proton scattering radii (Mainz 2010, PRad 2019) to NOT_CASES;
  the result became four cases, chi-squared/dof 2.68, PASS, and the eval said "Counted".
- The stated reason ("a case for each would fail every theory for a reason that lies in the experiments") is
  false: the three proton cases have the same target (202.3706 meV), so a theory whose muonic shift does not
  follow the electron radius scores zero on them. The removed cases fail only theories of the form
  E_QED + C r^2, that is, the row named in selected_for.
- Even the proton case that was kept passes only on the factor 1.7 by which CODATA expands its input errors.
- Reported to the lead at 19:32; withdrawn before commit at 19:33 (235c363: six cases, TENSION, counts: false).

### 2. particle/three-jet-angular was counted on an error model chosen after the theories' numbers were seen. FIXED (9599f31)

README, "Error model": "The error model was chosen after seeing those numbers"; "What is honest to claim":
"the status quo's pass here rests on the wide reading of the input error". With the published errors alone the
README's own table gives chi-squared 46 for 6 points for lowest-order QCD (a FAIL); with the builder's error,
13.3 (PASS). By docs/SESSION3_CONVENTIONS.md it is counts: false. The scalar gluon's failure survives both.

### 3. electromagnetism/sagnac-earth-rotation: the error is the residual. FIXED (8de0ae3: rows named in selected_for, README says the pass could not have failed)

eval.yaml, theory_laden, second item: the 1 mrad (0.31 Hz) is "the authors' reading of the very difference
between the expected and the measured mean". Measured minus predicted is 0.38 Hz, so every row that answers
S Omega sin(latitude) is at about 1.2 sigma by construction. The README's "Does a verdict depend on the error
that is ours? No" is wrong in the sense that matters: that pass could not have failed. The carried ether's
failure (0 Hz against 280 Hz) is solid. Correction: name the passing rows in selected_for, one sentence in
the README.

### 4. selected_for was missing where the builder knew the answer. FIXED (a54b1c7, 8de0ae3)

pk-interference and pk-eras flag every textbook cell; pk-classic-em and pk-gamma do not. At 19:37 the only
new counted status-quo PASSes not marked "selected", and so the only ones the board shows as passes that
could have failed, were: electromagnetism/fizeau-drag, barnett, charge-neutrality, sagnac-earth-rotation,
and nuclear/gamma-spectrum-features. Each README says in words that the answer was known ("chosen because
the classical answer is famous and wrong"; "the search windows are centred on its answers").

### 5. Whether an eval is counted tracks the status quo's verdict. OPEN (for the page)

New evals the status quo answers, at 19:37: counted, 24 PASS, 1 TENSION, 1 FAIL; shown and not counted,
11 PASS, 10 FAIL or TENSION. Every uncounted eval has a stated reason and I accept most of them; three were
uncounted after a status-quo non-pass (mechanics/newtonian-constant, atomic/muonic-lamb-shift,
quantum/bell-nist-raw), one after a pass (mechanics/cavendish-1798). A pack percentage near 100 for the
status quo on the new packs is partly this sorting. The page should print the second tally beside the first.

### 6. quantum/ghz-mermin and quantum/leggett-inequality treat the same kind of error in opposite ways. FIXED (1f13d8c: both treatments tabulated in both; leggett-inequality not counted)

Both ways favour quantum mechanics; both are declared in the READMEs. ghz-mermin: with the printed errors
only, the status quo has chi-squared 12.8 for 2 numbers (p = 0.0017, not a PASS); the added 0.8 % for the
source's contrast makes it 6.2 (PASS). leggett-inequality: the same kind of term is withheld; with it the
Leggett row is at 1.8 sigma (PASS), without it at 3.2 (TENSION). Correction: both treatments in both score
tables; leggett-inequality not counted (one number).

### 7. quantum/bell-chsh: the three Munich cases are a chain. ANSWERED (1f13d8c: stated in scoring.note, verdicts given with Munich as one block; the cases stay three)

The input of each Munich case is the S of the run before it, so the target of one case is the input of the
next, each run's error enters two cases, and the status quo's answer there is "the same as last time". No
verdict flips (local realism fails on Innsbruck alone; quantum mechanics 1.7 per degree of freedom).

### 8. thermal/radiation-constants-to-electron-charge: Wien's failure rests on an error the README calls understated. FIXED by pk-fix; and a correction to this reviewer

1 % for the Stefan constant gives 7.5 sigma. I wrote that the README's own 5 % "gives a tension", repeating
the README's word without computing it. That was wrong: pk-fix computed it with harness.scoring, and at 5 % Wien's
law is 2.1 sigma off, which is a PASS under the eval's rule. The row FAILs only while the Stefan error is below
1.9 %, is in TENSION from 1.9 % to 3.4 %, and passes above. So the finding is stronger than I stated it: the
verdict on Wien's law goes all the way to PASS inside the range the README itself considers. The status quo's
pass (0.5 sigma) does not move, and the cell is "selected".

### 9. One-number evals: the selftest's single noise draw can pass by luck. FIXED (bedef09, 6cf9929: a README line each)

1000 blind draws from each prior (script in this directory, noise_mc.py), fraction not FAIL:
quantum/leggett-inequality 4.9 %, quantum/franck-hertz 3.5 %, mechanics/hist-moon-test 2.2 %,
thermal/radiation-constants-to-electron-charge 1.9 %; not counted: quantum/double-slit-electrons 7.4 %,
devices/hist-tesla-oscillator-frequency 2.3 %. All others below 1 %.

### Typed numbers re-read by this reviewer on the page images

| source | what | result |
|---|---|---|
| Millikan 1916, p.375 (PDF p.95) | Table II, nine slopes and the mean, including the four rows whose decimal point the OCR lost | 10 of 10 |
| Gerlach and Stern 1922, p.354 (PDF p.362) | the table of deflections with subscript digits | 4 of 4 |
| Compton 1923, p.496 (PDF p.16) | Table I, angles and wave-lengths | all |
| Cavendish 1798, p.520 (PDF p.52) | the 29 densities | 29 of 29 |
| GINGERINO 2020, Fig. 2 | four mean frequencies in the legends | 4 of 4 |

Every data/*/check_typed_numbers.py passes (run 19:31 PST). ./pe selftest is green for all 45 evals present at 19:31.

### Fine as they stand

mechanics/hist-kepler-third-law (errors generous, chi-squared/dof 0.17, nothing flips), hist-moon-test,
cavendish-1798, newtonian-constant, boys-1895 (not counted, reasons sound); particle/colour-factors (fits, and
says so; the abelian row fails on any reading), three-jet-rate-running (left at TENSION), muon-anomaly (the
choice of the lattice value is declared and the cell is selected); nuclear/gamma-lines;
matter/triboelectric-series; quantum/quantum-hall, quantum-hall-universality, photoelectric-h, stern-gerlach;
electromagnetism/hist-cathode-ray-rigidity and -crossed-fields, hist-light-speed-from-units.

## Batch 2 (19:38 to 19:45 PST)

### 10. electromagnetism/michelson-morley gave 17 rows a counted pass at chi-squared zero, the two conflicted rows among them. FIXED (8de0ae3: shown, not counted)

Commit 74c38f1. eval.yaml, theory_laden, first item: "The targets are zero, the authors' conclusion ... not a
fitted amplitude"; the errors are the words "probably less than the fortieth part" read as one standard
deviation. So the target is not a measurement with a published error, and every row that answers 0 scores
exactly 0. The eval reuses the observable of lorentz/light-speed-isotropy on purpose (README: "every row that
answers that eval answers this one") and says itself that the modern eval asks the same question ten million
times more sharply. For every row it is one claim scored a second time, in a new pack. At 19:38 it was the only
new eval that fluid4d (flag borrows:status-quo) or asymmetric-tensor-fork (flag asserted-null) passed.
selected_for names three rows; the builder knew the answer of all twenty.
Correction: counts: false (history; dominated by the modern eval for every row). Reported to the lead 19:38.

### 11. One number asked N times under a label and counted as N cases. FIXED (2753288, 6b43659, 1659fa8; re-read 19:56: quantum-hall one case 25812.8087 +- 0.0013 with the error scaled by the scatter, photoelectric-h six cases, stern-gerlach two, label inputs gone). Still labelled: particle/colour-factors ('analysis'), quantum/bell-munich-raw and bell-human-choices ('measurement'), mechanics/cavendish-1798 ('wire')

quantum/quantum-hall, build.py line 14: every case has inputs {plateau_index: 1.0, laboratory: name}. The nine
cases are one question told apart by the name of the laboratory. The status quo's result file shows
available_bits 214.8 and matched_bits 211.8 for one constant of about 24 bits. The same device is used in
quantum/photoelectric-h (input "measurement" is the case id; four of the nine rows of Table II are the same
pair of lines), quantum/stern-gerlach ("photograph"), particle/colour-factors ("analysis"),
quantum/bell-munich-raw and mechanics/cavendish-1798 ("wire"). Other builders merged repeats into one case
(nuclear/gamma-spectrum-features, "One case per question"; particle/tau-polarisation, "a question is asked
once"). Anything on the page that sums cases or matched bits is inflated by these, and the case id reaches the
theory as an input. Correction: one case per distinct question, repeated measurements as one array target or
as a weighted mean with the error scaled by the scatter.

### 12. For 30 of the first 52 new evals git cannot show that the error model came before the theory. RULE MADE (docs/PROCESS.md, 263dc2e; the later evals have separate red commits); the thirty stay on the builders' word

The commit that adds eval.yaml also adds the module that answers it (all evals of pk-classic-em,
pk-interference, pk-bell, pk-qcd, pk-leptons; for example 9280cd8, ef7e6a4, 87967e4, 7cd1dac, 1090583).
docs/WRITING_AN_EVAL.md, step 8, asks for a separate "red:" commit. pk-eras, pk-gamma and the authors of
atomic/xray-k-lines and the thermal eval did that. For the thirty, "fixed before any theory was run" is the
builder's statement; quantum/bell-chsh's README itself says the Delft answer was computed first.
Correction: from now on a "red:" commit holds evals/ and data/ only; FINDINGS says which evals rest on the
builder's word. Script: review/eval_history.py.

### 13. particle/tau-polarisation: the pooled verdict hides the precise data. FIXED (d1645b9: the README says so)

README: chi-squared 27.4 for 15 numbers (2.2 sigma, PASS), of which the nine coarse bins of L3 give 6.0 and the
three precise experiments 21.4 for 6, which alone is p = 0.0016, below the line of 0.0027. The README prints
21.4 for 6 and does not say what it means. The cell is "selected", so no total moves.

### 14. devices/hist-condenser-discharge-wavelength: the error is the scatter about the law under test. FIXED (not counted; the devices pack has no counted eval)

Declared in eval.yaml; the README adds that the 3 % trend is inside the error "only because that error is
generous". Same kind as finding 3. The pack has one counted eval and is a preview either way.

### Checked in this batch and fine

- atomic/xray-k-lines build.py reads the column "Experimental, Direct" (copper K-L3 8047.8227(26) against the
  page) and never the theoretical column; it is counted with the status quo failing.
- Munich S values against Tables S4 to S10 of arXiv:1611.04604, PDF pages 24 to 27 (4 of 4, with dates).
- CODATA 2022, Table XVI, column "No muonic atom data" (0.8529(43), 2.1326(17)) and the factor 1.7 on p.21.
- Principia, Phaenomena I, II and IV (read, not recounted); glueball candidates against the PDG listings.
- No data file is shared between a new counted eval and an old counted one (review/shared_data.py).
  particle/three-jet-rate-running shares nothing with particle/alpha-s-running.
- Counted with no row, or only a failing historical row, answering: electromagnetism/faraday-rotation,
  matter/triboelectric-polymers, particle/exotic-hadrons, nuclear/gamma-lines. They lower every row alike.
- Read at the level of the README only, all not counted: electromagnetism/kaufmann-1906, quantum/compton-shift,
  delayed-choice, bell-munich-raw, bell-nist-raw, double-slit-electrons, molecule-diffraction,
  photon-attenuation, zeeman-lande-g, matter/kramers-kronig, drude-metals, devices/hist-coupled-circuit-wavelengths,
  hist-cyclotron-resonance, hist-tesla-oscillator-frequency, particle/glueball-spectrum, muon-lifetime,
  atomic/proton-radius, deuteron-radius.

## Batch 3 (19:43 to 19:50 PST)

### 15. The column "firm passes" counts cells flagged "selected": all 19 of the status quo's new firm passes are such cells. FIXED in the harness (329387d: counted_PASS_selected per row and pack, the flag inherited by identical answers); the page to be re-read

harness/scoreboard.py lines 104 and 365: counted_PASS is "verdict PASS and not marginal". scoreboard.json of
03:44 UTC: the status quo has 19 PASS cells on new counted evals in counted packs, and all 19 carry the flag
"selected" (script review/new_passes.py). docs/WRITING_AN_EVAL.md, step 6, says such a cell "is not counted
among passes that could have failed". The column counts it: 30 before tonight, 49 now. Nothing the status quo
gained tonight could have come out otherwise on the day the eval was added.
The flag is also not inherited: selected_for names the rows known when the eval was written, and a row that
later borrows the same module gets the same answer without the flag.
Correction: print "N (+S selected)"; headline with N; inherit the flag through borrows and identical answers.

Counted and shown, new evals only, status quo, at 19:44 (review/new_evals_by_pack.py):

| pack | counted: PASS of answered | shown, not counted: PASS of answered | non-passes among the shown |
|---|---|---|---|
| quantum | 8 of 8 | 6 of 10 | bell-nist-raw, double-slit-electrons, photon-attenuation, zeeman-lande-g |
| electromagnetism | 6 of 6 | 2 of 3 | kaufmann-1906 |
| mechanics (preview) | 2 of 2 | 1 of 3 | boys-1895, newtonian-constant |
| particle | 4 of 5 (three-jet-rate-running in tension) | 3 of 3 | |
| atomic | 0 of 1 (xray-k-lines fails) | 1 of 3 | muonic-lamb-shift, proton-radius |
| devices (preview) | 1 of 1 | 2 of 3 | hist-coupled-circuit-wavelengths |

### More typed numbers re-read on the page images (19:44)

Boys 1895, p.69 (5.5270, 6.6576e-8, "at the outside 2"): fine. Pierce 1910, Table XIII, p.237: 22 of 22 as
printed, including the 465 at 40 turns, which is a misprint of the book and which the builder dropped and
declared. BIG Bell Test, Table I p.4 and pp.21, 25: 4 of 4 values with errors.

## Batch 4 (19:49 to 20:00 PST)

### 16. quantum/collapse-spontaneous-radiation: a target built at the status quo's answer. FIXED (3083366: shown, not counted)

Commit 8df68b0 counted it. build.py sets the target to 0.0 with sigma = 109/1.645, and eval.yaml says "Zero
emission is then at the centre by construction". The paper's numbers are 576 counts measured against 506
simulated. By docs/WRITING_AN_EVAL.md ("the target is the measured value") "no emission" would be 2.9 counting
standard deviations from the excess: a FAIL under this eval's own band rule. Nobody takes the excess for a
signal, because the simulation is incomplete and carries no error, and that is why the number is a limit and
not a measurement. The failure of the parameter-free Diosi-Penrose model (140,000 counts against a limit of
109) does not need the eval to be counted.

### 17. The rule applied tonight to five new evals was not applied to two old ones of the same construction. FIXED (4c8c6f9: both dynamics evals shown, not counted; the rule is in docs/PROCESS.md, 263dc2e)

"A one-sided limit turned into a Gaussian centred on zero by us; zero is the status quo's answer by
construction": on that ground electromagnetism/michelson-morley, quantum/collapse-spontaneous-radiation,
particle/proton-lifetime, dynamics/graviton-mass-bound and gravity/inverse-square-short-range are shown and not
counted. Built the same way and counted:

- dynamics/preferred-frame-gravity (eval.yaml lines 36 to 37: "targets are zero and the published limit is
  used as one standard deviation"): 5 of 5 targets are zero; 13 of 15 answering rows pass at chi-squared 0.
- dynamics/solar-system-extra-acceleration (lines 41 to 52: "we score them as such, centred on zero"): 6 of 6
  targets are zero; 19 of 21 answering rows pass at chi-squared 0.
- the tensor-ratio case of cosmology/planck2018-primordial (line 43).

These two dynamics evals are firm passes of the status quo, fluid4d (borrowed), asymmetric-tensor-fork,
string-theory and _patchwork. Either they are shown and not counted like the five, or the rule is written so
that it separates them (for instance by the null handle, which preferred-frame-gravity has and the other
does not). I recommended the first, since a separating rule written tonight would be written by the owner of
two of the rows that gain. Script: review/zero_targets.py. Sent to the lead and audit-4 at 19:57.

### 18. cosmology/supernova-time-dilation. Fine, with three corrections made (0dce196)

One published fit (b = 1.003 +- 0.005 +- 0.010, typed and read by me on p.1) and, since 971735f, the 35
spectral ageing rates of Blondin et al. 2008 read from the PDF by script (the build reproduces the paper's
chi-squared of 27.0 and 150.3). No Robertson-Walker row can fail it; selected_for now lists every row known to
answer 1 + z or 1, fluid4d and asymmetric-tensor-fork included. The README now names the counted eval with the
same DES supernovae (cosmology/des-dovekie-nodes) and says why this one still counts (widths, not peak
brightness). The second case was added after the first had been answered; its targets and errors are the
published table, so this is not a change of an error model.

### 19. Smaller points, none moves a verdict. FIXED (stern-gerlach 0.975 +- 0.098; the bell-chsh README lists the probe change; colour-factors merged to two cases; era notes cross-reference each other)

- quantum/stern-gerlach after the rebuild: the two photographs are averaged and the error divided by the
  square root of two (0.975 +- 0.069). The README says both use one magnet calibration, and Gerlach and Stern's
  "about 10 per cent" is a limit of error of the method. The error of the mean should stay 10 %.
- quantum/bell-chsh (1f13d8c): the directions were taken out of the jitter probe after the first run flagged
  the status quo's response as "rough". The reason given is sound (every experiment sits at the optimum of its
  settings, where any smooth rule has no first-order response), and the off-grid questions still probe the
  directions. It is a change of an eval made after seeing a flag on the favoured row and should be listed as
  such in the README.
- quantum/bell-human-choices (counted): by design the input holds the answer for quantum mechanics (the
  contrast is S with the generator's settings; the answer is that S). It is a null test of "does it matter who
  chooses", and the README says so. Munich's directions are assumed.
- Era tags: particle/alpha-s-running is "nuclear" and particle/three-jet-rate-running "modern" for the same
  physics; lorentz/light-speed-isotropy is "einstein" and electromagnetism/michelson-morley "electric" for the
  same question; devices/hist-cyclotron-resonance is "nuclear" though its own note says the physics is the
  Lorentz force of 1895. All other tags read as plausible.

### Not counted, read, fine

particle/proton-lifetime, dynamics/graviton-mass-bound, gravity/inverse-square-short-range (limits; the
builders applied the rule themselves), galaxies/wide-binaries (two analyses that contradict each other, one
case each), particle/four-jet-angles (values read off plots, no errors), quantum/bell-nist-published.

## Batch 5 (20:04 to 20:20 PST)

### 20. dynamics/solar-system-quadrupole is sound, and the fork had not answered it or the wide binaries. FIXED (the fork's LEDGER wrote its expectation first, then answered: quadrupole 2.83e-26, FAIL; wide-binary boost 1.31 to 1.33, FAIL)

The eval (th-gravity, counted) is how a null should be built: the target is the measured value with its
published error, Q2 = (3 +- 3)e-27 s^-2 (arXiv:1510.01369, Eq. 13 on p.7; the caption of Table 2 cross-checks
it; both read by me). Zero is one standard deviation away. It is one number, quoted second-hand and fitted
inside a general-relativistic ephemeris, and the eval says all three.

asymmetric-tensor-fork has no result on it and abstains on galaxies/wide-binaries. The fork's own contribution
is the law those two evals test: theories/asymmetric-tensor-fork/modules/medium.py line 17,
g = g_N / (1 - exp(-sqrt(g_N/a0))), "the local law". The row mond uses the same function and answers both:
Q2 = 2.8e-26 (8.4 sigma, FAIL) and a boost of 1.31 to 1.33 for wide binaries (FAIL against 0.992 +- 0.021).
Read as a field law of the total Newtonian field, the fork gets those numbers. Read as a law of each body's
own field, it has no quadrupole and a boost of 1.8 at g_N = 10^-10.15 m/s^2, which fails both analyses of the
wide binaries. Under neither reading does it pass the binaries. The fork is not out of scope on these evals.

### Read in this batch, not counted, fine

cosmology/cosmological-constant-magnitude (written for the causal-set estimate, and says so),
cosmology/tolman-surface-brightness (a record of a dispute; one paper from each camp, neither corrected for
evolution).

### A small overlap

nuclear/gamma-lines, case Na-24 line 1 (1368.625 keV), is the first 2+ level of 24Mg, which is a case of
nuclear/excitation-energies. One of 59 cases; nobody answers gamma-lines.

## Batch 6 (20:18 to 20:30 PST)

### 21. thermal/hist-latent-heat-steam was counted on a choice its error model leaves out. FIXED (not counted when committed)

eval.yaml, theory_laden, second item: the book does not say in which calorie Regnault's 536 is given; with
Joule's other printed value (422e5 erg in place of 419e5) "the predicted slope rises by 0.7 per cent, which is
2.6 times the error used here". From the case itself: predicted 2245840/(373 x 1.6532) = 3642 Pa/K against
3627.8 +- 10.1, 1.4 sigma, PASS; with 422e5, 3668, 4.0 sigma, FAIL. Its two neighbours
(hist-mechanical-equivalent, hist-steam-specific-heat) have the same kind of error (rounding steps of printed
digits) and are not counted. It would have been the thermal pack's second counted eval of the three a pack
needs.

### 22. mechanics/hist-jupiter-oblateness makes mechanics a counted pack. Counted; the three notes are now in its README (interior postulated, both satellite distances, both of Newton's figures)

A proper red commit (f1d99b5). Pound's four nights of 1719 (0.0836, 0.0701, 0.0793, 0.0682; recomputed by me
from the typed diameters) give 0.0753 +- 0.0059 with the input error. (1) The data accept any ratio of
flattening to m = 0.1116 between 0.52 and 0.83 at three sigma, and theories may say anything from 0.50 to
1.25; the status quo's 0.76 is a polytrope of index 1 "for a cold planet of hydrogen and helium", which the
question does not state. That interior is postulated, and the cell is rightly "selected". (2) The known bias
(satellite distances in radii of an enlarged disc) is larger than the error and moves the status quo from
1.6 sigma above to 1.3 below; no verdict flips. (3) Newton's printed figure is 0.097 (3.7 sigma); the uniform
formula with this eval's inputs gives 0.140 (10.9 sigma). The README should print both.
All three counted mechanics evals are "selected" for the status quo: N = 0 (+3).

### Counted, read, fine

- lorentz/vacuum-dispersion-lhaaso (th-qg): the published best fit with its 95 % interval (Table I, p.6,
  columns read by me; the build's check against the printed limit on the energy scale holds); another burst
  and instrument than vacuum-dispersion-grb and sharper. For the 27 rows that answer zero it repeats their
  cell on the older eval.
- dynamics/solar-system-perihelion-residuals (th-gravity, red commit 99a181e): the six INPOP supplementary
  advances with their fitted central values from Table II of arXiv:1702.04358, in place of the same
  half-widths centred on zero. This is the repair of finding 17 done properly. The half-widths are intervals
  of a degraded fit read as standard deviations, and the eval says so.

## Batch 7 (20:30 to 20:40 PST)

### 23. The thermal pack reached three counted evals by asking one relation twice. FIXED (332592a: hist-ion-diffusion-charge shown, not counted; thermal stays a preview with two counted evals)

thermal/hist-ion-diffusion-charge (pk-eras2, counted) is the third counted thermal eval, so the pack enters
the means. Its data are sound: the twenty quotients of Thomson's p.77 (read by me on the page image, 20 of 20,
with NE = 1.22e10 and the printed mean 1.24e10), four gases as the replicates, 6.3 %. But it asks the relation
of thermal/hist-brownian-charge-per-mol (drift over diffusion equals charge over kT), as its own eval.yaml
says, and in both the status quo's answer is the single input returned unchanged (chi-squared 0.12 and 0.001).
All three counted thermal evals are "selected" for the status quo and no other row answers them. A pack made
of "Planck's constants give e" and one relation asked twice would weigh in every mean over packs like
cosmology or dynamics. Proposed: count one of the two, show the other, and let the pack stay a preview until
it has three counted evals that ask three different things; or write the opposite rule down on the page.

### Counted, read, fine

- thermal/hist-brownian-charge-per-mol: nine drops with the book's weights; any row that returns its input
  passes, which the README should say as electromagnetism/hist-light-speed-from-units does.
- quantum/millikan-charge-quantization: thirteen charges of one drop against the unit from captures; the
  choice of scale (mean square against its root) is declared and the continuous-charge row fails on both.
  One drop, chosen by Millikan, and the README says so.
- Both have red commits separate from the green ones.

### Not counted, read, fine

quantum/hom-quantum-dot, quantum/bell-innsbruck-raw (the rule for which run has which setting was rewritten
after a first look, and the README says so), mechanics/hist-pendulum-collisions, mechanics/pipe-friction-oregon,
thermal/hist-mechanical-equivalent, thermal/hist-steam-specific-heat.

## Batch 8 (20:40 to 21:00 PST): re-reading the corrections

- All 30 data/*/check_typed_numbers.py pass (20:48; about 1,250 strings).
- Thomson 1906, p.77 (PDF p.87), Tables I and II: 20 of 20 values, NE = 1.22e10 and the printed mean, read on
  the page image.
- quantum/millikan-charge-quantization gained a second case after the first run (3ebc413), because the noise
  row had passed the single case by a blind draw. It was added by the same rule, the first case was not
  touched, and the README says what was added and why. No verdict changed.
- particle/colour-factors is now two cases (the three analyses that ask the same two ratios are combined).
- Status quo on the new evals at 20:50 (review/new_evals_by_pack.py):

| pack | counted: PASS of answered | shown, not counted: PASS of answered | non-passes among the shown |
|---|---|---|---|
| quantum | 9 of 9 | 9 of 13 | bell-nist-raw, double-slit-electrons, photon-attenuation, zeeman-lande-g |
| electromagnetism | 6 of 6 | 2 of 3 | kaufmann-1906 |
| mechanics | 3 of 3 | 2 of 5 | boys-1895, newtonian-constant, pipe-friction-oregon |
| thermal (preview) | 2 of 2 | 3 of 4 | hist-mechanical-equivalent (tension) |
| particle | 4 of 5 (three-jet-rate-running in tension) | 4 of 4 | |
| dynamics | 2 of 2 | 1 of 1 | |
| cosmology, lorentz, nuclear | 1 of 1 each | 0 of 1 (tolman-surface-brightness) | |
| atomic | 0 of 1 (xray-k-lines fails) | 1 of 3 | muonic-lamb-shift, proton-radius |
| devices (preview) | none counted | 3 of 4 | hist-coupled-circuit-wavelengths |
| galaxies, gravity, matter | none counted that it answers | 2 of 3 | wide-binaries |

  Counted: 29 PASS, 1 TENSION, 1 FAIL of 31 answered. Shown: 27 PASS and 14 not, of 41 answered. The sorting
  of finding 5 is still there, and the page now prints the selected part of every count.

## Addendum 1 (21:21 to 21:30 PST): two late evals

### 24. atomic/sodium-series-terms: the question hands over most of the answer. FIXED (shown, not counted; replaced by atomic/sodium-valence-levels, d606935)

pk-atomic2, red commit 4535df8, counted, selected_for empty. Each of 33 cases gives the measured binding
energies of the two lower members of a series of sodium and asks for the next. I scored three recipes with
the harness's own scoring before any row answered (review/r3e_ritz.py):

| recipe | closeness | bits matched of 602 | strict verdict |
|---|---|---|---|
| Ritz 1903: quantum defect linear in energy through the two given members | 94 % | 566 | FAIL (chi-squared/dof 1760; 24 of 33 cases within 2 sigma; 5s is 229 sigma off, 5p 50, 6s 18) |
| Rydberg 1890: constant defect from one neighbour | 77 % | 465 | FAIL |
| a bare charge +1, no defect | 33 % | 198 | FAIL |

On the closeness scale the eval pays about 570 bits in the atomic pack to any row that types a
nineteenth-century extrapolation rule, where the other atomic evals pay nothing to a row that does not
compute quantum electrodynamics. Both rows with a conflict of interest could reach it in ten lines. The
builder's own eval.yaml adds that the ionization limit, and possibly smoothed levels of the compilation, may
rest on the same series formula, and that the target of one case is an input of the next two.
Proposed: shown, not counted; or, if counted, every answer through the given energies "selected" and
"postulated", and its closeness marked on the page.

### Counted, read, sound: nuclear/alpha-decay-half-lives

pk-nuclear2, red commit 5855a4c. 133 even-even alpha emitters read by script from the IAEA table; published
errors; the selection rules are stated with the number each drops; a second extraction as a cross-check;
30 % held out; a band verdict with every row expected to FAIL strictly. The decay energy is an input and the
prior is 40 decades wide, so I checked that closeness still separates (review/r3e_alpha.py, whole sample and
holdout): a constant 4 %; one fitted straight line 28 %; Gamow's integral with nothing fitted 48 % (0.65 dex
rms); four coefficients fitted on the dev split 60 % (0.33 dex on the holdout). It does. A row that fits
coefficients must show as in-sample. By the rule for era tags it is "einstein" (1928), as the eval's own note
says.

### 25. nuclear/magnetic-moments-odd-a: its closeness does not separate the textbook model from a constant. FIXED (shown, not counted; the table is in its README)

pk-nuclear2, red commit f23cef9, counted, 549 cases, strict verdict expected to FAIL for every row, so that
closeness is all the eval contributes. Scored by me before any row answered (review/r3e_schmidt.py):

| answer | closeness | bits of 5538 | rms miss, nuclear magnetons |
|---|---|---|---|
| zero for every nucleus | 14.8 % | 818 | 2.46 |
| +1 for an odd proton, -0.5 for an odd neutron (two made-up numbers) | 18.5 % | 1024 | 1.99 |
| Schmidt lines with the free-nucleon g factors (the status quo's intended answer) | 18.8 % | 1039 | 1.68 |
| nucleons without anomalous moments (g_s = 2 and 0) | 24.0 % | 1329 | 1.16 |
| Schmidt with the spin g factors times 0.7 (one chosen number) | 28.4 % | 1570 | 1.29 |

eval.yaml says closeness ranks a miss of 1 as near and "a nucleon without an anomalous moment" as far, and the
README that the eval separates three kinds of row. It does not: the single-particle answer is level with two
made-up constants, barely above zero, and below the picture the README says the data refute. The data
handling itself is fine (read by script, firm spins only, published errors, evaluated values and unmeasured
signs declared). Proposed before any theory runs: the table in the README in place of the expected ranking;
shown and not counted until a row exists that the eval can rank, or the zero-answer baseline printed beside
every closeness on it.

## Addendum 2 (21:26 PST): the trivial answers on every counted eval

Asked for by the lead after finding 25. For each of the 88 counted evals that load at d606935: the verdict and
closeness of answering zero, of answering the centre of the declared prior (the geometric mean for a
logarithmic prior), and of handing back each numeric input whose shape fits the output (the best one is
shown). The status quo's column is from results/status-quo as the full run had left it at 21:27. Script:
review/r3e_trivial_answers.py.

### 26. A trivial answer is a firm pass on 18 counted evals. FIXED in the harness (27d2af8, c835af8: a firm pass by a constant that nothing probed is counted apart for every row, 'counts_as: constant'; a fixture that answers zero to everything is on the board)

- **A. Zero passes and the eval has a null handle** (6): dynamics/llr-nordtvedt,
  electromagnetism/charge-neutrality, lorentz/electron-isotropy, lorentz/free-fall-universality,
  lorentz/light-speed-isotropy, quantum/quantum-hall-universality. Fine as designed: a row that asserts the
  zero without responding to the handle is flagged and set apart.
- **B. A constant passes and there is no handle** (9): dynamics/g-dot, dynamics/gw170817-speed,
  dynamics/solar-system-perihelion-residuals, dynamics/solar-system-quadrupole, lorentz/vacuum-dispersion-grb,
  lorentz/vacuum-dispersion-lhaaso, lorentz/gw-polarization (categorical), quantum/millikan-charge-quantization,
  galaxies/slacs-light-vs-matter (the constant 1, the centre of its prior). The only flag such a row gets is
  "insensitive", which the harness treats as neutral. On the board of 21:18, rows that pass, and how many of
  them are "insensitive": g-dot 17 and 14, gw170817-speed 22 and 16, vacuum-dispersion-grb 23 and 22,
  vacuum-dispersion-lhaaso 23 and 22, perihelion-residuals 21 and 11, quadrupole 7 and 5, slacs 10 and 0.
  These are 4 of the 7 counted dynamics evals and 3 of the 7 counted lorentz evals. A pass there says "this
  row predicts no effect". The evals should stay counted, because a row that predicts an effect fails them;
  but a pass by the constant answer should be printed apart from firm passes, as "selected" is.
- **C. The centre of the prior passes for another reason** (1): electromagnetism/fizeau-drag. x = 0.5 passes,
  because the three series share one common error and are scored as three degrees of freedom; answers from
  about 0.37 to 0.50 pass.
- **D. An input handed back passes** (2, both declared): electromagnetism/hist-light-speed-from-units,
  thermal/hist-brownian-charge-per-mol.

No pass, but more than half the status quo's closeness: cosmology/supernova-time-dilation (centre, 63 %
against 94), electromagnetism/barnett (the centre of its prior is the spin value 2: TENSION, 65 % against 90),
galaxies/sparc-rotation-curves (the disk's speed handed back, 56 % against 87), gravity/black-hole-shadows
(zero 54 %, the gravitational radius handed back 57 %, against 100), particle/lepton-pairs-above-z (centre,
52 % against 94), particle/r-ratio-continuum (centre, 57 % against 98), particle/three-jet-rate-running (the
reference rate handed back, 74 % against 92), quantum/stern-gerlach (centre, 51 % against 100). Where the
status quo declines: matter/triboelectric-series (zero, 56 %), electromagnetism/faraday-rotation (centre,
39 %), particle/gauge-coupling-unification (centre, 35 %). Closeness is generous on these; the page should
print the best trivial closeness beside a row's.

### The table

| counted eval | status quo | zero | centre of the prior | best input handed back |
|---|---|---|---|---|
| atomic/fine-structure-constant | – | FAIL -7 % | FAIL 7 % | – |
| atomic/helium-ionization | FAIL 86 % | FAIL -8 % | FAIL 1 % | FAIL 0 % [nuclear_mass_u] |
| atomic/heliumlike-term-values | FAIL 74 % | FAIL -13 % | FAIL -1 % | FAIL 12 % [nuclear_charge] |
| atomic/hydrogen-levels | FAIL 87 % | FAIL -7 % | FAIL 1 % | FAIL -7 % [j] |
| atomic/proton-electron-mass-ratio | – | FAIL -7 % | FAIL 6 % | – |
| atomic/sodium-valence-levels | – | FAIL -12 % | FAIL 8 % | FAIL 7 % [j] |
| atomic/xray-k-lines | FAIL 53 % | FAIL -16 % | FAIL 6 % | FAIL -1 % [nuclear_charge] |
| cosmology/cmb-temperature | PASS 99 % | FAIL 18 % | FAIL -8 % | FAIL 23 % [z] |
| cosmology/cosmic-chronometers | PASS 99 % | FAIL 8 % | FAIL -7 % | FAIL 8 % [z] |
| cosmology/des-dovekie-nodes | PASS 98 % | FAIL 19 % | FAIL 19 % | FAIL 22 % [z_cmb] |
| cosmology/desi-dr2-bao | PASS 97 % | FAIL 36 % | FAIL 36 % | FAIL 29 % [z_eff] |
| cosmology/pantheonplus-nodes | PASS 95 % | FAIL 6 % | FAIL 6 % | FAIL 9 % [z_cmb] |
| cosmology/planck2018-acoustic-scale | PASS 100 % | FAIL -21 % | FAIL 38 % | FAIL -19 % [omega_b_h2] |
| cosmology/planck2018-primordial | PASS 100 % | FAIL 23 % | FAIL 30 % | FAIL 24 % [pivot_k_per_mpc] |
| cosmology/shoes-distance-ladder | TENSION 72 % | FAIL -36 % | FAIL 24 % | FAIL -36 % [z_cmb] |
| cosmology/supernova-time-dilation | PASS 94 % | FAIL -48 % | FAIL 63 % | FAIL -27 % [z] |
| dynamics/binary-pulsar-orbital-decay | PASS 99 % | FAIL 9 % | FAIL 9 % | FAIL -19 % [eccentricity] |
| dynamics/double-pulsar-post-keplerian | PASS 100 % | FAIL 19 % | FAIL 19 % | FAIL -10 % [projected_semi_major_axis_s, same unit] |
| dynamics/g-dot | PASS 100 % | PASS 100 % | PASS 100 % | FAIL -22 % [hubble_constant_km_s_mpc] |
| dynamics/gw170817-speed | PASS 100 % | PASS 100 % | PASS 100 % | FAIL -5 % [distance_mpc] |
| dynamics/llr-nordtvedt | PASS 100 % | PASS 100 % | PASS 100 % | FAIL -13 % [self_energy_fraction_difference, same unit] |
| dynamics/solar-system-perihelion-residuals | PASS 100 % | PASS 100 % | PASS 100 % | FAIL -19 % [gm_m3_s2, same unit] |
| dynamics/solar-system-quadrupole | PASS 100 % | PASS 100 % | PASS 100 % | FAIL -35 % [external_acceleration_m_s2, same unit] |
| electromagnetism/barnett | PASS 90 % | FAIL -44 % | TENSION 65 % | FAIL -98 % [magnetic_element_atomic_number] |
| electromagnetism/charge-neutrality | PASS 100 % | PASS 100 % | PASS 100 % | FAIL -22 % [electrons] |
| electromagnetism/faraday-rotation | – | FAIL -36 % | FAIL 39 % | FAIL -36 % [wavelength_m, same unit] |
| electromagnetism/fizeau-drag | PASS 100 % | FAIL -5 % | PASS 60 % | FAIL -5 % [wavelength_m] |
| electromagnetism/hist-cathode-ray-rigidity | PASS 100 % | FAIL -30 % | FAIL 28 % | FAIL -71 % [energy_per_charge_erg_per_emu] |
| electromagnetism/hist-light-speed-from-units | PASS 95 % | FAIL -38 % | FAIL 13 % | PASS 95 % [units_ratio_m_s, same unit] |
| electromagnetism/sagnac-earth-rotation | PASS 96 % | FAIL -4 % | FAIL -4 % | FAIL -4 % [latitude_rad] |
| galaxies/kids-lensing-rar | FAIL 90 % | FAIL -71 % | FAIL 13 % | FAIL -1 % [g_bar_m_s2, same unit] |
| galaxies/slacs-light-vs-matter | PASS 100 % | FAIL -80 % | PASS 100 % | FAIL -17 % [redshift_lens] |
| galaxies/sparc-rotation-curves | TENSION 87 % | FAIL -66 % | FAIL 6 % | FAIL 56 % [v_disk_kms, same unit] |
| gravity/black-hole-shadows | PASS 100 % | FAIL 54 % | FAIL -10 % | FAIL 57 % [theta_g_uas, same unit] |
| gravity/cassini-shapiro-delay | PASS 100 % | FAIL 6 % | FAIL 6 % | FAIL -14 % [emitter_distance_m] |
| gravity/gravitational-redshift | PASS 100 % | FAIL -16 % | FAIL 10 % | FAIL -16 % [gm_m3_s2] |
| gravity/gyroscope-precession | PASS 100 % | FAIL -16 % | FAIL 6 % | FAIL -26 % [orbit_radius_m] |
| gravity/mercury-perihelion | PASS 100 % | FAIL -1 % | FAIL -1 % | FAIL -1 % [eccentricity] |
| gravity/solar-light-deflection | PASS 100 % | FAIL -16 % | FAIL 1 % | FAIL -3 % [elongation_deg] |
| lorentz/electron-isotropy | PASS 100 % | PASS 100 % | PASS 100 % | FAIL -6 % [lab_speed_kms] |
| lorentz/free-fall-universality | PASS 100 % | PASS 100 % | PASS 100 % | FAIL -9 % [binding_energy_weight_ratio] |
| lorentz/gw-polarization | PASS 100 % | PASS 100 % | FAIL 1 % | – |
| lorentz/light-speed-isotropy | PASS 100 % | PASS 100 % | PASS 100 % | FAIL -8 % [lab_speed_kms] |
| lorentz/time-dilation-ives-stilwell | PASS 100 % | FAIL -10 % | FAIL 5 % | FAIL -9 % [rest_frequency_parallel_mhz, same unit] |
| lorentz/vacuum-dispersion-grb | PASS 100 % | PASS 100 % | PASS 100 % | FAIL 16 % [redshift] |
| lorentz/vacuum-dispersion-lhaaso | PASS 100 % | PASS 100 % | PASS 100 % | FAIL -30 % [redshift] |
| matter/triboelectric-polymers (preview pack) | – | FAIL 12 % | FAIL 12 % | FAIL 12 % [relative_humidity_percent] |
| matter/triboelectric-series (preview pack) | – | FAIL 56 % | FAIL 56 % | FAIL 57 % [relative_humidity_percent] |
| mechanics/hist-jupiter-oblateness | PASS 85 % | FAIL -58 % | FAIL 15 % | FAIL -51 % [satellite_orbit_radius_in_planet_radii] |
| mechanics/hist-kepler-third-law | PASS 100 % | FAIL 30 % | FAIL 30 % | FAIL 42 % [periods_days] |
| mechanics/hist-moon-test | PASS 100 % | FAIL -38 % | FAIL 41 % | FAIL 14 % [orbit_radius_in_body_radii] |
| nuclear/alpha-decay-half-lives | FAIL 34 % | FAIL 15 % | FAIL 4 % | FAIL 8 % [Q_alpha_MeV] |
| nuclear/ame2020-binding-energies | FAIL 60 % | FAIL -6 % | FAIL 5 % | FAIL -5 % [N] |
| nuclear/charge-radii | FAIL 82 % | FAIL -16 % | FAIL 27 % | FAIL -29 % [Z] |
| nuclear/excitation-energies | – | FAIL -17 % | FAIL 10 % | FAIL 8 % [J] |
| nuclear/gamma-lines | – | FAIL -14 % | FAIL 4 % | FAIL 2 % [N] |
| nuclear/gamma-spectrum-features | PASS 100 % | FAIL -19 % | FAIL 5 % | FAIL -18 % [detector_Z] |
| nuclear/light-nuclei-binding | – | FAIL -4 % | FAIL 4 % | FAIL -2 % [N] |
| nuclear/np-total-cross-section | PARTIAL 47 % | FAIL -28 % | FAIL 13 % | FAIL -1 % [t_lab_mev] |
| particle/alpha-s-running | PASS 99 % | FAIL -32 % | FAIL -4 % | FAIL -13 % [scale_gev] |
| particle/colour-factors | PASS 100 % | FAIL 6 % | FAIL 10 % | FAIL 10 % [quark_colours] |
| particle/electron-anomaly | PASS 96 % | FAIL -8 % | FAIL 13 % | – |
| particle/exotic-hadrons | – | FAIL -21 % | FAIL 18 % | FAIL -21 % [charge] |
| particle/gauge-coupling-unification | – | FAIL -36 % | FAIL 35 % | FAIL 5 % [sin2_theta_w_mz, same unit] |
| particle/hadron-mass-relations | FAIL 52 % | FAIL -18 % | FAIL 17 % | FAIL -16 % [baryon_number] |
| particle/higgs-mass | – | FAIL -22 % | FAIL 27 % | – |
| particle/lepton-pairs-above-z | PASS 94 % | FAIL -39 % | FAIL 52 % | FAIL 32 % [min_sprime_over_s] |
| particle/leptonic-decay-rates | PASS 98 % | FAIL -15 % | FAIL 0 % | FAIL -7 % [parent_mass_mev] |
| particle/muon-anomaly | PASS 94 % | FAIL -10 % | FAIL 17 % | FAIL -9 % [lepton_mass_mev] |
| particle/neutrino-oscillations | – | FAIL -8 % | FAIL 12 % | FAIL -22 % [flavours] |
| particle/r-ratio-continuum | PASS 98 % | FAIL -56 % | FAIL 57 % | FAIL 5 % [sqrt_s_gev] |
| particle/tau-mass | – | FAIL -16 % | FAIL 8 % | FAIL 0 % [electron_mass_mev] |
| particle/tau-polarisation | PASS 92 % | FAIL 45 % | FAIL 45 % | FAIL 4 % [cos_theta_hi] |
| particle/three-jet-rate-running | TENSION 92 % | FAIL -1 % | FAIL 7 % | FAIL 74 % [r3_ref] |
| particle/top-mass | – | FAIL -25 % | FAIL 17 % | – |
| particle/total-cross-section-pp | PASS 98 % | FAIL -37 % | FAIL 31 % | FAIL 4 % [sqrt_s_gev] |
| particle/w-mass | PASS 89 % | FAIL -18 % | FAIL 22 % | – |
| quantum/bell-chsh | PASS 92 % | FAIL -46 % | FAIL 45 % | FAIL -22 % [readout_fidelity_a] |
| quantum/bell-human-choices | PASS 100 % | FAIL -31 % | FAIL 10 % | FAIL -18 % [readout_fidelity_a] |
| quantum/franck-hertz | PASS 100 % | FAIL -41 % | FAIL 26 % | FAIL -41 % [resonance_wavelength_m] |
| quantum/ghz-mermin | PASS 89 % | FAIL -21 % | FAIL 12 % | FAIL -28 % [correlation_xxyy] |
| quantum/millikan-charge-quantization | PASS 100 % | PASS 100 % | FAIL -8 % | FAIL -26 % [largest_quotient] |
| quantum/photoelectric-h | PASS 100 % | FAIL -37 % | FAIL 46 % | FAIL 46 % [irradiance_w_m2] |
| quantum/quantum-hall-universality | PASS 100 % | PASS 100 % | PASS 100 % | FAIL -20 % [plateau_index_a] |
| quantum/quantum-hall | PASS 100 % | FAIL -9 % | FAIL 2 % | FAIL -7 % [plateau_index] |
| quantum/stern-gerlach | PASS 100 % | FAIL -30 % | FAIL 51 % | FAIL 27 % [spin_s] |
| thermal/hist-brownian-charge-per-mol (preview pack) | PASS 100 % | FAIL -37 % | TENSION 70 % | PASS 100 % [electrolysis_charge_per_mol_esu, same unit] |
| thermal/radiation-constants-to-electron-charge (preview pack) | PASS 100 % | FAIL -34 % | FAIL 3 % | FAIL -34 % [faraday_constant_emu_mol] |


### Counted, read, sound: atomic/sodium-valence-levels (21:28)

pk-atomic2, red commit d606935. The repair of finding 24: 46 levels asked from the atom alone, no neighbour
given; the NIST file is counted once, here. Trivial answers scored before any row (review/r3e_sodium_valence.py):
the centre of the prior 8 %; hydrogen with sodium's labels 30 % (283 of 930 bits); Rydberg with three
remembered quantum defects 58 %. So the eval ranks. A row with hydrogen levels gets the 30 % for nothing, and a
row that types quantum defects is fitting three numbers to this eval.

### Not counted, read, fine: atomic/sodium-fine-structure (21:39)

Thirteen doublet splittings of sodium, differences of levels that sodium-valence-levels counts; a view. The
first answers to sodium-valence-levels (092567f) put the status quo's central-field calculation at 34 %, the
bare charge at 30 % and a frozen-core Hartree-Fock library at 44 %: the eval ranks, and the status quo is
barely above the trivial answer there, which its README says.

## Addendum 3 (22:06 PST): spot check of the final board

Board: scoreboard/scoreboard.json generated 06:04 UTC at commit 953f4bb, 84 counted evals. Twelve cells of
tonight's evals compared with the READMEs of their evals; verdict, sigma and flags agree in all twelve.

| cell | on the board | in the README or ledger |
|---|---|---|
| status-quo, nuclear/alpha-decay-half-lives | FAIL, closeness 33.8 %, approximate, selected | first run: 34 %, FAIL |
| status-quo, atomic/sodium-valence-levels | FAIL, 34.1 % (complete-screening 30.4 %, lib-pyscf 43.9 %) | 34.1, 30.4, 44 |
| status-quo, quantum/millikan-charge-quantization | PASS, 0.18 sigma, known beforehand | 0.2 sigma |
| status-quo, mechanics/hist-jupiter-oblateness | PASS, 1.53 sigma, known beforehand | 1.5 sigma |
| newton, mechanics/hist-jupiter-oblateness | TENSION, 3.24 sigma, marginal | 3.2 sigma |
| local-hidden-variables, quantum/bell-chsh | FAIL, 29.8 sigma | 30 sigma |
| asymmetric-tensor-fork, dynamics/solar-system-quadrupole | FAIL, 8.43 sigma, borrows mond, not its own | ledger: about 8.4, expected FAIL |
| status-quo, electromagnetism/sagnac-earth-rotation | PASS, 1.30 sigma, known beforehand | 1.3 sigma, "could not have failed" |
| status-quo, quantum/ghz-mermin | PASS, 1.96 sigma, known beforehand | 2.0 sigma with the added term |
| fluid4d, cosmology/supernova-time-dilation | PASS, counted as borrowed, selected, identical to the status quo | 1 + z, the status quo's statement |
| status-quo, dynamics/solar-system-perihelion-residuals | PASS, chi-squared/dof 0.265, known beforehand | 0.27, band verdict |
| status-quo, particle/tau-polarisation | PASS, 2.23 sigma, known beforehand | 2.2 sigma pooled; 3.2 on the precise three |

The status quo's five passes counted as "constant" are dynamics/g-dot, dynamics/gw170817-speed,
galaxies/slacs-light-vs-matter, lorentz/gw-polarization and lorentz/vacuum-dispersion-grb; the fixture that
answers zero to everything passes exactly the fourteen counted evals of addendum 2 (groups A and B without
slacs-light-vs-matter, which needs the constant 1).

On the board: the status quo has 27 PASS cells on tonight's counted evals in counted packs and all 27 are
"known beforehand"; 3 FAIL (xray-k-lines, alpha-decay-half-lives, sodium-valence-levels), 1 TENSION
(three-jet-rate-running), 3 declined. Of the 86 new evals, 48 have counts: false and 4 more are counted evals
in the two preview packs (matter, thermal). Ten of the 48 were uncounted after findings of this review; the
other 38 by their builders.

### Sentences of scoreboard/FINDINGS.md about evals that were too strong (sent 22:07)

- "every question added in this session was added by someone who knew the status quo's answer": true of
  every question it passes (27 of 27), not of atomic/xray-k-lines and atomic/sodium-valence-levels, which it
  fails, nor of the five it declines.
- "shown and not counted" for the quantum and electromagnetism passes: these are counted evals whose passes
  are set apart as known beforehand; the phrase means counts: false elsewhere on the page.
- The Bell sentence (29.8, 65.3 and 101 sigma): the numbers are the board's, but each comes almost entirely
  from an experiment with an open loophole (Innsbruck 1998, whose printed value is also the best of four runs;
  Vienna 2016; the four-photon GHZ test). On the four loophole-free cases of quantum/bell-chsh the local bound
  is 2.5, 1.3, 3.5 and 2.0 sigma low, about 4 sigma together in these Gaussian numbers.
- "52 ... shown and not counted, many of them by the reviewer's ruling": ten of them.
- "On nine counted evals a constant passes", beside "a fixture that answers zero passes 14": zero passes
  fourteen and the constant 1 one more; six of the fifteen have a handle, nine have nothing that probes the
  constant.
