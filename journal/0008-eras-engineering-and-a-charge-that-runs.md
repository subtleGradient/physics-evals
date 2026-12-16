# 0008 — Eras, engineering rows, and a charge that runs

Third session, one evening and part of a night. The owner left about thirty-five new folders of
papers and data (gamma spectra, gluons and jets, muons, glueballs, the classic tabletop
experiments, Bell tests, optical constants, the original papers from Newton's time to Einstein's)
and asked for: evals from them; the theories they name as rows (outsider theories of everything,
modified gravity, quantum-gravity programmes, torsion and continuum models, alternative
cosmologies, the hydrino, Geometric Unity); engineering, game and fluid-dynamics libraries as
rows; one complexity score that punishes a row for merely incorporating other theories; a table
of what each theory claims about the untested (faster than light? how many dimensions? how much
of the universe unseen?); playful badges; evals by age of discovery; and more work on the two
rows built here, his own model `fluid4d` and the fork of his collaborator's model, with the
question "what would it take to approach 100% without giving up the core and without importing".

## What was built

In numbers: 79 evals became 158 (52 counted became 105), 9 packs became 14, and 64 theories
became 155, of which 68 are historical rivals, 15 are engineering libraries and 12 are parts of
the status quo. About ninety rows of typed numbers were re-read against their pages by someone
other than the person who typed them.

- **Four new packs and a fifth brought to life.** `quantum` (Bell tests with atoms and photons,
  a four-photon GHZ test, collapse radiation, photon counting), `electromagnetism` (fourteen
  classics from Cavendish's inverse-square test of 1773 to the quantum Hall resistance),
  `mechanics` (the Principia's third law, the Moon test, sound in air, Cavendish's Earth),
  `radiation` (gamma spectroscopy with germanium detectors, K-alpha lines, alpha-decay
  half-lives). `cross`, which held one empty slot, has two counted evals. Every older pack grew.
- **A historical rival for each classic**, typed from the original paper where the uploads have
  it: the theory that was the status quo before the experiment. Each classic eval fails somebody.
- **Outsider and programme rows** from the uploads, each with a claims block and a statement of
  what it borrows: quantized inertia, the spectral standard model of 2006, Dirac-Milne, the
  hydrino, E8, Diósi-Penrose and two CSL rows, the Wolfram model, Geometric Unity, timescape,
  MOG, AeST, a static plasma universe, Einstein-Cartan, teleparallel gravity, causal sets,
  causal dynamical triangulations, three superfluid-vacuum models, swampland quintessence,
  pilot waves, superdeterminism, local hidden variables.
- **Fifteen engineering rows** (`eng-*`): CAMB, astropy, REBOUND, REBOUNDx, MuJoCo, pymunk, QuTiP,
  PySCF, Pythia, CoolProp, IAPWS-97, Peng-Robinson, py-pde, xraylib, radioactivedecay. They run
  outside the sandbox, are flagged `library`, are charged nothing and win nothing. They are
  there to check implementations.
- **The page**: a short table that opens it (the status quo, the two rows built here, their
  control), one chart (firm passes against description length), badges, one row per main theory
  with a switch for all, five era columns, a cross-sector column, the claims table.

## The cost axis, and the hour in which it could be gamed

The second session ended with a cost axis that charged numbers ("bits told"). Importing general
relativity, which has no fitted number, was free, so a union of imports sat up and to the left
of the theories it was made of. The owner asked for exactly the opposite. The new axis is the
description length: the compressed size of everything a row runs, borrowed files included.

The first version charged a list of files and ran the row from its directory. The lead put it
on the page at once. A second reviewer, started an hour and a quarter later with the brief "try
to game it", sent eleven rows within four minutes that each gave an honest row's answer for a
fraction of its charge, and kept going for an hour:

| the trick | what it showed |
|---|---|
| code in a docstring, run with `exec(__doc__)`; code in the comments of a shell wrapper | "comments are style" is true only if the row cannot read them |
| a program in the manifest's `command`; the same cut into eight-character arguments | the manifest runs too |
| a build step that copies an uncharged file into its product; a product no build had made | a build could read the whole directory, and its product was trusted wherever it lay |
| one literal `borrow()` of a tiny file, one computed `borrow()` of the rest; a borrowed module that loads its lender's other modules | the sandbox opened the whole lender, the charge followed string literals |
| an SDK helper imported under a computed name | the same |
| numbers in parameter names; a value spelled in base-52 letters; a program spelled in the names of empty files; forty numbers as the modification times of forty empty files | anything that reaches the row can carry bits |
| a guess multiplied by (1 + 10⁻¹² x), then by x^(10⁻⁵) | a threshold without a meaning is a number to step over |
| a published law with its constant moved by a tenth | "not a copy" is not "told apart by the data" |
| any row declaring itself the status quo | the reference was whoever said so first |
| a row with no declared constant returning G and 3,438 nuclear masses | the sandbox granted `/usr`, and TeX Live keeps CODATA and a nuclear mass table under `/usr/share` |

No row on the board used any of them (the reviewer measured, for every row, the files it opens
against the files it is charged for: they agreed). The repair is one rule instead of thirty
patches: **run what is charged**. The harness no longer runs a row from its directory. It writes
a stage that holds exactly the charged text (the row's files with Python in canonical form, of
each lender only the files granted, of the SDK only the helpers named; copied, with one fixed
time stamp and two file modes), and the sandbox lets the row read the stage, the system's
programs and libraries, and nothing else. What is not charged is not there. Build products live
only in the harness's cache, keyed by a digest of what they were built from. The tricks are
kept as `tests/test_gaming.py`. Three limits are declared rather than fixed (docs/SCORING.md):
the numbers-told column does not see text in file names; the flag "this cell runs borrowed
code" is declared and checked by a script, not measured by the harness; `built_here` is a
declaration.

The lesson for the process is in PROCESS.md now: a reviewer is asked to game a new measure
before it is shown on the page, not after.

## The process, audited as it went

One reviewer ran from the first commit, as in the second session; a second was added for what
the first had no time for. What went wrong, in order:

| what went wrong | who caught it, how fast | change |
|---|---|---|
| The lead changed the solid marker and the row order to "passes not run from borrowed code". Retyping a published answer then counted as owning it, general relativity fell to 2 and the lead's own fork came first with 17 | the reviewer, in two minutes | reverted within ten; the count is kept in `scoreboard.json`, orders nothing, and after the cold readers is off the page |
| A helper's script edited a module of the fork in place for seven minutes while the lead built the page; the page showed the fork with a firm pass on weak lensing that no committed file gives | the reviewer | scripts work on scratch copies; helpers run with `--no-board`; only the lead builds the page |
| The helper on the fork found that the author's printed plateau law, read literally, passes the KiDS lensing eval firmly where the status quo fails: the fork's first own pass. Found after seeing the numbers. The lead ruled "adopt and flag"; the reviewer had already ruled "no change" (a reading nobody had made before tonight, which also fails binned SPARC at 10σ) | the two rulings crossed | the lead withdrew his; the table is in the fork's README and the question went to the author's list |
| The lead typed `git revert HEAD` in a tree where HEAD was the reviewer's commit | git refused (dirty tree) | a rule: never in a shared tree |
| The black-body eval's error was widened after a run, on the reviewer's own proposal | the reviewer, of himself | the eval is shown and not counted |
| The reviewer could compute what the fork's dark-energy cell would read before the cell was written | the reviewer said so first | the rule for the cell was fixed before the number existed; the eval names the row under `selected_for` |
| `fluid4d` was frozen and its maintainer released ten minutes before the reviewer showed that its one own postulate, read as the row writes it, fails Cassini's bound on the Sun's quadrupole | the reviewer | a new maintainer took the counted FAIL (below) |
| A rival cosmology (timescape) had been fitted jointly to a comparison its authors disclaim, which put its own stated answers in tension | the second reviewer, reading the row against the paper | refit; rule: no parameter is fitted on a cell answered with `stated: false` |
| Eras were filed by the year of the measurement scored: 91 of 107 counted evals fell after 1975 and one between 1930 and 1974 | the lead, on first seeing the page, two hours in | a second field, `discovered`; 8 / 11 / 16 / 25 / 45 on the final board |
| The complexity score was on the page for over an hour before anyone tried to game it | the second reviewer | the section above |
| A one-line edit of the page generator in the shared tree left it unimportable for half a minute while helpers were running | the lead | harness edits are made in a separate worktree and merged when its tests pass |

What the reviewers checked that was right: every number typed from a paper tonight (about ninety
rows of the typed-numbers file) was re-read against its page by someone else and found
identical; the three engineering findings were reproduced.

## Two cold readers

Before the final run the draft page was given to two readers who knew nothing about the project
and were told to look only at the pictures: a physicist as referee, and a founder who had
commissioned the work and wanted to know in two minutes whether his model was any good. They
agreed almost line for line, and neither finding had been seen by the lead or by either
reviewer, all of whom knew what the columns meant:

- the page used four near-synonyms for "own" (own firm passes the status quo lacks; passes not
  run from borrowed code; firm passes on answers of its own; closeness the row adds) and had no
  column for failures at all, so "36 firm passes, none of them its own, 5 counted failures"
  could not be checked against the table beside it (46 answers minus 36 passes is 10, not 5);
- the first number in each row was closeness, on which the two rows built here stood above
  ΛCDM, general relativity and the Standard Model, in green; the page said "read firm passes
  first" and led with the other;
- the pack cells of those rows were saturated green on answers that were all borrowed;
- on the chart the two rows were faint grey labels in a pile, and the eye went to everything
  else;
- the text said "lost ground", "now", "staple", "flagged" and "this session" to a reader who had
  no earlier board to compare with.

So the page now opens with five rows and seven numbers (answers, firm passes, of them its own,
fails, neither, out of scope, cost) for the status quo, `fluid4d`, its control `_patchwork`, the
fork and the collaborator's model as extracted; the same words head the columns of the big
table and the badges; firm passes lead and closeness is last; the pack cells show firm passes
out of the evals of the pack; and the rows built here are named on the chart in their own colour
with both numbers ("0 own, 36 in all"). The lesson is an old one: the people who built a page
cannot see it.

A second pair read the final page and the README. Every number they compared agreed: the first
screen, the badges, the first rows of the table, the README. They still found three wordings of
"its own" (under the table, in the glossary, in the chart's legend), no threshold for a pass or
a fail anywhere on the page, no rival in the short table to give 36 and 33 a scale, "3 better"
beside "0 its own" with no explanation, sentences that read as excuses ("which no local model
passes") or as progress ("from 26 firm passes to 36", where the share had fallen from 50% to
34%), and a page that said what had happened and not what to do next. The definition of "its
own" is now one text printed in four places; the short table has ΛCDM and string theory in it
and is sorted; the page opens with two sentences that end in what to do.

## Eras, and what they show

Each eval carries two years: when its effect was first established by measurement, and the year
of the measurement it scores. Filed by the first, the counted evals spread over the history of
physics (8 before 1800, 11 in the nineteenth century, 16 from 1900 to 1929, 25 from 1930 to 1974, 45 since), and the era columns can be read as history. Newton's row passes 4 of the 8 evals about effects
found before 1800 and 5 of the other 97. The status quo passes 6 of 8, 6 of 11, 8 of 16, 18 of
25 and 34 of 45; it does worst on 1900 to 1929, which is atomic physics, because an eval scores
today's measurement of the old effect and this repository's quantum electrodynamics is cut off
at a finite order. That is a statement about the implementation and is said on the page. Nearly all the dates are from
memory and say so; a history of nuclear and particle physics on the machine would let them cite
a page.

## Cross-sector evals: the board can now ask, and the answer is not yet informative

The second session ended with "no counted eval needs two sectors of physics in one calculation".
Three do now: the black-body spectrum of the microwave background (FIRAS: Planck's law and the
expansion together), Newton's constant read by a matter-wave interferometer (the Schrödinger
phase in a gravitational potential), and primordial helium (weak rates, nuclear statistics and
the expansion rate in one integration, done here by the status quo's own module and flagged
approximate). On all three the parts of the status quo are out of scope and the status quo
passes. None of them can tell a unified theory from the status quo: the matter-wave eval is
passed by any theory with universal coupling, helium separates "a quarter" from "none" or
"double" and cannot reject one extra neutrino family, and FIRAS is failed only by rows that
fail elsewhere too. A white dwarf with a dynamical mass and a measured radius is still the
cleanest such test and still not on the machine.

## What the engineering rows found

They were asked for as rows; their use turned out to be as a second implementation.

- CAMB, given the status quo's own Ω_m and H₀, puts the acoustic angle 3.8σ from Planck's where
  the status quo's cell reads PASS. Taken apart by the second reviewer: 2.8σ of that is the
  0.06 eV neutrino CAMB adds by default, 0.7σ is like for like (the status quo's integration is
  0.02% off), 0.2σ is the status quo's own residual. The status quo's pass there is a fitted
  number restated, and is flagged so.
- astropy's Planck 2018 cosmology fails the distance ladder at 5.1σ. The status quo, with an H₀
  fitted as a compromise, is in tension at 3.9σ. That is the Hubble tension, found by running a
  library.
- The half-lives in ICRP-107 (through `radioactivedecay`) differ from the evaluated values the
  alpha-decay eval scores for ¹⁴⁶Sm (+52%) and ¹⁹⁰Pt (+31%). The eval's targets are the later
  evaluation; the README says so.
- REBOUND, REBOUNDx, QuTiP, py-pde, ERFA and Pythia reproduce the status quo's, general
  relativity's or Newton's answers with independent code. The game and robotics engines give
  Mercury no anomalous precession (and pymunk's integrator turns the orbit backwards at sixty
  steps per revolution); PySCF is within 0.001 to 0.05 eV and fails every atomic eval; Pythia's
  tuned strong coupling fails the measured one. Each of those is the calibration it should be.

## What the two rows built here came to

Both lost ground, and both are better described.

**`fluid4d` 0.5.** Postulates 11 → 7, parameters 18 (14 fitted) → 6 (3 fitted), nothing fitted at
run time, the atomic and nuclear imports dropped as out of scope. It now answers the Bell and
GHZ evals as what it is, a local classical field theory, and fails them. Late in the evening
the reviewer pointed out that its one postulate of its own, the law that gives galaxies their
flat rotation curves, is written as a real density sourced by the Newtonian field; near the Sun,
in the Galaxy's field, that density has a quadrupole, and Cassini bounds it. The row's own
calculation gives 2.6 × 10⁻²⁶ s⁻² against (3 ± 3) × 10⁻²⁷: a counted FAIL at 7.6σ with no free
number. On Gaia's wide binaries it agrees with neither published analysis (uncounted: the two
disagree with each other). On the distant discs of KMOS³ᴰ it passes marginally and is
contradicted by the rule its maintainer committed before seeing the numbers.
On the final run it answers 46 of the 105 counted evals: 36 firm passes, none of them its own,
5 fails.
The control is on its README's first screen: the fixture `_patchwork`, a staple of published
rows with no idea behind it, answers the same evals with one more firm pass and a shorter
description. The board does not tell them apart.

**`asymmetric-tensor-fork` 0.2.** The fork now carries only what the collaborator's model says
itself; what it used to borrow from general relativity is a separate row. The helper went to
the author's field equation and worked it out (`derivations/FIELD_EQUATION.md`, each result
checked by the reviewer): the printed equation vanishes identically on the antisymmetric part
of the tensor, so it contains no electromagnetism; with ten components it is linearised general
relativity; the scalar wave the author describes radiates a sixth of the power the binary pulsar
loses; the printed cosmological metric needs the full critical density where the author prints
two thirds; and near two bodies the printed tensor has no solution at second post-Newtonian
order.
On the final run it answers 52 of 105: 33 firm passes, 32 of them Newton's, Maxwell's,
Lorentz's, Bohr's or Einstein's answers by statements the model keeps and one the distance
ladder to which the author fitted his one number; none its own; 13 fails.
On Cassini's quadrupole the author's printed law (Newtonian inside the
solar system) passes where the fork's completion fails: on that eval the frozen original is
better than the fork, and the fork's README says so.

## What it would take

The owner's question was what it would take for these rows to approach 100% without giving up
their core and without importing. The two documents that answer it are
`theories/fluid4d/docs/WHAT_IT_WOULD_TAKE.md` and `theories/asymmetric-tensor-fork/docs/GAPS.md`
(with eighteen questions for the author in `QUESTIONS_FOR_THE_AUTHOR.md`). The fork's helper put
a number on it: with both open derivations, six new postulates, ten answers from the author and
the port of his nuclear scripts all going the model's way, the row reaches 56 of 105; the other
49 need general relativity's ten components, quantum mechanics, a matter era and an early
universe, quantum chromodynamics and the electroweak theory, each imported whole. By subject:

- **Quantum correlations.** A local field on spacetime cannot pass the Bell and GHZ cells,
  whatever it is made of. The continuum theory that does pass them is the pilot wave, whose
  "fluid" lives in configuration space and is non-local; adopting it is importing quantum
  mechanics whole. Any medium model has to say which of the three assumptions of Bell's theorem
  it gives up, and then compute a correlation.
- **Light as quanta.** A classical wave in a medium gives at least 1 for the coincidence ratio
  behind a beam splitter; a single emitter gives 0.02. FIRAS needs the quantum as a postulate: a
  classical continuum in equilibrium gives Rayleigh-Jeans.
- **The galaxy law inside the Galaxy.** A law that bends rotation curves at a₀ must say what
  the acceleration is measured against, and print its response at 10⁴ a₀, where Cassini looks,
  not only at a₀. Both rows fail there today.
- **Radiation from binaries.** Quadrupole, no dipole, two tensor polarisations, at Einstein's
  rate to a part in a thousand. The fork's scalar wave gives a sixth.
- **Matter.** Charge quantised and exactly neutral atoms (to 10⁻²¹), a proton stable beyond
  10³⁴ years, the fine-structure constant not drifting at 10⁻⁶ of the Hubble rate, helium's
  polarisability from two electrons. None of these is touched by either model.

That is not a list of gaps in an otherwise working theory. It is most of physics.

## Negative results worth keeping

- The board still has no row that adds a firm pass of its own to the status quo on a counted
  eval, except `mond` on the weak lensing of galaxies and `starobinsky-inflation` on the
  primordial tilt, as before.
- Expansion against a static universe is decided here by supernova time dilation (8σ with a
  holdout, 67σ on one number) and by nothing else; the two surface-brightness evals, one from
  each side's own reduction, are shown as a mirror pair and neither is counted.
- Minimal SU(5), parameter-free Diósi-Penrose collapse, white-noise CSL at Adler's rate, large
  extra dimensions at one TeV with n = 2, a linear dispersion of light at the Planck scale, a
  Brans-Dicke scalar with ω = 5 and the Lyttleton-Bondi charge excess each fail a counted eval
  by orders of magnitude, on counts or published values and not on quoted limits.
- Four evals of optical constants are shown and none is counted, because no file on the
  machine prints an uncertainty for them; the two photon-counting evals are shown and not
  counted because the record is bare histograms; the wide-binary evals are not counted because
  two reductions of one survey disagree. An eval that cannot be counted honestly is worth more
  shown than dropped.
- A double-slit fringe as a table is still not on the machine.

## What would change this

The top of `docs/DATA_WISHLIST.md`: Gaia wide binaries per binary; white dwarfs with dynamical
masses and measured radii; cluster profiles; Planck's binned spectra; nuclear rate tables for
the first minutes; rotation curves at redshift one to two and a half that reach the flat part;
gravity on quantum probes as numbers; black-body spectra with errors; an interference pattern as
a table.

## Open at the end

- The first reviewer's report ends with a dated line asking for two sentences of the findings to be
  reworded ("no row added since the last board has a firm pass of its own that the status quo
  lacks"; the Fizeau cell of `fluid4d` is the status quo's calculation retyped, not Fresnel's
  coefficient). Both are in the committed text (55fdbd8). The reviewers' sessions ended before
  they could read that commit, the list of the rows built here on the chart, or the last page;
  those are checked only by the lead.
- `mog-stvg` and the status quo carry no in-sample flag on SPARC cells whose parameters or
  priors were chosen on overlapping galaxies. No pass is involved. Left for the next session
  (docs/session3/fixer-2.md).
- The quantum-gravity programme rows neither answer nor decline the new cells of the Standard
  Model part; what they say there is their authors' statement to make.
- About twenty of the hundred and fifty claims blocks were read against a source; the rest are
  our reading, most from memory, and say so.
- Decisions that are the owner's: whether to send the collaborator the eighteen questions as
  they stand; whether to try another interpolating function in `fluid4d`'s galaxy law (one
  published function lies inside Cassini's bound; choosing it now would be a choice made after
  seeing the data and would have to be refitted to the rotation curves and charged); whether the
  mass that MOND leaves missing in clusters counts as "unseen", which decides two badges.
