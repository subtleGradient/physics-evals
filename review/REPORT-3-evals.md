# Third review, part 1: the new evals and their typed numbers

Reviewer: audit-3 (independent; builds nothing, owns no theory or eval). Started 2026-12-15 19:30 PST, while the
evals were being written, and kept running through the night. A second reviewer (audit-4,
review/REPORT-3-theories.md) has the theories, the scoring and the page.

## Summary (state at 21:00 PST; the batches below are the record)

**What was read.** Every eval added in the session: 81 evals, 36 counted and 45 shown and not counted. For each: the typed numbers against their
sources, what kind of thing the target is, when the error model was written and whether a verdict turns on
it, double counting, circularity, who is favoured, the selftest, the era tag.

**What was found, in one paragraph.** The builders typed carefully and wrote down their own weaknesses; no
typed number was found wrong (about 1,250 machine-checked strings in 30 data directories, and eight tables or
figures re-read by me on the page images and seven more against the text of the PDFs). What went wrong was at the joints. Twice an eval was shaped around
the status quo's answer after that answer was known: cases removed until it passed (finding 1), an error
model chosen after the numbers were seen (finding 2). Several times a target was built at the status quo's
answer (a verbal bound or a one-sided limit centred on zero: findings 3, 10, 16, 17), which hands every row
that says "no effect" a pass at chi-squared zero, the two rows with a conflict of interest included. And the
counting was uneven: which evals were counted tracked the status quo's verdict (finding 5), one number was
asked nine times under nine labels (finding 11), a pack reached the three counted evals it needs by asking one
relation twice (finding 23), and the column "firm passes" counted cells on evals added by people who knew the
answer (finding 15). Every one of these was reported while the work was in flight and was corrected or ruled
on the same night; the state of each is in its heading.

**What the board may say after these corrections.** Of the status quo's PASS cells on the new counted evals,
all are on evals whose author knew its answer ("selected"): 27 of 27 at 20:50 PST. Nothing the status quo
gained tonight could have come out otherwise on the day the eval was added; what could and did come out
otherwise is in the evals it fails or is in tension with (atomic/xray-k-lines, particle/three-jet-rate-running,
and, shown and not counted, the muonic Lamb shift, the proton radius, Kaufmann, the laboratory values of G,
the NIST Bell runs, Zeeman, photon attenuation). fluid4d has 3 new counted passes and asymmetric-tensor-fork 6;
all are "selected" and all are another row's physics. The fork answered the two evals that test its own
galactic law near the Sun and fails both (finding 20).

**Where I was wrong.** Finding 8: I repeated a README's word "tension" for Wien's law at a 5 % error without
computing it; it is a pass. Corrected there.

**Still open at 21:00.** Finding 12 is a fact about the history, not a defect that can be repaired: for about
thirty evals git cannot show that the error model came before the theory. Finding 22 is on the record, not a
defect. Everything else is closed or ruled.

## How to read the batches

Each finding: what, where, what it changes, the correction proposed, and its state in the heading (OPEN, FIXED
with the commit, ANSWERED). Most serious first within a batch. Scripts named in the text are in review/.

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

  Counted: 29 PASS, 1 TENSION, 1 FAIL of 31 answered. Shown: 27 PASS and 13 not, of 40 answered. The sorting
  of finding 5 is still there, and the page now prints the selected part of every count.
