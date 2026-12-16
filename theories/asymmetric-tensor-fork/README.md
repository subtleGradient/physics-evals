# asymmetric-tensor-fork

**This is Claude's fork of Binyamin's Asymmetric Metric-Tensor model. It is not the author's model and
is not endorsed by him.** The author's own statements, implemented as written and without repair, are in
[`../asymmetric-tensor/`](../asymmetric-tensor/) (frozen), with permalinks to his manuscripts at commit
[`1e07bee`](https://github.com/lilalittle/asymmetric-tensor/tree/1e07bee2e765b237301ef8e69491dc4f3957f010).
The fork asks one question: how far does the model get on this repository's evals if its failing
formulas are repaired with the smallest changes that leave it recognisably the same theory?

**Session 3 (2026-12-15).** Before the fork was run on any of the new packs (quantum, electromagnetism, mechanics,
thermal, devices) its predictions were written down and committed: [LEDGER.md](LEDGER.md). What it would take to
answer more, honestly, is in [ROADMAP.md](ROADMAP.md). The protocol that was followed, the reviewer's findings and
what was withdrawn are in [STRESS_TEST.md](STRESS_TEST.md). The results of that session are in the section
["Session 3"](#session-3-the-new-packs-predictions-first) below; the rest of this page is the session-2 text with
the corrections marked.

Departures from the manuscripts, in one list (details and costs in the table below):

- **F1** A smooth yield law in galaxies replaces the abrupt switch from Newtonian to flat. Same a0, same two limits.
- **F2** A new postulate, which is general relativity's and not the fork's: the symmetric part of the metric obeys
  Einstein's equations, of which the author's printed static line element is already the solution. Gravitational radiation is then two transverse modes; the compressional
  mode of the medium is a constraint and does not radiate. The manuscripts say the opposite about radiation.
  In session 3 the postulate is restated as four properties of the medium from which Lovelock's theorem gives
  Einstein's equations (see ["F2 as four properties"](#f2-as-four-properties-of-the-medium)); the result is still general relativity's.
- **F3** Light is refracted by the one scalar admittance only. The second, "cylindrical" index around galaxies is dropped.
- **F4** The reduced-mass factor that the author applies to helium is applied to every atom. Nothing else in the atom is changed.
- **F5** The electron anomaly α/2π is kept and given an uncertainty of the size of the next order. It still fails.
- **F6** For BAO the transverse distance is r_true, the one the manuscript's own D_V implies, not the listed r_opt.
  After this change the three BAO distances are the same functions as those of `rh-ct` and `tired-light`, and the
  fork's BAO cells equal theirs.
- ~~**An inference that fails**: the static law implies a background temperature T(z) = T0. The manuscripts do not
  say so; the fork does, and takes the failure (53σ), as `tired-light` does.~~ *Recorded in session 2 on a
  misreading.* The author's universe is not static: he adopts a coasting expansion, R_h = c·t, and maps it onto a
  static index ([CLE#L113-L133](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L113-L133)). **Changed in session 3 after seeing data**, on the reviewer's
  ruling: the cell now answers T0(1 + z), which is Tolman's and the status quo's result adopted by postulate, a twin
  of `rh-ct`'s cell, flagged `changed-after-data` and never counted as a pass of the fork's own.
- **Added by postulate in session 3, and not the fork's**: the Planck–Einstein relation (Q0), the relativity
  principle for every law of the medium (R), and with them the Maxwell–Lorentz theory (chain E). Every cell that
  goes through them is marked `same_physics_as`. The author's electron (K7: core radius ħ/mc, spin ħ/2, moment
  μ_B(1 + α/2π)) is named as a kept postulate; F5 was already using it.
- **The fork's own inferences in the new packs, all of which fail**: a local deterministic medium obeys Bell's
  inequality; K6 has no state without orbital circulation, so Stern–Gerlach shows three beams and the gyromagnetic
  factor is 4/3. The manuscripts print none of these; a FAIL there is a failure of the fork's reading (cells
  flagged `implied`), which is also how T(z) = T0 came to be wrong.
- **Kept, and failing off the board**: a0(z) = a0/(1+z). The registered test PR-002 (KMOS3D Tully–Fisher evolution,
  registered by the lead, not by the author) fails for the original and the fork inherits it.
- **Dropped**: α_s = m_e c²/E as the strong coupling; the scalar mass v/2 drawn from λ_EW = 1/8.
- **Withdrawn after the independent review** (in the history, not in the code): a level formula with Dirac's
  assignment k = j + ½ (those answers were `dirac`'s, not the fork's); a postulate that gave T(z) = T0(1 + z) from
  Tolman's relation (it needs a potential centred on us alone); a borrowed lensing routine (rewritten here).

## Session 3: the new packs, predictions first

The owner's question for this session: *what would it take for the fork to get closer and closer to 100% on all
packs without abandoning the model's core concepts and without merely importing solutions from other theories?*
The short answer, from the work below: **on the new packs the fork gained no pass that is its own.** Where its
kept postulates say something distinctive (a local deterministic medium; orbits that always circulate; one anomaly
for every lepton) it fails. Where it passes, it passes with another theory's physics, adopted by postulate and
marked. The long answer, pack by pack and with the theorems that stand in the way, is [ROADMAP.md](ROADMAP.md).

What was done, in order: predictions written and committed before any new eval was opened
([LEDGER.md](LEDGER.md)); the ledger read by an independent reviewer and amended on his findings before any run;
code written to answer by the ledger; one change after seeing data (the background temperature), made on the
reviewer's ruling and flagged; five addenda to the ledger for evals that appeared during the evening, each
written before the eval was opened (two of them after reviewers noticed that the fork was silent on tests of its
own galaxy law). The record is [STRESS_TEST.md](STRESS_TEST.md).

### What the ledger said and what came out

| subject | the ledger, before the run | outcome (run with probes) | whose physics |
|---|---|---|---|
| Bell tests (CHSH; human choices; NIST; Munich; Innsbruck raw) | a local deterministic medium obeys \|S\| ≤ 2; expected FAIL | FAIL at 29.8σ (bell-chsh), 65.3σ (human choices), 5.4σ (NIST, both reductions); TENSION 4.1σ (Munich raw, not counted); Innsbruck raw time tags: see the table below | the fork's inference from K1, against the author's stated view; the cells are identical to `local-hidden-variables` |
| GHZ, four photons | the local range and Mermin's bound; expected FAIL | FAIL at 101σ | as above |
| Leggett's inequality | the medium is inside Leggett's class; expected FAIL | TENSION at 3.2σ (not counted) | identical to `leggett-nonlocal-realism` |
| Stern–Gerlach | three beams, the outer ones at 2.0012 μ_B; expected FAIL | FAIL at 7.9σ on the final board (10.7σ when this table was first written at 19:58 PST, before the eval's error was revised at 20:19, commit 032f534; measured: two beams at one magneton) | the fork's own counting (K6 with K7) |
| Landé g-factors of mercury | right for J = L + S, S = 0 and L = 0; wrong or absent otherwise; expected FAIL | FAIL (not counted); 4 of 17 levels have no counterpart and are abstained | the fork's own counting |
| Gyromagnetic factor (Barnett) | first 2 by a borrowed assumption; amended before the run to 4/3 by the fork's own counting | FAIL at 9.0σ (the answer 1.334; steel 2.27 ± 0.27, gadolinium 2.00, FeCo 1.76 ± 0.11 as the eval prints them) | the fork's own counting |
| Muon anomaly | α/2π as for the electron; expected FAIL | FAIL (3 × 10⁴ σ) | Schwinger's term, which the author prints for the electron under the heading "lepton anomaly"; that it holds for the muon is the fork's reading (the formula has no mass in it), and the FAIL is the fork's |
| Faraday rotation | Becquerel's orbital formula; "I expect that for some substances, and then the fork FAILS there" | FAIL at 335σ (20 to 40% too high) | identical in physics to `lorentz-electron-theory` |
| Kaufmann 1906 | the Lorentz–Einstein curve; inherits whatever tension special relativity has | FAIL at 7.9σ (not counted), identical to the status quo: the 1906 data are off by a tenth | special relativity's |
| Fizeau drag | 1 − 1/n² | PASS (0.6σ) | special relativity's, adopted (postulate R) |
| Sagnac, Earth rotation | S Ω sin(latitude) | PASS (1.3σ) | the same number as special relativity and as a stationary ether |
| Speed of light from the ratio of units | the ratio is the one wave speed | PASS (1.1σ) | Maxwell's, through chain E |
| Michelson–Morley | null | PASS (not counted) | the author's asserted null |
| Compton shift | (h/mc)(1 − cos θ) through Q0 | PASS (0.1σ, not counted) | Compton's and Debye's, through Q0 |
| Electrons through two slits; molecules through a grating | wave optics with de Broglie's wavelength | TENSION 1.8σ and PASS 0.8σ (not counted), identical to the status quo | quantum theory's (de Broglie's argument, postulated) |
| Delayed choice | visibility 1 or 0, whenever the choice is made | PASS (not counted) | wave optics; the same as quantum mechanics |
| Two photons on a beam splitter (Hong–Ou–Mandel; addendum 4, written before the eval was opened) | quanta guided by a local wave leave by different ports half as often when the pulses overlap: a dip of visibility one half, the classical-wave bound; expected FAIL | FAIL at 173σ (not counted): zero-delay coincidences 0.246 of the far peaks against a measured 0.036; the one-period peak, which has no interference in it, is right (0.773 against 0.767) | the fork's inference: a local medium with waves and guided quanta cannot make two photons leave together |
| Background temperature | "the answer stays T0" | **changed after seeing data** to T0(1+z): PASS, flagged, not counted as the fork's | Tolman's; a twin of `rh-ct` and the status quo |
| Quantized Hall resistance | first h/(i e²); withdrawn before the run (no exclusion principle) | out of scope | — |
| Circuits, cyclotron, cathode rays, Kepler, the Moon test, Cavendish, the photoelectric slope, Franck–Hertz | chain E, K2 and Q0 would give the textbook answers | **declined**: nothing of the model is tested; the cells would be another theory's, typed in | — |
| **The yield law near home**: the quadrupole the Galaxy's field induces in the Sun's; the attraction inside wide binaries (addendum 2 to the ledger, written before either eval was opened, after the reviewers pointed out that the fork was silent on the two nearby tests of its own law) | F1 is a local law of the medium, so it acts on the total field in divergence form: MOND's calculation with the fork's a0; expected FAIL on both | **FAIL at 8.4σ**: Q2 = 2.83 × 10⁻²⁶ s⁻² against the (3 ± 3) × 10⁻²⁷ of nine years of Cassini tracking (counted). **FAIL** on the wide binaries (not counted): a boost of 1.33, against 0.99 ± 0.02 in one analysis (16σ) and 1.43 ± 0.06 in the other (2σ), as the eval prints them | MOND's law, borrowed library, `same_law_as: [mond]`; the fork's part is a0 = c²/(2πK), which moves the numbers by 0.3%. `mond` fails both in the same way |
| Graviton mass; the inverse-square law at short range | zero; no Yukawa term (K1, K2) | PASS, PASS (not counted) | identical to general relativity's |
| Supernova time dilation | stretch exponent 1 (the author's own clock-rate statement) | PASS (0.2σ; 35 spectral ages and the DES light-curve widths) | the author's printed statement (CLE#L525–L527); the same as any expanding universe, and unlike tired light; identical to the status quo's cell |
| Tolman's surface-brightness test (addendum 3, written before the eval was opened) | with the fork's two distances (r_true for sizes, F6; r_opt for candles) the exponent is above 4: 4.2 to 4.7 | FAIL (not counted): exponents 4.33 to 4.66 against the eight ultraviolet pairs and 4.30 against the cluster ellipticals; χ²/dof 709, where the status quo's exact 4 has 498 and also fails (neither analysis is corrected for the evolution of galaxies, and the eval is a record of a dispute) | **the fork's own departure from the status quo, and it does worse**: the two-distance geometry breaks Etherington's reciprocity. The author's printed D_M = r_opt would give exactly 4 |
| The magnitude of the cosmological constant (addendum to the ledger, written before the eval was opened) | the fork's coasting law has no cosmological term: zero; expected FAIL | **out of scope** (the zero was withdrawn on the reviewer's finding L9: a law that does not accelerate has no density of empty space to report, and a FAIL of my own making is not the author's) | — . **A collaborator's manuscript prints Λ = 2/R_h0², that is Ω_Λ = 2/3** (C#L4515–L4530): 5.69 × 10⁻²⁷ kg/m³ with the eval's H0 against the target 5.84 × 10⁻²⁷ (Ω_Λ = 0.6847 as the eval prints it, with its 2.7% error: about 1σ). His row is frozen and does not answer evals added after session 1; the fork does not use the number (an expansion with that term accelerates, and the fork's distances are K5's) and no cell scores it. |

Nothing in the ledger was a prediction that differs from the status quo and that I expected to pass, and nothing
in the outcome is one. The one new prediction that differs from the status quo and is the fork's own (the
surface-brightness exponent above 4) does worse than the status quo on both published analyses.

### The count, split by whose physics

Counted evals only, from the final board: generated 2026-12-16T06:14:34+0000, commit 4903aae; 165 evals, 84 counted (`scoreboard/scoreboard.json`). The
set of counted evals was changed by other contributors during the session: at the run of 20:49 PST the board had
86 counted evals and the fork 43 out of scope; the other rows of the table were the same then.

| | count |
|---|---|
| counted evals on the board | 84 |
| answered by the fork | 43 |
| PASS (strict) | 29 |
| … of which borrowed code (from `status-quo`: the binary pulsars, the Nordtvedt null, the constancy of G, frame dragging, the trapped-ion response) | 6 |
| … of which own code but identical to, or declared the same physics or law as, another row (status quo, general relativity, MOND, rh-ct) | 22 |
| … of which own code and not another row's | 1: the distance ladder, and K was fitted by the author to those supernovae (in-sample) |
| firm passes, as the board counts them | 27 = 26 not its own (the board's word: borrowed) + 1 own and fitted (the distance ladder; the board's N is 1). The other two strict passes are marginal and are not firm: `galaxies/kids-lensing-rar` and `galaxies/sparc-rotation-curves` |
| TENSION | 1 |
| FAIL | 13 |
| out of scope | 41 |

Counted cells that are new in session 3, by whose physics:

| new counted cell | verdict | whose |
|---|---|---|
| electromagnetism/fizeau-drag | PASS | special relativity's, adopted |
| electromagnetism/sagnac-earth-rotation | PASS | special relativity's and a stationary ether's |
| electromagnetism/hist-light-speed-from-units | PASS | Maxwell's, through chain E |
| cosmology/cmb-temperature | PASS, changed after seeing data (was FAIL 53σ) | Tolman's; not counted as a pass that could have failed |
| cosmology/supernova-time-dilation | PASS | the author's printed clock-rate statement; identical to the status quo's cell |
| lorentz/vacuum-dispersion-lhaaso, dynamics/solar-system-perihelion-residuals | PASS, PASS | answered by observables the fork already had (no dispersion, K1; the direction-averaged excess of F1); identical to the status quo's cells |
| dynamics/solar-system-quadrupole | FAIL, 8.4σ | MOND's law with the fork's a0 (borrowed library) |
| quantum/bell-chsh, quantum/bell-human-choices, quantum/ghz-mermin | FAIL | the fork's inference from K1 (a local medium) |
| quantum/stern-gerlach, electromagnetism/barnett | FAIL | the fork's own counting (K6 with K7) |
| electromagnetism/faraday-rotation | FAIL | classical electron theory's, through K6's orbits |
| particle/muon-anomaly | FAIL | the author's asserted α/2π |

So the session added six passes that are other theories' physics (one of them the author's own printed
statement, which equals the expanding universe's), one pass that was moved after the data were known, and eight
failures. None of the passes is the fork's own.

**Galaxies, and the same law near home.** The three counted galaxy passes are MOND's law (`same_law_as: [mond]`
since this session). What they test of the author's model is one thing, the tie a0 = c²/(2π R_h0) with its
1/(1+z) at the lenses: it passes on SPARC in-sample, passes marginally on the counted KiDS lensing relation, and
fails on the two uncounted reductions of the same lenses by Mistele et al. as scored. **The law that gives the
fork its galaxy passes fails the two nearby tests of the same function**: the quadrupole it induces in the solar
system is ten times the Cassini value (FAIL, 8.4σ, counted), and its boost in wide binaries, 1.33, is excluded by
one published analysis at 16σ and is 2σ below the other. Until session 3 the fork was silent on both; a reader of
its galaxy passes should read them with these two cells beside them. A sharper yield function (one that
approaches Newton faster at accelerations near a0) would lower both numbers and is allowed by the eval's own
note; F1's function was chosen in session 2 for the galaxies, and I have not changed it after seeing these two
results. The board's column "closeness the row adds" reads
0% for the fork, as it did before.

Code, from the run of 20:49 PST: knob bits 95, of which 51 are the fork's (unchanged from session 2: no new number was
added) and 44 are the literals of the library borrowed from `mond` for the two nearby tests of the yield law,
which the harness charges to the borrower. The final board, whose measure changed during the evening, has 102 knob
bits for the row (parameters 40.6, literals in its own source 19.9, declared charges 15, literals of borrowed
files 26.6) and a description length of 116,984 bits (own code 45,384, borrowed code 71,424, the SDK's physics
helpers included, command line 120). What was borrowed from
`status-quo` in session 2 is still borrowed (the binary pulsars, frame dragging, the gravitational nulls, the
trapped-ion response), except the equal delay of gravitational waves and light, which is now a two-line reading
of the author's K1.

**On the mean over packs the fork now stands above every other alternative row on the board (48.1% on the final
board; `superfluid-dark-matter` is next at 44.2%; above it are only the status quo, its part `lambda-cdm` at 52.7%
and fixtures), and none of that lead is its own**: it comes from general relativity's cells (adopted by F2, mostly borrowed), MOND's law (F1),
special relativity's and Maxwell's cells (adopted by R and chain E) and rh-ct's expansion law. The board's column
for what a row adds is the one to read.

### Every answered cell of the last run

Every row of this table was compared by script with the fork's cell on the final board (generated 2026-12-16T06:14:34+0000, commit 4903aae; 165 evals, 84 counted):
verdict, closeness, σ, the marginal mark and "not counted" agree for all 78 answered cells.

"identical to X" means the same χ² as row X to one part in 10⁴; such a cell is X's and is not counted as the
fork's. "implied" marks an inference of the fork that the manuscripts do not print: **a FAIL on such a cell is a
failure of the fork's reading of the model**, which is how T(z) = T0 came to be wrong in session 2. Every eval not
listed is out of scope, with the reason in [modules/out_of_scope.py](modules/out_of_scope.py).

| eval | verdict, closeness (σ) | whose | flags |
|---|---|---|---|
| atomic/helium-ionization | FAIL 42% (2e+05σ) | own code |  |
| atomic/heliumlike-ionization (not counted) | FAIL 48% (3e+04σ) | own code |  |
| atomic/hydrogen-levels | FAIL 47% (8e+08σ) | own code |  |
| atomic/hydrogenlike-ionization (not counted) | FAIL 50% (3e+06σ) | own code |  |
| cosmology/cmb-temperature | PASS 99% (0.0σ) | own code, identical to status-quo, rh-ct, general-relativity | implied, changed-after-data |
| cosmology/cosmic-chronometers | PASS 86% (0.8σ) | own code, the law of rh-ct |  |
| cosmology/des-dovekie-nodes | TENSION m 95% (3.4σ) | own code |  |
| cosmology/des-dovekie (not counted) | PASS m 97% (0.0σ) | own code |  |
| cosmology/des-sn5yr-nodes (not counted) | TENSION 95% (3.8σ) | own code |  |
| cosmology/des-sn5yr (not counted) | PASS m 97% (0.0σ) | own code |  |
| cosmology/desi-dr1-bao (not counted) | FAIL 90% (6.9σ) | own code, identical to rh-ct, tired-light |  |
| cosmology/desi-dr2-bao | FAIL 91% (11.5σ) | own code, identical to rh-ct, tired-light |  |
| cosmology/pantheonplus-nodes | FAIL m 92% (5.3σ) | own code | in-sample |
| cosmology/pantheonplus (not counted) | PASS m 97% (0.0σ) | own code | in-sample |
| cosmology/sdss-eboss-bao (not counted) | TENSION m 91% (3.5σ) | own code, identical to rh-ct, tired-light |  |
| cosmology/shoes-distance-ladder | PASS 96% (1.2σ) | own code | in-sample |
| cosmology/supernova-time-dilation | PASS 94% (0.2σ) | own code, identical to status-quo, rh-ct, general-relativity |  |
| cosmology/tolman-surface-brightness (not counted) | FAIL -13% (83.8σ) | own code | implied |
| cosmology/union3-nodes (not counted) | TENSION m 97% (3.5σ) | own code |  |
| dynamics/binary-pulsar-orbital-decay | PASS 99% (0.7σ) | borrowed from status-quo | borrows:status-quo |
| dynamics/double-pulsar-post-keplerian | PASS 100% (0.1σ) | borrowed from status-quo | borrows:status-quo |
| dynamics/g-dot | PASS 100% (0.2σ) | borrowed from status-quo | insensitive, borrows:status-quo |
| dynamics/graviton-mass-bound (not counted) | PASS 100% (0.0σ) | own code, identical to status-quo, general-relativity | insensitive, implied |
| dynamics/gw170817-shapiro-delay (not counted) | PASS 99% (1.1σ) | own code, identical to status-quo, general-relativity | insensitive, implied |
| dynamics/gw170817-speed | PASS 100% (1.1σ) | own code, identical to status-quo, general-relativity | insensitive |
| dynamics/llr-nordtvedt | PASS 100% (1.0σ) | borrowed from status-quo | borrows:status-quo |
| dynamics/preferred-frame-gravity (not counted) | PASS 100% (0.0σ) | borrowed from status-quo | borrows:status-quo |
| dynamics/solar-system-extra-acceleration (not counted) | PASS 100% (0.0σ) | own code, identical to status-quo | insensitive |
| dynamics/solar-system-perihelion-residuals | PASS 100% (0.1σ) | own code, identical to status-quo | insensitive |
| dynamics/solar-system-quadrupole | FAIL 56% (8.4σ) | borrowed from mond | implied, borrows:mond |
| electromagnetism/barnett | FAIL 40% (9.0σ) | own code | implied |
| electromagnetism/faraday-rotation | FAIL 34% (334.9σ) | own code, same physics as lorentz-electron-theory (declared) | implied |
| electromagnetism/fizeau-drag | PASS 100% (0.6σ) | own code, identical to status-quo | implied |
| electromagnetism/hist-light-speed-from-units | PASS 95% (1.1σ) | own code, identical to status-quo | implied |
| electromagnetism/kaufmann-1906 (not counted) | FAIL 64% (7.9σ) | own code, identical to status-quo | implied |
| electromagnetism/michelson-morley (not counted) | PASS 100% (0.0σ) | own code, identical to status-quo, general-relativity | asserted-null |
| electromagnetism/sagnac-earth-rotation | PASS 96% (1.3σ) | own code, identical to status-quo | implied |
| galaxies/kids-lensing-rar | PASS m 90% (2.2σ) | own code, the law of mond |  |
| galaxies/lensing-btfr (not counted) | FAIL m 78% (4.0σ) | own code, the law of mond |  |
| galaxies/lensing-circular-velocity (not counted) | FAIL 78% (4.4σ) | own code, the law of mond |  |
| galaxies/lensing-rar-deprojected (not counted) | PASS 100% (0.1σ) | own code, the law of mond |  |
| galaxies/slacs-light-vs-matter | PASS 100% (0.2σ) | own code, identical to status-quo, mond, general-relativity |  |
| galaxies/sparc-btfr (not counted) | PASS m 90% (5.9σ) | own code, the law of mond |  |
| galaxies/sparc-outer-from-inner (not counted) | TENSION 75% (97.4σ) | own code, the law of mond | in-sample |
| galaxies/sparc-rar-binned (not counted) | PASS 100% (0.3σ) | own code, the law of mond | in-sample |
| galaxies/sparc-rotation-curves | PASS m 94% (72.5σ) | own code, identical to mond | in-sample |
| galaxies/wide-binaries (not counted) | FAIL 36% (16.0σ) | borrowed from mond | implied, borrows:mond |
| gravity/black-hole-shadows | PASS 100% (0.6σ) | own code, identical to status-quo, general-relativity | implied |
| gravity/cassini-shapiro-delay | PASS 100% (0.7σ) | own code, identical to status-quo, general-relativity | implied |
| gravity/gravitational-redshift | PASS 100% (0.3σ) | own code, identical to status-quo, general-relativity |  |
| gravity/gyroscope-precession | PASS 100% (0.0σ) | borrowed from status-quo | implied, borrows:status-quo |
| gravity/inverse-square-short-range (not counted) | PASS 100% (0.0σ) | own code, identical to status-quo, general-relativity | insensitive, implied |
| gravity/mercury-perihelion | PASS 100% (0.1σ) | own code, identical to status-quo, general-relativity | implied |
| gravity/solar-light-deflection | PASS 100% (0.8σ) | own code, identical to status-quo, general-relativity |  |
| lorentz/electron-isotropy | PASS 100% (0.0σ) | borrowed from status-quo | borrows:status-quo |
| lorentz/free-fall-universality | PASS 100% (0.1σ) | own code, identical to status-quo, general-relativity | asserted-null |
| lorentz/gw-polarization | PASS 100% (0.0σ) | own code, identical to status-quo, general-relativity |  |
| lorentz/light-speed-isotropy | PASS 100% (0.5σ) | own code, identical to status-quo, general-relativity | asserted-null |
| lorentz/time-dilation-ives-stilwell | PASS 100% (0.6σ) | own code, identical to status-quo, general-relativity |  |
| lorentz/vacuum-dispersion-grb | PASS 100% (0.4σ) | own code, identical to status-quo, general-relativity | insensitive |
| lorentz/vacuum-dispersion-lhaaso | PASS 100% (0.0σ) | own code, identical to status-quo, general-relativity | insensitive |
| particle/electron-anomaly | FAIL 33% (3e+06σ) | own code |  |
| particle/muon-anomaly | FAIL 39% (3e+04σ) | own code | insensitive |
| quantum/bell-chsh | FAIL 45% (29.8σ) | own code, identical to local-hidden-variables | insensitive, implied |
| quantum/bell-human-choices | FAIL 10% (65.3σ) | own code, identical to local-hidden-variables | insensitive, implied |
| quantum/bell-innsbruck-raw (not counted) | FAIL 4% (32.4σ) | own code, identical to local-hidden-variables | insensitive, implied |
| quantum/bell-munich-raw (not counted) | TENSION 69% (4.1σ) | own code, identical to local-hidden-variables | insensitive, implied |
| quantum/bell-nist-published (not counted) | FAIL m 50% (5.4σ) | own code, identical to local-hidden-variables | insensitive, implied |
| quantum/bell-nist-raw (not counted) | FAIL m 81% (5.4σ) | own code, identical to local-hidden-variables | insensitive, implied |
| quantum/compton-shift (not counted) | PASS 100% (0.1σ) | own code, identical to status-quo | implied |
| quantum/delayed-choice (not counted) | PASS 100% (0.5σ) | own code, identical to status-quo, quantum-theory | insensitive, implied |
| quantum/double-slit-electrons (not counted) | TENSION 76% (1.8σ) | own code, identical to status-quo | implied |
| quantum/ghz-mermin | FAIL -18% (101.3σ) | own code, identical to local-hidden-variables | implied |
| quantum/hom-quantum-dot (not counted) | FAIL 47% (173.4σ) | own code | implied |
| quantum/leggett-inequality (not counted) | TENSION m 71% (3.2σ) | own code, identical to leggett-nonlocal-realism | implied |
| quantum/molecule-diffraction (not counted) | PASS 96% (0.8σ) | own code, identical to status-quo | implied |
| quantum/stern-gerlach | FAIL 34% (7.9σ) | own code | implied |
| quantum/zeeman-lande-g (not counted) | FAIL 34% (5e+04σ) | own code | implied |

### What is honest to claim after session 3, and what is not

- **Honest**: the fork is consistent with the status quo in gravity, dynamics and the Lorentz pack, by postulates
  that are now four checkable properties of the medium; its galaxy cells are MOND's with a0 computed from the
  Hubble radius; it states in advance where it fails, and it fails there.
- **Not honest to claim**: that the model "explains" the quantum-era experiments (the passes go through the
  Planck–Einstein relation and de Broglie's argument, both adopted); that it derives electromagnetism (chain E is
  the textbook argument with two adopted premises, and the old non-symmetric theories it resembles are known not
  to yield the Lorentz force); that the T(z) pass counts; that a local medium can be reconciled with the Bell tests
  by the author's argument (completed with what he prints, his expression contains no settings).
- **The two core concepts that experiment contradicts as they stand**: locality with determinism (K1 with
  Sec. 13.3), and the atom as circulation without an s-state (K6). The roadmap says what giving each up would cost.

## F2 as four properties of the medium

Session 2 adopted "Einstein's equations for the symmetric part" as a postulate. The owner asked whether the
symmetric part's dynamics can instead be derived from stated properties of the medium. It can, in this sense:
Lovelock's theorem (1971) says that in four dimensions the only symmetric, divergence-free tensor built from a
metric and its first and second derivatives is a combination of the Einstein tensor and the metric itself. So
the postulate can be replaced by four properties, each of which is a statement about the medium that an
experiment on this board can contradict:

| | property of the medium | where the author stands | what would contradict it |
|---|---|---|---|
| L1 | The strain of the symmetric part is sourced by the stress of the defects and waves in it, and by nothing else. | Stated: the stress–strain field equation, P Sec. 4. | — |
| L2 | The response contains the symmetric part and **no other field of the medium**: not its rest frame u_μ, not a separate scalar (the compression is part of the symmetric tensor and is fixed by the sources), and the antisymmetric part only through its stress. | **Against** the manuscripts in two places: they use u_μ ([P#L172](PB#L172)) and they make the compressional wave the carrier of gravitational radiation ([P#L825-L830](PB#L825-L830)). In agreement with his coarse-graining argument that the antisymmetric part drops out of the large-scale curvature (P Sec. 4.3, step 5). | a preferred-frame effect, a Nordtvedt effect, a scalar polarization, Ġ ≠ 0 |
| L3 | The response is of second order in derivatives. | Stated for weak fields: the Kröner incompatibility of the strain (P Sec. 4.3, step 4), which is the linearized Einstein tensor. The fourth-order term with the core radius r_c that the Preprint adds near a defect is not used. | dispersion of gravitational waves |
| L4 | Stress is conserved. | Stated: "divergence equilibrium", P Sec. 5. | — |

With L1–L4 the equations are Einstein's, possibly with a cosmological term, and the author's printed line element
is their solution outside one body. **The result is general relativity's and every cell it fills is identical to
the status quo's; the fork has derived nothing new here.** What the restatement buys is that the borrowed physics
now hangs on four checkable statements about the medium, one of which (L2) the author's own text contradicts. The
cells it fills are still **borrowed from `status-quo`** and flagged: the orbital decay of binary pulsars, the
post-Keplerian parameters, the frame-dragging rate, the constancy of G, the absence of preferred-frame and
Nordtvedt effects. For an hour in session 3 several of these were computed in the fork's own modules instead (the
post-Keplerian parameters from the fork's own line element, the frame-dragging rate from Lense and Thirring's
formula); the reviewer pointed out that typing a published result again moves the "imported share" and removes
nothing that is imported, and the borrows were restored (LEDGER.md, finding P2). Two one-line answers are the
fork's own code because they are readings of the author's K1 and not of general relativity: the speed of
gravitational waves and their equal delay with light.

For the antisymmetric part no such route exists. Damour, Deser and McCarthy (1992) showed that theories built
geometrically on a non-symmetric metric have ghosts or algebraic inconsistencies; the fork therefore takes the
antisymmetric part to be the Maxwell field strength with Maxwell's own dynamics (the author prints both vacuum
equations), and says plainly that "one tensor" is then book-keeping (ROADMAP.md, Fence 2).

## The baby and the bathwater

What I judge to be the core of the model, which the fork keeps (permalink bases: P = [Preprint](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex),
C = [Cheat Sheet](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex), CLE = [CLE Preprint](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex)):

| | kept postulate | where the author states it |
|---|---|---|
| K1 | Space is a continuum whose state is one non-symmetric tensor: the symmetric part is gravity, the antisymmetric part electromagnetism, and both obey one wave operator with one speed c. | [P#L839-L844](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L839-L844) |
| K2 | Around a body the medium has a scalar admittance α_s² = 1 − 2GM/(rc²). Clocks run at dτ = α_s dt, the line element is ds² = −α_s²c²dt² + dr²/α_s² + r²dΩ², bodies follow its geodesics and light is refracted by it (index 1/α_s²). | [P#L750-L754](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L750-L754), [C#L761](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L761), [C#L4092-L4100](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4092-L4100), [P#L584](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L584), [P#L978](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L978) |
| K3 | Motion through the medium multiplies clock rates by α_s = √(1 − v²/c²) and is not detectable by interferometry; bodies of every composition fall alike. | [P#L1429-L1438](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1429-L1438), [P#L2240](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2240), [C#L2662](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2662) |
| K4 | There is one acceleration scale, tied to the Hubble radius: a0 = c²/(2π R_h0). Far above it motion is Newtonian, far below it v⁴ = a0 G M. Nothing is fitted per galaxy and there is no dark matter. | [P#L1670-L1716](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1670-L1716) |
| K5 | The cosmological redshift comes from the exponential potential v0(r) = c(1 − e^(−r/K)) with K = R_h0, and distances from the optical path in the index it produces. One fitted number, K. | [CLE#L242-L272](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L242-L272), [CLE#L377](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L377), [CLE#L474](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L474) |
| K6 | The atom: circulation m v r = nħ in the force α ħ c/r², with the relativistic binding energy m_e c²(1 − √(1 − (Zα)²)) of the ground level; α and m_e are inputs. | [C#L4026-L4031](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4026-L4031) |

Three more statements were already in use, or were needed for the new packs, and are named since session 3
(the full table with sources is in [LEDGER.md](LEDGER.md)): **K7**, the author's electron (core circulating at c on
r_c = ħ/mc, spin ħ/2, moment μ_B(1 + α/2π); stated by the author, the ½ and the α/2π asserted); **Q0**, the
Planck–Einstein relation (postulated; Planck's, Einstein's, Bohr's); **R**, the relativity principle for every law
of the medium (postulated; Lorentz's, Poincaré's, Einstein's; the manuscripts assert it for interferometry only).
K5 is a coasting expansion in the author's text, not a static law.

What I judge to be detachable, because each is a single formula or a single sentence that the rest of the
model does not lean on: the abrupt matching at r_t (the author himself calls it a constitutive model whose
derivation is open, [P#L1717](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1717)); the identification of gravitational radiation with the
compressional wave ([P#L825-L830](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L825-L830)); the cylindrical index and its terminal ring
([P#L1736-L1755](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1736-L1755)); the one-electron formulas without reduced mass; the listed D_M = r_opt; α_s = m_e c²/E
([C#L1863-L1867](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1863-L1867)); λ_EW = 1/8 ([C#L3817-L3821](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3817-L3821)).

What the fork does **not** do: it adds no fitted number (the only fitted number is still the author's K = R_h0;
the form of F1 is declared as a fitted choice made by its authors on SPARC, and charged), it
does not touch the nuclear sector (out of scope, as in the extraction), and it does not derive F1 or F2 from
a Lagrangian of the medium. F2 in particular is a postulate that imports general relativity for everything
that moves; the cells it fills are borrowed from `status-quo` and are drawn as such.

## The repairs, one by one

Before is [`asymmetric-tensor`](../asymmetric-tensor/) on the final run of the board; after is this fork
(last run with probes; the eval-by-eval table is below). Closeness is the share of the measured digits
reproduced; the word is the strict verdict; "m" marks a marginal verdict, and a marginal PASS is not counted as
a pass.

| | what | kept / changed / dropped | why | what it costs | before → after |
|---|---|---|---|---|---|
| F1 | galactic law | **changed**: g = g_N/(1 − e^(−√(g_N/a0))) at every point, in place of "Newtonian inside r_t = √(GM/a0), flat outside". a0 = c²/(2π R_h0) and both limits **kept**. | The abrupt switch fails on SPARC in every reading that keeps it (median galaxy χ²/n 7.5 as implemented). The author calls the matching a constitutive model whose derivation is open ([P#L1717](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1717)). | No new number, but the form is not mine and not derived: it is the function McGaugh, Lelli & Schombert (2016) fitted to SPARC. It is declared as a fitted choice, so the three SPARC cells are **in-sample**, and charged 10 bits; the asserted 1/(2π) is charged 3 bits. On the dev split three smooth candidates agree to 0.02 in the median ([derivations/compare_yield_laws.out](derivations/compare_yield_laws.out)). **After F1 the galaxy cells are `mond`'s**, with a0 = 1.1036 × 10⁻¹⁰ m/s² computed from K in place of mond's fitted 1.1 × 10⁻¹⁰ (pooled χ² on the rotation curves 11977.5 against mond's 11977.2); the board draws them "= mond". The model's own content in galaxies is the relation a0 = cH0/2π. | rotation curves FAIL 86% → PASS 94% (marginal, in-sample); RAR FAIL 84% → PASS 100% (in-sample); outer-from-inner FAIL 66% → TENSION 75% |
| F2 | field equations and waves | **changed** (new postulate, and it is general relativity's): the symmetric part obeys Einstein's equations; two transverse radiating modes; the compression is a constraint. The manuscripts' statement that gravitational radiation is longitudinal ([P#L825-L830](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L825-L830)) is **dropped**. The static line element and the wave speed c are **kept**. | A compressional wave is a scalar wave; the null-stream test excludes it at 9σ. The printed static line element is already the Schwarzschild solution, so this is the smallest dynamics that agrees with what the author printed for one body. | One postulate, plus the sub-postulate that the continuum's rest frame u_μ does not enter. Neither is derived from the medium. Everything F2 implies is Einstein's result: the polarization answer equals the status quo's, and the rest is **borrowed** from `status-quo` and drawn as its answer. | GW polarization FAIL 37% → PASS 100% (= status quo); seven cells from no answer to borrowed PASS; gyroscope PARTIAL → PASS (frame dragging borrowed) |
| F3 | light near galaxies | **changed**: one index, 1/α_s², for the mass that F1 says attracts. The second, cylindrical index and its terminal ring at R_max = v_rot/H0 are **dropped**. | With two indices light and bodies see different fields, and the stacked weak-lensing relation comes out in tension. One admittance for clocks, bodies and light is postulate K2. That light follows the same potential as bodies is also what MOND's relativistic extensions assume. | Nothing new; it inherits F1's charge. | lensing RAR TENSION 79% m → PASS 90% |
| F4 | atom | **changed**: the author's reduced-mass factor (printed for helium) multiplies every binding energy. Both printed one-electron formulas are **kept**; the helium closure is **kept** and also evaluated at other Z. | The printed one-electron numbers are infinite-nuclear-mass values. | Nothing. Every atomic cell still FAILS the strict verdict: these are Bohr's levels. | hydrogen levels FAIL 31% → FAIL 47%; one-electron ions FAIL 41% → FAIL 50%; two-electron ions no answer → FAIL 48% |
| F5 | electron anomaly | **kept**, α/2π (Schwinger's first-order term, asserted in the manuscripts), now with a stated uncertainty (α/π)². | It is a first-order statement; saying so is more honest than silence about the other digits. | None. It is **not a pass**: the strict verdict is FAIL at 2.6 × 10⁶ σ, and the stated uncertainty covers the miss only by declining to predict 72% of the measured bits. | FAIL 33% → FAIL 33% |
| F6 | BAO distances | **changed**: D_M = r_true, the transverse distance that the manuscript's own D_V implies, in place of the listed D_M = r_opt. d_L = (1+z) r_opt, D_H = K/(1+z), H = (c/K)(1+z) and the fitted K are **kept**. | The listed D_M, D_H and D_V are not mutually consistent; rays are radial and straight in an index centred on the observer. | 2 bits charged: the BAO distances are now the same functions as `rh-ct`'s and `tired-light`'s, the cells equal theirs, and I knew their score. The same argument applied to supernovae would give d_L = (1+z) K ln(1+z), which fits worse; I did not apply it, so BAO and supernovae are still not one geometry. | DESI DR2 FAIL 65% (25σ) → FAIL 91% (11.5σ); SDSS FAIL 79% → TENSION 91% |
| — | epoch dependence of a0 | **kept**: a0(z) = a0/(1+z) ([P#L1670-L1677](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1670-L1677)), used for the Tully–Fisher relation and for lensing at the lens redshift. | It is the author's printed formula (three places in Sec. 11.6) and it is the fork's only distinctive prediction: with a constant a0 the galaxy sector is MOND's with a computed a0 and nothing else. I did not know of the record in [evals/galaxies/prereg](../../evals/galaxies/prereg/README.md) when I made the fork, and the final run was committed with the factor in. | **The fork inherits a decisive failure.** PR-002 in that record: the Tully–Fisher zero point at fixed speed should rise by +0.28 dex at z = 0.9 and +0.52 dex at z = 2.3; KMOS3D (Übler et al. 2017) measures −0.44 and −0.27, the opposite sign, 0.6 to 0.8 dex away, four times the registered tolerance. The prediction was extracted and registered by the lead (Claude, auditing for the repository owner), not by the model's author, who has not confirmed it. The same factor costs 4.5% in speed at the lenses' redshift of 0.2. By the fork's own rule (repair or drop what fails by many σ) the factor belongs with the dropped claims; a next version should drop it and say that the choice was made after seeing these data. | not an eval on the board; FAIL as registered, for the original and for the fork alike |
| — | background temperature (session 2; ~~struck~~: recorded on a misreading, corrected in session 3 after seeing data, see the list above and LEDGER.md) | ~~**inference, stated as one**: a static homogeneous medium has T(z) = T0.~~ | The manuscripts are silent. A static law that is kept should own its best-known consequence. | A failure. | no answer → FAIL 46% (53σ), the same as `tired-light` |
| — | strong coupling | **dropped**: α_s = m_e c²/E ([C#L1863-L1867](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1863-L1867)). | Falls as 1/E where the data fall as 1/ln E; closeness −21%. The model has no colour charge and no scale near 0.2 GeV to repair it with. | The cell goes out of scope. | FAIL −21% → no answer |
| — | Higgs mass | **dropped**: v/2 from the asserted λ_EW = 1/8 ([C#L3817-L3821](https://github.com/lilalittle/asymmetric-tensor/blob/1e07bee2e765b237301ef8e69491dc4f3957f010/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3817-L3821)). | 1.7% low, 18σ; the value 1/8 is asserted and nothing in the fork would correct it. | The cell goes out of scope (the original had 61% closeness there; the fork gives that up). | FAIL 61% → no answer |

Every claim of the manuscripts that the fork drops: gravitational radiation as the longitudinal wave; the
abrupt transition radius r_t; the cylindrical refractive index and the terminal shear ring at R_max; the
one-electron energies without reduced mass; D_M = r_opt for BAO; α_s = m_e c²/E as the strong coupling;
λ_EW = 1/8 and the scalar mass it implies. The nuclear tables of the author's numerical runs are not used, as
in the extraction (they are [`asymmetric-tensor-tables`](../asymmetric-tensor-tables/)).

## Eval by eval

(Session 2; the table of the last run is in ["Session 3"](#every-answered-cell-of-the-last-run) above. The verdicts and the "not counted" marks below are those of the end of session 2, not of the final board: `dynamics/preferred-frame-gravity` and `dynamics/solar-system-extra-acceleration`, unmarked here, are not counted on the final board.)

| eval | original | fork | how | flags on the fork's cell | note |
|---|---|---|---|---|---|
| atomic/fine-structure-constant | — | — | out of scope |  | α is an input of the model |
| atomic/helium-ionization | FAIL 42% (2e5σ) | FAIL 42% (2e5σ) | kept |  | printed closure, Z = 2 |
| atomic/heliumlike-ionization (not counted) | — | FAIL 48% (3e4σ) | extended |  | the printed closure at the Z it is written with |
| atomic/heliumlike-term-values | — | — | out of scope |  | no statement on excited two-electron levels |
| atomic/hydrogen-fine-structure (not counted) | — | — | out of scope |  | no statement on intervals within a shell (a Dirac-by-assignment answer was withdrawn after review) |
| atomic/hydrogen-lamb-shift (not counted) | — | — | out of scope |  | no statement on intervals within a shell |
| atomic/hydrogen-levels | FAIL 31% (4e10σ) | FAIL 47% (8e8σ) | changed F4 |  | printed shell formula × the author's reduced-mass factor |
| atomic/hydrogenlike-ionization (not counted) | FAIL 41% (6e8σ) | FAIL 50% (3e6σ) | changed F4 |  | printed ground-level formula × the reduced-mass factor |
| atomic/proton-electron-mass-ratio | — | — | out of scope |  | no statement |
| cosmology/cmb-temperature | — | ~~FAIL 46% (53.4σ)~~ session 2, on a misreading; session 3: PASS, **changed after seeing data**, = status quo and rh-ct | postulated (Tolman's result) | changed-after-data, implied | ~~static homogeneous medium ⇒ T(z) = T0; same answer as tired-light~~ the author's universe is a coasting expansion; T0(1+z) is the status quo's result and not counted as the fork's |
| cosmology/cosmic-chronometers | PASS 86% | PASS 86% | kept |  | H = (c/K)(1+z) |
| cosmology/des-dovekie (not counted) | PASS 97% m | PASS 97% m | kept |  | d_L = (1+z) r_opt |
| cosmology/des-dovekie-nodes | TENSION 95% m (3.4σ) | TENSION 95% m (3.4σ) | kept |  | d_L = (1+z) r_opt |
| cosmology/des-sn5yr (not counted) | PASS 97% m | PASS 97% m | kept |  | d_L = (1+z) r_opt |
| cosmology/des-sn5yr-nodes (not counted) | TENSION 95% (3.8σ) | TENSION 95% (3.8σ) | kept |  | d_L = (1+z) r_opt |
| cosmology/desi-dr1-bao (not counted) | FAIL 72% (14.2σ) | FAIL 90% (6.9σ) | changed F6 |  | D_M = r_true; now the same functions as rh-ct and tired-light |
| cosmology/desi-dr2-bao | FAIL 65% (25.4σ) | FAIL 91% (11.5σ) | changed F6 |  | D_M = r_true; now the same functions as rh-ct and tired-light |
| cosmology/desi-dr2-bao-absolute (not counted) | — | — | out of scope |  | the law has no sound horizon |
| cosmology/pantheonplus (not counted) | PASS 97% m | PASS 97% m | kept | in-sample | d_L = (1+z) r_opt; in-sample |
| cosmology/pantheonplus-nodes | FAIL 92% m (5.3σ) | FAIL 92% m (5.3σ) | kept | in-sample | d_L = (1+z) r_opt; in-sample |
| cosmology/planck2018-acoustic-scale | — | — | out of scope |  | the law has no sound horizon |
| cosmology/planck2018-primordial | — | — | out of scope |  | no statement |
| cosmology/sdss-eboss-bao (not counted) | FAIL 79% (10.6σ) | TENSION 91% m (3.5σ) | changed F6 |  | D_M = r_true; now the same functions as rh-ct and tired-light |
| cosmology/shoes-distance-ladder | PASS 96% | PASS 96% | kept | in-sample | K fitted by the author to these data; in-sample |
| cosmology/union3-nodes (not counted) | TENSION 97% m (3.5σ) | TENSION 97% m (3.5σ) | kept |  | d_L = (1+z) r_opt |
| dynamics/binary-pulsar-orbital-decay | — | PASS 99% | borrowed (F2) | borrows:status-quo | status-quo: quadrupole formula |
| dynamics/double-pulsar-post-keplerian | — | PASS 100% | borrowed (F2) | borrows:status-quo | status-quo |
| dynamics/g-dot | — | PASS 100% | borrowed (F2) | borrows:status-quo | status-quo |
| dynamics/gw170817-shapiro-delay (not counted) | — | PASS 99% | borrowed (F2) | borrows:status-quo | status-quo |
| dynamics/gw170817-speed | PASS 100% | PASS 100% | kept |  | one wave operator, speed c |
| dynamics/llr-nordtvedt | — | PASS 100% | borrowed (F2) | borrows:status-quo | status-quo |
| dynamics/preferred-frame-gravity | — | PASS 100% | borrowed (F2) | borrows:status-quo | status-quo; needs the extra postulate that u_μ does not enter |
| dynamics/solar-system-extra-acceleration | PASS 100% | PASS 100% | changed F1 |  | exponentially small excess instead of an abrupt zero |
| galaxies/kids-lensing-rar | TENSION 79% m (3.4σ) | PASS 90% m | changed F1, F3 |  | own projection of the apparent mass |
| galaxies/lensing-btfr (not counted) | FAIL 78% (4.0σ) | FAIL 78% m (4.0σ) | kept |  | v⁴ = a0(z) G M as printed, a0/(1+z) at the lens redshift 0.2; same answer as the original; mond 1.75 PASS; with the systematic as one common offset the fork reads 1.98 PASS |
| galaxies/lensing-circular-velocity (not counted) | FAIL 78% (4.4σ) | FAIL 78% (4.4σ) | kept |  | same formula, same answer as the original; mond 2.40 TENSION; with one common offset the fork reads 2.34 TENSION |
| galaxies/lensing-rar-deprojected (not counted) | (new eval) | PASS 100% | changed F1 |  | shape of the law out to 1 Mpc with a profiled common mode: χ²/dof 0.57 (mond 0.57) |
| galaxies/slacs-light-vs-matter | PASS 100% | PASS 100% | kept |  | isotropic index |
| galaxies/sparc-btfr (not counted) | PASS 90% m | PASS 90% m | kept |  | v⁴ = a0 G M as printed (not counted) |
| galaxies/sparc-outer-from-inner (not counted) | FAIL 66% (2e2σ) | TENSION 75% (97.4σ) | changed F1 | in-sample | nothing fitted per galaxy; in-sample for the form of the law |
| galaxies/sparc-rar-binned (not counted) | FAIL 84% (10.2σ) | PASS 100% | changed F1 | in-sample | in-sample: the form of the law was fitted to this relation by its authors |
| galaxies/sparc-rotation-curves | FAIL 86% (2e2σ) | PASS 94% m | changed F1 | in-sample | in-sample for the form of the law |
| gravity/black-hole-shadows | PASS 100% | PASS 100% | kept | implied | areal line element |
| gravity/cassini-shapiro-delay | PASS 100% | PASS 100% | kept | implied | areal line element |
| gravity/gravitational-redshift | PASS 100% | PASS 100% | kept |  | dτ = α_s dt |
| gravity/gyroscope-precession | PARTIAL 85% | PASS 100% | kept + borrowed (F2) | implied, borrows:status-quo | geodetic own; frame-dragging rate from status-quo |
| gravity/mercury-perihelion | PASS 100% | PASS 100% | kept | implied | areal line element |
| gravity/solar-light-deflection | PASS 100% | PASS 100% | kept |  | refraction in 1/α_s² |
| lorentz/electron-isotropy | — | PASS 100% | borrowed (postulate, with F2) | borrows:status-quo | matter has the medium's one wave speed; status-quo's calculation |
| lorentz/free-fall-universality | PASS 100% | PASS 100% | kept | asserted-null |  |
| lorentz/gw-polarization | FAIL 37% (9.0σ) | PASS 100% | changed F2 |  | two transverse modes; equals the status quo |
| lorentz/light-speed-isotropy | PASS 100% | PASS 100% | kept | asserted-null |  |
| lorentz/time-dilation-ives-stilwell | PASS 100% | PASS 100% | kept |  |  |
| lorentz/vacuum-dispersion-grb | PASS 100% | PASS 100% | kept |  |  |
| matter/glass-maxwell-loss-peak (not counted) | (new eval) | — | out of scope |  |  |
| matter/water-clausius-clapeyron (not counted) | (new eval) | — | out of scope |  |  |
| matter/water-sound-speed (not counted) | (new eval) | — | out of scope |  |  |
| nuclear/ame2020-binding-energies | — | — | out of scope |  | no formula in Z and N |
| nuclear/charge-radii | — | — | out of scope |  |  |
| nuclear/excitation-energies | — | — | out of scope |  |  |
| nuclear/light-nuclei-binding | — | — | out of scope |  |  |
| nuclear/mirror-energy-differences (not counted) | — | — | out of scope |  |  |
| nuclear/np-total-cross-section | — | — | out of scope |  |  |
| nuclear/separation-energies (not counted) | — | — | out of scope |  |  |
| nuclear/shell-gaps (not counted) | — | — | out of scope |  |  |
| particle/alpha-s-running | FAIL -21% (1e3σ) | — | DROPPED |  | α_s = m_e c²/E |
| particle/electron-anomaly | FAIL 33% (3e6σ) | FAIL 33% (3e6σ) | kept, F5 |  | α/2π ± (α/π)²; strict FAIL |
| particle/hadron-mass-relations | — | — | out of scope |  |  |
| particle/higgs-mass | FAIL 61% (18.3σ) | — | DROPPED |  | v/2 from λ_EW = 1/8 |
| particle/leptonic-decay-rates | — | — | out of scope |  |  |
| particle/r-ratio-continuum | — | — | out of scope |  |  |
| particle/total-cross-section-pp | — | — | out of scope |  |  |
| particle/w-mass | — | — | out of scope |  |  |

## What is the fork's own, and what is borrowed

- **Kept from the author, unchanged**: the six static-gravity tests (geodetic part of the gyroscope included), the
  four null tests, the speed of gravitational waves, supernovae, chronometers and the distance ladder (K was fitted
  by the author to the same supernovae: those cells are in-sample), the strong-lensing ratio, the Tully–Fisher
  relation, helium.
- **The fork's departures**: the galaxies pack (F1, F3; the form of F1 is McGaugh, Lelli and Schombert's and the
  SPARC cells are in-sample for it), the solar-system excess (F1), hydrogen and the one- and two-electron ions
  (F4), BAO (F6; equal to `rh-ct` and `tired-light`). The background temperature was an inference that failed in
  session 2 and is, since session 3, the status quo's result (changed after seeing data).
- **General relativity's, adopted by postulate F2**: the polarization of gravitational waves (own two lines, the
  answer is the status quo's) and, **borrowed from `status-quo`** and flagged on the board: the orbital decay of
  binary pulsars, the post-Keplerian parameters, the Nordtvedt effect, the constancy of G, the preferred-frame
  coefficients, the delay of gravitational waves in a potential, the frame-dragging rate; also the response of a
  trapped ion to a matter speed different from c. These cells show that the fork is consistent with the status
  quo there. They are not evidence for the fork and not predictions of the medium.

## What a unified model buys here

One number fitted to supernovae by the author, K = R_h0 = 4200.4 Mpc, fixes a0 = c²/(2πK) = 1.10 × 10⁻¹⁰ m/s².
With F1 that number, and nothing fitted to any galaxy, gives the SPARC rotation curves, the radial acceleration
relation and the Tully–Fisher relation at the level at which `mond` gives them with an a0 fitted to the
galaxies (1.1 × 10⁻¹⁰). That link between the cosmological and the galactic scale is the one thing the fork has
that `mond` has not: a0 is not a free number. It is the model's strongest card, and it has to be read together
with where the same law fails. On weak lensing, where the lenses are at redshift 0.2 and the model's a0 is lower
by 1/(1+z), the shape holds and the zero point is worse than `mond`'s in every reduction (see below). The fall of
a0 with redshift fails where it was registered (PR-002, below). **And since session 3: near home, where the
Galaxy's field is of the order of a0, the same law with the same a0 predicts a quadrupole in the Sun's field ten
times the Cassini value (FAIL, 8.4σ) and a boost in wide binaries that one published analysis excludes at 16σ**
(`mond` fails both in the same way). Two caveats on the card itself, both declared: the factor 1/(2π) is
asserted, and the coincidence a0 ≈ cH0/2π has been known since Milgrom (1983), so it is a postulate informed by
data (3 bits); and the shape of the law between the two limits was fitted to these galaxies by others (10 bits,
in-sample). With F1 the fork's galaxy cells are `mond`'s cells and are drawn so.

## What fails, and what is not resolved

- **(Session 3) The yield law fails near home.** Read as what the fork says it is, a local law of the medium, F1
  acts on the total Newtonian field, and the Galaxy's field at the Sun is of the order of a0. It then predicts a
  quadrupole in the Sun's field of 2.83 × 10⁻²⁶ s⁻² where Cassini measures (3 ± 3) × 10⁻²⁷ (`dynamics/solar-system-quadrupole`,
  FAIL at 8.4σ), and a boost of 1.33 in the attraction inside wide binaries where one analysis finds
  0.99 ± 0.02 and another 1.43 ± 0.06 (`galaxies/wide-binaries`, FAIL). These are `mond`'s failures with a0
  computed. There is no reading of F1 under which the wide binaries pass: applied to each pair's own field alone
  the boost would be 1.8.
- **(Session 3) The quantum pack.** A local deterministic medium fails every Bell and GHZ test on the board; the
  atom of K6 with the electron of K7 gives three Stern–Gerlach beams and a gyromagnetic factor of 4/3. See
  "Session 3" above.

- **The expansion law** is the part that does not survive. DESI BAO FAIL (11.5σ on DR2); Pantheon+ nodes FAIL
  at 5.3σ (marginal, in-sample); the other supernova node evals are in TENSION. (The background temperature failed
  at 53σ in session 2 on a misreading; see the top of this page.) The law has no matter term and no sound horizon, so the acoustic scale and the absolute BAO evals are
  out of scope. I found no change inside the model that fixes this without a fitted matter density, which
  would make the expansion law ΛCDM in all but name. BAO and supernovae use different distances (r_true, r_opt).
- **K5 against F2.** ~~The fork postulates Einstein's equations for the symmetric part and keeps a static
  exponential potential for cosmology. I have not shown that the second is a solution of the first with any
  source, and I do not believe it is. The two are held side by side, not unified.~~ *Session 2, on a misreading.*
  The author's background is a coasting expansion, a ∝ t, and that is a solution of Einstein's equations for a
  total equation of state w = −1/3, which he postulates ("an elastic w = −1/3 vacuum"). What is still not inside
  F2 is the second distance: the supernova law uses r_opt, while a coasting solution has d_L = (1+z) K ln(1+z).
- **The epoch dependence a0(z) = a0/(1+z) fails where it has been tested.** The fork keeps the factor, so it
  inherits the outcome of PR-002 in [evals/galaxies/prereg](../../evals/galaxies/prereg/README.md): against the published KMOS3D
  Tully–Fisher evolution the predicted shift has the wrong sign and is off by 0.6 to 0.8 dex (FAIL as
  registered; registered by the lead, not by the model's author). It is not an eval on the board, so no cell
  shows it. I kept the factor because it is the author's printed formula and the fork's only distinctive
  prediction against `mond`, and because I had not read that record; it should be dropped in a next version.
- **F1 is algebraic.** It is a law for g given g_N, like MOND's; the fork gives no field equation from which
  it follows and no account of how it sits inside F2.
- **Weak lensing out of sample** (three reductions of the KiDS-1000 lenses by Mistele et al., none counted: the
  counted `galaxies/kids-lensing-rar` is Brouwer et al.'s reduction of the same lenses, a marginal PASS). The
  shape of the law holds to 1 Mpc; the zero point is low by 15% in speed (`mond`: 9–10%), which is 2.8 to 2.9
  times the stellar-mass systematic the authors quote. It reads PASS on the reduction with a profiled common
  mode (`galaxies/lensing-rar-deprojected`: χ²/dof 0.57, `mond` 0.57), and FAIL on the two Tully–Fisher evals as
  scored, with the systematic per stack (`lensing-btfr` 4.41, `mond` 1.75; `lensing-circular-velocity` 4.97,
  `mond` 2.40); PASS and TENSION if the systematic is treated as one common offset (1.98 and 2.34; `mond` 1.06
  and 1.60; [review/lensing_btfr_common_mode.py](../../review/lensing_btfr_common_mode.py)). The tie of a0 to the
  Hubble radius, with the 1/(1+z) at the lenses' redshift, makes the zero point worse than `mond`'s fitted a0 in
  every reduction. Nothing was retuned.
- **Rotation curves** pass only marginally and in-sample: median galaxy χ²/n 1.87 with a bootstrap interval
  [1.69, 2.17] that straddles the edge of 2, and TENSION on the holdout. Outer-from-inner is in TENSION.
- **The atom** is Bohr's with reduced mass: every atomic cell FAILS the strict verdict; fine structure and the
  Lamb shift are out of scope; the 9/160 term in the helium closure is asserted.
- **The electron anomaly** FAILS.
- **Asserted nulls.** The isotropy of light and the universality of free fall are the author's assertions; the
  answers do not respond to the evals' handles and are flagged so.
- **Out of scope**: nuclei, hadrons, cross sections, decay rates, the W mass, α and m_p/m_e, the CMB acoustic
  scale and primordial spectrum, condensed matter, intervals within a shell, excited two-electron levels; and
  now also α_s and the Higgs mass.

## Cost

(Session 2. In session 3 no number was added to the fork; the knob bits rose from 51 to 95 by the literals of a library borrowed from `mond`, and stand at 102 on the final board, whose measure changed during the evening (see "Session 3" above, where the counts of passes are too: 27 firm passes on the final board, 26 of them not its own).)

From the last run with probes (the original's numbers are from the final run of the board):

| | original | fork |
|---|---|---|
| knob bits (numbers carried in the source, declared parameters, charges) | 39.9 | 50.9 |
| of which: the author's K = 4200.4 Mpc | 16.6 | 16.6 |
| of which: literals in the code | 23.3 | 13.3 (the 5/16 and 3/16 of the helium closure) |
| of which: the label of the fitted form of F1 | 0 | 6 |
| of which: declared charges (form of F1 10, the 1/(2π) 3, choice of F6 2) | 0 | 15 |
| of which: literals in borrowed modules | 0 | 0 |
| numbers fitted at run time (fit-rank probe) | 0 | 0 |
| bits of the measurements reproduced | 9065 | 10400 |
| counted evals passed | 14 | 22 |
| of those, with an answer of its own (not borrowed) | 14 | 15 |
| closeness of the answers given | 79% | 91% |

The fork moves up and to the right: more is reproduced, and more is carried. Most of the gain in passes is
borrowed general relativity (F2) and is drawn as such; the gain that is the fork's own is the galaxies pack
(which the board draws as "= mond", because with F1 it is MOND with a computed a0), the polarization answer
(which equals the status quo's) and the higher closeness of the failing BAO, hydrogen and ion cells.

No number in the fork was fitted by me. The one fitted number is the author's K (declared `fitted`, in
[observables.d/_shared.yaml](observables.d/_shared.yaml)); the form of F1 is declared as a fitted choice
(`yield_law`, [observables.d/galaxies.yaml](observables.d/galaxies.yaml)). The charges are in
[theory.yaml](theory.yaml).
