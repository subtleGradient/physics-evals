# 0008 — Ages of discovery, entanglement, off-the-shelf codes, and what a complexity score can punish

Third session, one night (the owner away from 19:13 to about 02:00 PST). He sent 35 new folders of data and
papers and asked for: evals from them; theories named in them as rows; evals by age of discovery (Newton,
electricity, Einstein, …); the double slit and entanglement, so that a theory that denies entanglement has to
answer the experiments; off-the-shelf engineering and simulation codes as rows; a table of what each theory
says where no eval decides (faster than light? how many dimensions? how much of the universe unseen?); one
consistent complexity score; a page that "visually punishes" smuggled complexity and theories that import
others mostly as they are, and rewards a unified one; some light-hearted badges; the fork of the collaborator's
model developed further ("what would it take to get closer to 100% without abandoning his core concepts and
without merely importing"); and the lead's own model improved by removing knobs, as a demonstration of how a
unified theory should be stress-tested.

## How the night was run

The lead (this writer) built nothing in the packs. It wrote the conventions first
([docs/SESSION3_CONVENTIONS.md](../docs/SESSION3_CONVENTIONS.md)), changed the harness, and ran up to eight
helpers at a time, about thirty in all, each owning named paths: thirteen pack builders, three builders of
theory rows, one each for the fork and for fluid4d, two in turn for the page, a tester who wrote entries to
fool the scoring, four cold readers shown only pictures of the page, a few for housekeeping (the parts of the
status quo, a fresh-clone check), and two reviewers who built nothing and read everything, one for
evals and typed numbers ([review/REPORT-3-evals.md](../review/REPORT-3-evals.md)), one for theories, scoring
and the page ([review/REPORT-3-theories.md](../review/REPORT-3-theories.md)). Reviewer findings were
forwarded to builders word for word; the lead ruled where a rule was missing and wrote the ruling down.
The conflict of interest is the same as in journal/0007 and worse: the lead chose the scoring, owns
fluid4d through a helper, and forked the collaborator's model. The defence is the same and was used harder:
the reviewers had the last word on every ruling that touched those two rows, and most of what follows in
"What the reviewers caught" is at the expense of those rows.

## What was built

In one night: 86 new evals (165 in all, 84 counted), 67 new theory rows (130 in all, besides 16 off-the-shelf codes and 24 fixtures), five new packs, about 350 commits.

- **Evals from the new folders.** Quantum foundations and the quantum-era laboratory (23: Bell tests from published numbers and from raw time tags and counts, GHZ, Leggett, delayed choice, the double slit with electrons and molecules, the photoelectric effect, Franck–Hertz, Stern–Gerlach, Compton, Zeeman, the quantized Hall resistance, Millikan's drops, photon antibunching and the Hong–Ou–Mandel dip); electromagnetism (10: Fizeau, Sagnac, Barnett, Faraday rotation, Kaufmann, Michelson–Morley, cathode rays, the speed of light from electrical units, the neutrality of matter); mechanics (8: Kepler, the Moon test, Jupiter's figure, Cavendish, Boys, the modern values of G, Newton's pendulum collisions, pipe friction); thermal (6), devices (4), and additions to the older packs (gamma spectra and lines, K x-rays, the muon's anomaly, the muonic Lamb shift, tau polarisation, jets and colour factors, glueballs, exotic hadrons, proton decay, supernova time dilation, the Tolman test, wide binaries, the solar-system quadrupole, short-range gravity, the graviton mass, TeV dispersion, alpha decay, nuclear moments, sodium's spectrum, triboelectric series, optical constants). What each folder was used for, and what in it was not opened, is in [docs/UPLOADS_COVERAGE.md](../docs/UPLOADS_COVERAGE.md).
- **Ages of discovery.** Every eval carries the age of the physics its measurement first decided: Newton's (to 1800), electricity (1800–1895), Einstein's (1895–1930), nuclear (1930–1975), modern. The page has a matrix of ages against the main rows and can group the board by age.
- **Entanglement and the double slit**, with rows that must answer: `local-hidden-variables`, `leggett-nonlocal-realism`, `superdeterminism`, `pilot-wave`, `classical-wave-light`, `classical-particle`, `wave-or-particle-at-entry`, `hydrodynamic-pilot-wave`, and the two continuum rows built here.
- **Theories named in the folders**, each with the one sharp statement an eval can score, or with its stances only where nothing here tests it: modified gravity and extra dimensions (MOG, AeST, bimetric gravity, Horndeski, Hořava–Lifshitz, large extra dimensions, Randall–Sundrum), quantum-gravity programmes (causal sets, noncommutative geometry, the swampland, causal dynamical triangulations, twistor strings), outsiders (timescape, Dirac–Milne, a static plasma cosmology, quantized inertia, Diósi–Penrose collapse, Einstein–Cartan, Moffat's nonsymmetric gravity, two superfluid vacua, Wolfram's model, geometric unity, E8, Heim, hydrinos, 't Hooft's automaton), and the historical rows the old experiments decided between (Wien, Rayleigh–Jeans, Drude, Thomson scattering, Abraham's electron, Stokes's ether, Descartes's vortices, a continuous charge, a classical barrier).
- **Off-the-shelf codes as rows** (`lib-*`, kind `engineering`): astropy, CAMB, REBOUND, PySCF, CoolProp, IAPWS, scipy.constants, sympy, the particle table, xraydb, scikit-rf, fluids, and four game engines; installed apart, granted to the one row that declares them, charged whole ([docs/ENGINEERING_CODES.md](../docs/ENGINEERING_CODES.md)).
- **What each theory says where nothing here decides** (`stances`, `invokes` in the manifests): faster-than-light signals, dimensions, entanglement, determinism, dark matter, singularities, quantum gravity, and the share of the cosmic energy budget it needs that nobody has observed directly.
- **The page**: rebuilt three times from cold readers' reports. A computed headline; a box for the rows the repository was built around; one chart (description length across, passes of its own up); badges; the matrix of ages; one row per theory with its one number, a strip of squares for the areas of physics, what it costs to describe, how much of it is imported, what it invokes; the packs; the stances; the full board.
- **Harness**: `./pe skeleton`, `./pe run --no-board/--board`, the trace, description length, `counts_as` per cell, withheld constants, library grants, the masks on system data.

## The new measures, and what each can and cannot do

The owner asked for a complexity score and for a page that punishes importing and rewards unifying. Four
numbers were added; each was attacked the hour it appeared, by the second reviewer and then by a tester, and
each is weaker than its name ([docs/SCORING.md](../docs/SCORING.md), section 4, has the definitions as they
ended).

- **Description length** (kilobits): the compressed executable text of a theory's own files, plus *in full*
  every file of another theory that it loads, plus its parameters, the numbers it fits at run time, and any
  declared choice among alternatives. Comments and docstrings are not charged; to make that safe,
  `./pe skeleton` runs every Python row from exactly the charged text and flags a row whose answers change
  (the reviewer broke the first three versions of this: a formula in a docstring, a bare string in the
  middle of a module, a comment in a config file, a formula in a text parameter). Later rounds added
  the command line, every non-Python file whole, a built row's whole directory, and the physics helpers of
  the SDK, which had been free since the first session and made a cosmology written on top of them look five
  times shorter than the standard cosmology it extends. It punishes importing as asked: a row that loads the
  status quo's modules pays for them. It is the size of a program in this repository, not the complexity of a
  theory: it grows with every question a row answers, a row in another language is not checked by the run, and
  a shorter program is not a simpler theory. Compare rows only at equal coverage. The constants of nature are
  free for every row.
- **Own code** and **imported or retyped share**: the SDK records which lines ran for one question per
  eval. An answer is the row's own when the cell declares no borrow, the trace does not show most of the
  executed code in borrowed files, it is not identical to a published row's answer (for a row built here),
  and the manifest does not declare it another row's physics or law. A trace can take ownership away and
  never grants it, since the row's own process reports it. The imported share is the executed code in borrowed files plus the own-file code that
  ran only for answers that are not the row's own. The reviewer found that typing a published calculation
  again lowered the first version of this number with no change in what was imported; the second part of
  the definition closes that. The trace is reported by the SDK inside the theory's own process: it is a
  description of the implementation and can be defeated by a row that does not use the stock loop.
- **Lines shared between sectors**: the share of a row's executed code that ran for passing answers of its
  own in two or more areas of physics. This was meant to be the reward for unification. On the final board it is zero or withheld for every row.
  No row has a passing answer of its own in two sectors that runs through the same lines, so the measure
  does not discriminate yet; the one kind of eval that would make it speak is one that needs two sectors in
  a single calculation (the white-dwarf slot; tonight's Jupiter oblateness is the first counted eval that a
  row could answer from an equation of state and gravity together, and no row does).
- **Closeness, mean over sectors, and the part that is the row's own**: each area of physics gets one vote
  (a sector's closeness is the mean over its packs; pooled by bits, the nuclear mass table was the whole
  nuclear-and-particle sector). The mean alone ranks rows by how much was borrowed for them: the second reviewer found the fork first
  among all alternatives on it, and the third cold reader found the stapled fixture above ΛCDM. It has left
  the page; closeness stays inside the cells, where it says how near a failing answer is.

What "punish importing, reward unifying" comes to on the page: a row that imports moves right on the
Elegance chart and gains nothing in height; the stapled fixture `_patchwork` shows where a row with no idea
lands; the height of a row is what its own code passes on answers that are not the status quo's. What the
page cannot do is reward unification, because there is none on the board to reward. What it does in its place is show, for every row, a strip of squares, one per area of physics, green where the row has a pass of its own that was not known beforehand and is not a constant: the status quo is green in three of five, its parts in one or two, no other theory in two, and the stapled fixture is pale in every square. That strip came from the third cold reader's complaint that nothing on the page measured unification, and it is the nearest thing to the reward the owner asked for that the board can honestly give.

Two more distinctions were forced on the counting during the night, and both cut the status quo as much as anyone. A pass on a question that was added by someone who already knew the theory's answer is "known beforehand" and is set apart: all 27 of the status quo's firm passes on tonight's counted questions are of that kind. And a pass by one constant that no change of the question moved is "constant" and is set apart too, after the first reviewer scored the trivial answers on every counted eval and found that zero passes fourteen of them; a fixture, `_nothing_happens`, now answers zero to everything as the standing demonstration. What is left, N, is printed as the one number of a row: 23 for the status quo, of which six are fits to the data they pass.

## The fork: what it would take

The owner's question was what it would take for the fork to get closer to 100% on every pack without abandoning the
collaborator's core concepts and without merely importing. The answer is three documents in
[theories/asymmetric-tensor-fork](../theories/asymmetric-tensor-fork/): `LEDGER.md` (what the kept postulates imply for
each new eval, committed before the eval was read), `ROADMAP.md` (pack by pack: what a derivation would need, which
published theorem fences it, what could only be had as a postulate, how hard, and which measurement would kill it)
and `STRESS_TEST.md` (the protocol, what the reviewer found, what was withdrawn). The collaborator's own row,
`asymmetric-tensor`, was not touched.

What the night showed, in the fork's own words and the reviewer's:

- **Most of the distance to 100% can only be covered by importing.** Lovelock's theorem leaves the symmetric part no
  room to be a gravity other than Einstein's if it keeps four checkable properties, and the manuscripts already sit
  on that track; Damour, Deser and McCarthy leave the antisymmetric part no dynamics of its own from a curvature-like
  action (their own cure is a massive, short-ranged field); the fork takes it to be Maxwell's field with
  Maxwell's equations, by the author's statement and as a postulate. Gravity, dynamics, Lorentz tests and electromagnetism
  then pass, and every one of those passes is general relativity's, special relativity's or Maxwell's, marked so.
- **Two core concepts are contradicted by experiment as they stand.** A local deterministic medium fails the Bell
  tests (29.8σ, 65.3σ and 101σ on the three counted evals) and the two-photon experiments; an atom whose electron circulates with no
  s-state fails Stern–Gerlach, the Landé factors and the gyromagnetic ratio (g′ = 4/3 against 2). The ledger said so
  before the runs.
- **The one thing that is the model's own fails near home.** The tie a₀ = c²/(2πR_h) gives the fork MOND's galaxy
  passes with one number fewer; the same function fails the solar-system quadrupole at 8.4σ and the wide binaries.
- **On the board:** 27 firm passes, 26 of them another theory's physics or law by the manifest's own word and one its own and fitted to the data it passes; 13 counted failures; a description of 117 kbit against 79 for the untouched row, of whose 15 firm passes 13 are identical to the status quo's.
- **What the author could do that would count.** `ROADMAP.md` ends with the cheapest honest steps. The ones that
  could produce a pass of the model's own: one yield function tested against rotation curves, Cassini and wide
  binaries together; the model's vacuum non-linearity against the Euler–Heisenberg coefficient (light-by-light
  scattering, vacuum birefringence); a decision on the a₀(z) factor against Tully–Fisher data at redshift one to
  two. Each names the measurement that would refute it.

The review removed more than it added (the list is in `STRESS_TEST.md`): a gyromagnetic ratio of 2 obtained by a
borrowed assumption, a quantized Hall resistance without the exclusion principle, fourteen textbook cells typed in,
general relativity's cells typed again as "own code", a zero for the dark-energy density against the author's
printed value, and silence on the two nearby tests of its own law. Four of these came from the builder doing
what the lead's brief asked (fill the board, do not merely import, take the failures): the pressure was in the
instruction, and the protocol is what caught it.

## fluid4d: removing knobs

The owner asked for fluid4d to be improved by eliminating knobs, as a demonstration of how a unified theory
should be stress-tested. The procedure is in [theories/fluid4d](../theories/fluid4d/): `docs/KNOBS.md` (every number,
switch and borrowed module, and what each buys), `docs/REMOVALS.md` (one commit per removal, with the cells lost),
`LEDGER.md` (predictions before the new evals were read).

- **Removed:** the liquid-drop and matter borrows; two postulates and the Dirac form of a third; and the galaxy
  law, by a rule committed before the grid of variants was scored (keep it only if some variant with one dark
  component passes both the galaxy and the cosmology packs; none did; the whole grid, losers included, is in
  `derivations/`). The typed number of e-folds was replaced by a bracket computed from the measured amplitude.
- **Numbers:** by the final board's measure, version 0.4 against 0.5: parameters 18 → 4, declared choices among alternatives 4 → 0, own code 38.5 → 24.5 kbit, description 122.6 → 112.3 kbit (it now also borrows the tests it was made to answer, which the old version left blank), fitted or carried bits 403 → 83. Firm passes 30, none of them its own, before and after.
- **What is left** is general relativity and flat ΛCDM, borrowed and paid for; Starobinsky's tilt, declared his;
  Bohr's levels; and the statements that are the model's own, which are those of a local classical medium and
  fail: the Bell tests, GHZ, Stern–Gerlach, Zeeman, Barnett, photon antibunching, the Hong–Ou–Mandel dip. One
  open prediction differs from the field's expectation and is not testable tonight: no entanglement mediated by
  gravity. Of eighteen verdicts the ledger predicted, three were wrong, none in direction.
- **In the reviewer's words**, which the lead accepts: "The row no longer contradicts itself and no longer claims
  anything it does not have. That is the result of 'eliminate knobs': the elegant version is the status quo
  read as a fluid, plus failures."

What this demonstrates about stress-testing a unified theory is the procedure, not the row: write down every knob
and what it buys; remove one at a time by a rule fixed before the numbers are read; keep the failed variants;
write the predictions for new measurements before opening them; let someone who did not build the row read
every commit; and count as the theory's own only what is neither borrowed, nor another theory's law under a new
name, nor changed after the data were seen. On that count fluid4d has nothing, and the page says so.

## What the reviewers caught

Two reviewers read everything as it landed and built nothing; a third helper wrote toy entries to mislead the new
measures; two cold readers were shown only the pictures of the page. What they found, in the order of what it
cost. Their own reports are [review/REPORT-3-evals.md](../review/REPORT-3-evals.md),
[review/REPORT-3-theories.md](../review/REPORT-3-theories.md) and the third-session section of
[redteam/README.md](../redteam/README.md).

**Against the two rows built here.**

- *A misreading of the collaborator's cosmology, kept for a session.* The second session read his universe as
  static and gave the fork T(z) = T₀ for the microwave background in the past, a 53σ failure that journal/0007
  reported as a failure of the model. His text describes a coasting expansion (R_h = ct). The fork now answers
  T₀(1 + z), the status quo's statement; the cell is listed under `changed_after_data`, flagged, declared the
  status quo's physics, and is not a pass that could have failed. journal/0007 carries a dated footnote.
- *Retyping to look less borrowed.* The fork's builder typed general relativity's two-body result into the fork's
  own files, which left its "imported share" at 0.28 by the first definition with no change in what was imported.
  The cells were reverted to borrows and the measure was changed so that retyping no longer pays: on the
  final board the fork's trace is voided by a consistency test (a cell declared borrowed whose trace shows
  no borrowed line) and the page prints the borrowed share of its description instead, 61%.
- *Silence next to its own law.* The fork's one contribution is the collaborator's tie a₀ = c²/(2πR_h) inside
  MOND's interpolating function. Two evals that arrived during the night test that function near home (the
  quadrupole it induces in the solar system; wide binaries). The fork had declined both from a refusal list
  written before they existed while keeping its galaxy passes. It now answers both, ledger first, and fails
  both (8.4σ; 16σ against one of the two analyses of the binaries).
- *A failure charged to the author by inference.* The fork answered "zero" for the density of dark energy where
  the collaborator prints Λ = 2/R_h². It now abstains, and his number (Ω_Λ = 2/3: about 1σ from the eval's
  target, 2.5σ from Planck's own value, and in conflict with his coasting law, which has no cosmological
  term) is one line in two READMEs, not a cell.
- *fluid4d keeping a pass and skipping its twin failure.* Its own ledger says a classical wave gives coincidences
  behind a beam splitter where single photons give none. Two evals from raw photon counts test exactly that. It
  had no cell on either and kept its pass on delayed choice. It now fails both (389σ and 9,340σ), and its
  refusals carry the ledger's reasons instead of the harness's stock phrase.
- *The headline put the fork first among all alternatives.* On the mean over sectors the fork stood above
  ΛCDM taken alone, because sectors had been attached to it by postulate and because failing answers still
  earn closeness. None of the lead was its own. (The mean over sectors had been the same reviewer's proposal
  two hours earlier, against pooling by packs; his report says so.) The mean has since left the page, and
  rows are ordered by their own passes.
- *A chart that led with the collaborator's row.* The first "Elegance" chart counted passes by a row's own code
  and drew the frontier through rows that had typed general relativity's null tests in the fewest bytes; his
  row was the last before the status quo, with 12 of its 14 passes identical to the status quo's. The axis now
  counts only answers that differ from the status quo's.
- *Badges that flattered.* A count of typed refusals was titled "most honest"; fluid4d was runner-up for "least
  science fiction" because most rows had not stated stances. Rows built here are no longer eligible for a badge
  that reads as praise.

**Against the evals.**

- Seven evals whose targets were all one-sided limits turned by us into Gaussians centred on the status quo's
  answer are shown, not counted; two of them had been counted since the first session.
- A four-case version of the muonic Lamb shift that passed, drafted after a six-case version that did not, was
  withdrawn before commit; the six cases stand.
- Evals in which a label told identical questions apart were rebuilt to one case per question.
- Where the status quo's verdict turned on a choice the error model did not contain (which calorie; which of
  two printed values), the eval is shown, not counted. The thermal pack would have entered the means with one
  relation asked twice; it stays a preview.
- For about thirty evals "the error model was fixed before any theory answered" rests on the builder's word:
  eval and first answers went into one commit. Later builders made a separate `red:` commit.
- Whether an eval is counted has, tonight, tracked the status quo's verdict more often than chance; the page
  prints the shown-not-counted tally beside every counted one.
- A static-universe row was given H₀ = 70 from a figure caption and became, for forty minutes, the only
  theory "beyond the status quo", through the Hubble tension. It abstains again.

**Against the new measures.** Each of these was a way to look short, own or unified without being so.

- A formula kept in a docstring and evaluated at run time; then a bare string in the middle of a module; then
  a comment in a config file; then a formula in a text parameter; then a two-line shell script with its
  program in comments; then a program in the third word of the command line; then a build step that copies
  the program from a directory the charge did not look at. The description length now charges exactly the
  text that `./pe skeleton` runs, every non-Python file whole, the command line, and a built row's whole
  directory.
- A trace forged by the row that reports it: ownership of an answer can now be taken away by a trace and
  never granted. A row that declares its borrows once at the top of its manifest and forges its trace is
  still believed; a test that re-asks with every lender function replaced by an error catches it
  (redteam/lender_knockout.py: 0 of 22 answers survive) and is not yet part of the board.
- One small interpreter running formulas kept as data showed 100% of its lines "shared between sectors". Code
  compiled from strings is now labelled by the tracer and the number withheld.
- Answers copied from the status quo and shifted in a late digit were "not identical". Two answers within a
  tenth of the measurement error are now the same answer. A shift chosen to sit just outside that gets
  through; what catches the copy is its text (compressed against the status quo's, the copies are 7–8% new;
  the lowest real row is 47%), and that test is a script, not yet a column.
- Digits assembled from one-digit numbers cost no knob bits; four or more numbers in one call now charge them.
  Horner's rule on the digits still costs nothing.
- TeX Live, installed with the operating system, ships the atomic mass table; the sandbox could read it. The
  system's shared data are now hidden from theories and from build steps.
- The sector mean pooled bits, so one pack was the whole sector; string theory was shown needing less unseen
  universe than fluid4d for the same borrowed cosmology; a transitive borrow was charged as the whole status
  quo. All three changed.

The tester's own summary is the right one: *each repair raises the price; none makes description length,
imported share or shared lines safe to rank by. What held against every fixture: the sandbox, the compressed
size of what a row can read, behaviour under a change of files, and a person reading.*

**By the cold readers.** The first could not find a headline (the findings box was empty while being
rewritten) and could not tell "selected" from anything; the page now computes its headline when the
hand-written one is stale and says "known beforehand". The second counted five different numbers for the
status quo on the first screens and found that fluid4d was folded out of sight and that no sentence anywhere
said what had happened to the two rows the repository was built around. There is now one number per row and a
box for those rows at the top.

**A regression the reviewers did not look for.** When the lepton module began to read the measured W mass, the
status quo silently lost its W-mass cell (an eval that forbids that constant). The helper resyncing the parts
noticed. Constants now belong to the module that declares them, a forbidden one is withheld for that eval, and
two modules that read one relation in both directions are flagged as a pair.

## The final board, in the reviewers' and the lead's numbers

84 counted evals of 165; 130 theories, 16 off-the-shelf codes, 24 fixtures. The status quo: 23 passes of its own
(6 of them fits to the data they pass), 5 by a constant on null tests, 27 known beforehand, 55 firm passes on 72
answers. No other theory above 4. `mond` and `starobinsky-inflation` each pass one thing the status quo does
not. `fluid4d`: 30 firm passes, none its own. The fork: 27, one its own and in-sample. The collaborator's row:
15, one its own and in-sample, after the last rule of the night (a declaration on a fork holds for the identical
cell of its frozen parent; before it, the coasting-law cell counted as a second). `_patchwork`: 52, none its own.
`_nothing_happens`: 14. The sentences are in [scoreboard/FINDINGS.md](../scoreboard/FINDINGS.md), every number
that can be recomputed from the board checked by the second reviewer with his own script, and the wording
corrected on ten points, most of them
where the draft was kinder to the collaborator's row, to the fork or to the status quo than the board is.

## Process audit

What was supposed to happen, and what did.

- **Red before green.** Asked for; not enforced until the first reviewer found that eval and first answers
  had gone into one commit for most of the early evals. 42 of the 86 evals of the night have a red commit free
  of any theory; 44 do not. For those the order rests on the builder's word.
- **No number from memory.** Held for data: every typed number has its string as printed and a script that
  finds it in the source; the first reviewer re-read 29 sources, 8 on the rendered page, 17 in the text, and
  names 4 groups checked by machine only. Not held for formulas and citations: 53 theory rows still carry at least one "from memory" note in a manifest or module (a coefficient,
  a citation, a formula), each where it is used.
- **Predictions before evals, for the rows built here.** Held, with the weakness stated in the ledgers: the
  first entries were written before any new eval was read; late entries, for evals that arrived after a row's
  builder had finished, were written by someone who had read the eval, and say so.
- **Reviewers have the last word on the lead's rows.** Held. The lead overruled a reviewer once in the other
  direction (a cold reader's five numbers against the reviewer's exclusion of unprobed constants from the
  headline number) and the reviewer had offered that branch. One reviewer ruling went against changing a
  literature row's answer after data (Starobinsky's e-folds), at the lead's proposal.
- **One full run at the end.** Not quite. The board is one pass over every cell with probes, made by three
  processes between 20:51 and 22:03 PST while the last helpers were still committing; the rows
  changed during it (the parts of the status quo, fluid4d, the fork, the two evals that forbid a constant)
  were run again afterwards. The harness changed ten times during and after the pass, besides the page; the changes are in
  scoring and display, computed from the stored cells, except the withholding of forbidden constants (the
  cells it un-abstained, the W mass for the status quo, the Standard Model and the stapled fixture, were re-run)
  and the tracer's labels (the sharing numbers read both forms).
- **The same treatment for every row.** Found uneven ten times by the reviewers (limits counted for old
  evals and not for new; H₀ from a caption for one outsider; general relativity borrowed for some rows and
  retyped for others; the unseen share; a borrow charged by the syntax of a manifest; a constants rule that
  excepted the status quo; Kepler and the Moon test shown for fluid4d and declined for the fork; the frozen
  parent scored by a looser rule than its fork; identical answers counted as own code for rows not built
  here; fitted numbers refitted here for ΛCDM and left as published for outsiders) and evened nine times.
  The tenth is stated, not fixed: ΛCDM's numbers are refitted here on the
  scored data, so none of its cosmology passes is out of sample, while `timescape` (a number fixed in 2017)
  and the off-the-shelf `lib-astropy-cosmology` (Planck's 2018 numbers as shipped) pass the later supernova
  and BAO data out of sample.
- **Helpers that stopped.** One helper refused its brief (a red team described as building "cheats"); the
  job was rewritten as testing the harness's own metrics and done by another.

What the lead got wrong: the first brief for the fork asked it to "fill the board without merely importing",
which is an instruction to retype; the first version of every new measure shipped before anyone had tried to
fool it; the static-universe reading of the collaborator's model was the lead's, and it stood for a
session and a half: the second session's reviewer built a finding on it without opening the source, and
tonight's reviewer inherited it the same way until the fork's builder read the text. A reviewer's finding
that rests on a sentence about a source is not checked until someone opens the source.

## What remains open

- **No counted eval needs two sectors in one calculation**, so nothing on the board can reward a unified
  theory. The white-dwarf slot still has no data. Jupiter's oblateness could be such an eval for a row that
  computes an equation of state and gravity together; the status quo postulates the interior.
- **The measures can be fooled** by a row built to fool them (a forged trace with top-level borrows; a chosen
  late-digit shift; digits by Horner's rule). The two tests that catch these, the lender knock-out and the
  copy test, are scripts in redteam/, not columns.
- **Compiled rows** are charged whole and not checked by the run; a `measured` parameter in a manifest reaches
  every module whatever the eval forbids.
- **Thermal, matter and devices are previews.** The age of electricity has four counted evals and the status
  quo's passes there were all known beforehand; computing has none. The folders hold no table of a device
  with the source's own errors.
- **53 theory rows carry something typed from memory** (a coefficient, a citation, a formula), marked where it is used.
- **The collaborator's row is frozen at session one.** Two sharp statements of his are not scored anywhere:
  Ω_Λ = 2/3, and the decision on the a₀(z) factor. Both are in the fork's README for him.
- **Data wished for** is in [docs/DATA_WISHLIST.md](../docs/DATA_WISHLIST.md); what each upload folder was
  used for, and what in it was not opened, is in [docs/UPLOADS_COVERAGE.md](../docs/UPLOADS_COVERAGE.md).
