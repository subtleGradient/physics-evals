# Scoring and metadata

Every cell of the scoreboard answers three separate questions.

## 1. How close? — closeness

For each measured number the eval declares an ignorance prior of width *W* (what
you would guess knowing only the kind of quantity). A measurement with error σ
carries `log2(W/σ)` bits. A prediction with residual *r* reproduces
`clip(log2(W/|r|), 0, log2(W/σ))` of them. From both we subtract the number a
random draw from the prior would reproduce on average. Then

    closeness = Σ gained bits / Σ available bits.

- noise ≈ 0%; the data themselves = 100%; a confident miss can be negative;
- it is graded: getting hydrogen to four digits when the data have ten is 40%,
  not zero, and the fifth digit shows up as progress;
- it ignores correlations and the theory's stated uncertainty. It is a progress
  bar, not a verdict.

A `loguniform` prior means residuals, and χ², are taken in log10. For a theory
that is off by a large factor the χ² is then not the linear one.

## 2. Is it excluded? — tension

χ² with the eval's covariance (published errors, correlated systematics, nuisance
offsets profiled where the eval says so). The verdict is **strict**: it takes the
prediction as exact. The rule is per eval:

| rule in `eval.yaml` | PASS | TENSION | FAIL |
|---|---|---|---|
| `p_min: 0.0027` (default) | p ≥ 0.0027 (3σ) | 3σ – 5σ | > 5σ |
| `chi2_per_dof_max: x` (indicative error models) | χ²/dof ≤ x | ≤ 2x | > 2x |
| the same with `statistic: median_case` | median over cases of χ²/n ≤ x | ≤ 2x | > 2x |

The median-over-cases band is for datasets whose case-level errors have a heavy
tail (a fifth of the SPARC galaxies carry two thirds of the pooled χ², and no
smooth model of any kind reaches a pooled χ²/dof of 2 there). The pooled χ² is
still reported and still ranks theories.

ABSTAIN: the theory declined. ERROR: malformed, late or circular answers.

**Within its own ±.** A theory may return its own 1σ uncertainty. The verdict is
then computed a second time with that uncertainty added, and reported together
with the **vagueness**: the share of the measurement's bits that the stated
uncertainty declines to predict. "FAIL · within its own ±: PASS (vagueness 8%)"
is an honest approximation. "within its own ±: PASS (vagueness 90%)" has said
almost nothing. A large error bar is never a way to pass unnoticed.

**Δχ² against the best.** A goodness-of-fit verdict on a large dataset dilutes
the difference between two theories that both fit. The per-eval tables therefore
also give each theory's χ² minus the lowest χ² among the real theories. On the
Pantheon+ supernovae an empty universe passes absolutely and loses to ΛCDM by
Δχ² ≈ 48; both statements are on the board.

**Holdout.** Scores are also reported on a fixed pseudo-random share of cases
that parameter fits must not use (`./pe dev-data EVAL` prints the rest).

**Marginal.** A verdict is marked marginal, and a marginal PASS is not counted as
a pass, when the held-out cases give a different verdict, or when a
median-over-cases statistic has a bootstrap interval that straddles its band
edge. (The independent review found fluid4d at PASS and the status quo at TENSION
on rotation curves with medians of 1.83 and 2.11 against an edge of 2.0, and all
three contenders at TENSION on the holdout.)

**Counted and uncounted evals.** An eval marked `counts: false` is shown but not
summed into a theory's totals, because another eval already counts its data.

## Scope

A theory chooses the packs of physics it covers, and is judged within them (`harness/scope.py`, turn 5 part 2).

- **Claimed packs.** The packs in the manifest's `scope:`, and every pack in which the row answers at least one
  counted eval (an error counts as an answer; an abstention does not; an eval that is not counted claims nothing).
  Answering an eval of a pack covers the pack: a theory cannot answer the easy evals of a category and leave the hard
  ones, entanglement for instance, as "out of scope". The rule is the same for every row, which also settles
  `scope: []` with answers (the packs it answers are its scope), and it cannot be gamed by writing a narrow `scope:`.
  The cost is that a row whose idea reaches into one or two evals of a large pack owns the whole pack; such packs are
  marked "claimed by answering" (a star) wherever they are shown, and the remedy is the row's: claim the pack and
  face it, or abstain there.
- **States.** Every counted eval of a claimed pack is in one state:

  | state | when | on the strict side |
  |---|---|---|
  | firm pass | PASS, not marginal | a pass |
  | neither | marginal PASS, TENSION, PARTIAL, ERROR | not a pass |
  | FAIL | FAIL | a fail: the theory is wrong there |
  | TODO | abstention whose reason starts with `todo:` | a fail: owned and acknowledged, unfinished |
  | owned gap | any other abstention | a fail: owned, unfinished |
  | not run | no result for the pair, or `library not installed` | not a pass; not the theory's doing |

  A counted eval outside the claimed packs is **out of scope**: neutral, it counts neither for nor against the row.
  A `todo:` abstention outside the claimed packs is ordinary out of scope: a TODO does not claim a pack.
- **Numbers.** *Pass share* = firm passes / counted evals in scope (TODO, gaps and not run all count against it);
  *own share* = firm passes of the row's own / counted evals in scope; *fail share* = FAIL / counted evals in scope;
  *owned failures* = FAIL + TODO + gaps; *unfinished* = TODO + gaps + not run.
- **Its own, within scope.** A firm pass is the row's own unless it runs borrowed code, is identical to the answer of a
  blessed row (or, for a row built here, a published row, or cannot be told apart from one by the eval's data), is
  declared a lower-order copy of another row's calculation, or carries a flag that it could not have failed
  (in-sample, restated, implied, approximate, selected, carries-answer, lookup-like, fits-many-numbers, insensitive).
  An answer repeated by a row that extends this row (`extends:`) does not take it away: general relativity keeps
  Mercury when ΛCDM, which extends it, gives the same number. (This differs from *adds*, below: a pass that no
  other blessed row has.)
- **Unfinished evals are never charged to a theory.** Evals of a claimed pack that are shown but not counted, slots
  waiting for their data, and placeholders in `evals/PLANNED.yaml` (counted per pack from the `id` of each entry;
  a missing file is no placeholders) are drawn after each row's bar, in outline, and listed per pack above the bars.

**The charts.** Two panels against description length: the share of the evals in its scope that a theory passes firmly
(a ring at all its firm passes, a solid dot at its own; the frontier runs through the dots, among rows with five or more
counted evals in scope, so that a row passing its single eval is not alone at 100%), and the share it FAILs, drawn
downwards on a square-root scale. The area of each ring is the number of counted evals in the row's scope. A narrow
theory that does its corner well sits high in both panels; a broad theory with many fails sinks in the second; an
unfinished one sits low in the first and high in the second. Under them, one bar per row shows every state.
Engineering libraries are not drawn (they are not charged); fixtures are drawn as diamonds and are not on the frontier.

## 3. How was the answer produced? — metadata and probes

Accuracy alone cannot tell a theory from a table of answers. These can:

| measure | how it is obtained | what it exposes |
|---|---|---|
| **knob bits** | The rule is *what a theory can read, it pays for*. The sandbox shows a theory only its stage: its run-time files as they are charged (see 'Run what is charged' below). In those, every numeric literal costs 3.32 bits per significant digit (one-digit numbers are free); every declared parameter value costs its digits whatever its status; a file that is not readable source costs 8 bits per compressed byte; literals in borrowed modules are charged to the borrower. | hard-coded results, hidden fits, tables in odd places |
| **elasticities** (jitter probe) | the harness scales one input by a small random step and twice that step, and watches the outputs | a table is `brittle`; a real theory is `smooth`, and its exponent (d ln v / d ln M = 0.5 or 0.25) is physics you can compare |
| **off-grid questions** | the eval asks about objects that were never measured (unscored) | a table cannot answer them |
| **numbers fitted** (fit-rank probe) | for evals that offer calibration data, the scored question is asked again with that data perturbed, each time as the only question of a fresh process; the rank of the response counts the independent numbers the prediction draws from the data | fitting at run time, whatever the manifest says |
| **null handle** | a null eval has one input whose real value is the symmetric one; the eval states the response to it that kinematics dictates | a zero that is asserted rather than derived |
| **determinism** | the same question twice | noise |
| **constants in** | the harness hands out only the constants listed in `theory.yaml`; libraries of measured constants are hidden inside the sandbox; evals that ask for a constant refuse theories that consume it | circular "derivations" |
| **declared parameters** | `theory.yaml`, each marked fitted / postulated / measured / derived | the theory's own account, to compare with the measured ones |
| **source size** | bytes and gzip bytes, by language | complexity; also numbers assembled at run time, which the literal scan cannot see |
| **time** | seconds inside the theory | performance |

Flags on a cell:

| flag | meaning |
|---|---|
| `lookup-like` | answers the measured questions but not their perturbed neighbours or the off-grid ones |
| `insensitive` | responds to none of the probed inputs; may be an honest constant |
| `asserted-null` | passes a null test without the response to the handle that a derivation would show |
| `fits-many-numbers` | draws at least as many independent numbers from the calibration data as the probe can count |
| `rough-response`, `nondeterministic` | response not proportional to the step; different answers to the same question |
| `discontinuous` | walking from one measured question to another through questions nobody measured, the answer jumps, and the jump does not shrink when the step is cut (six halvings): a table answered by nearest neighbour, even with a faked smooth response that passes the jitter probe |
| `order-dependent` | the same measured questions, asked of a fresh process in another order, get other answers: the answer depends on the position of the question in the session, not on the question |
| `matches-measurement` | half or more of the answered numbers (non-zero, non-integer targets) equal the measured central values to a thousandth of their error bars (measurement and the theory's own stated uncertainty combined). An honest prediction misses a measurement by about its error, because the measurement does; it lands this close once in a thousand. Catches copied numbers on evals with nothing to perturb, which the literal scan misses when the digits are spelled out of literals |
| `borrows:X` | the calculation is theory X's module, reused |
| `selected` | the eval was added by someone who knew this theory's answer to it (the eval's `selected_for` names the theory): the cell is a place to check a claim, and a pass there is not counted among the passes that could have failed |
| `carries-answer` | on an eval with at most 12 scored numbers, a literal of four or more digits or a declared parameter value that the theory can read equals a scored number to the literal's own precision (`./pe scan` lists them, with matches that need a unit prefix). A fitted parameter is supposed to match: the cell is then a restatement. Otherwise read the source |
| `in-sample` | a parameter of the theory was fitted to this eval (its `fitted_on` names it); read the holdout column |
| `restated` | as many numbers were fitted to this eval as it has data, or the manifest says the answer restates it: the cell cannot fail and is not counted as a firm pass |
| `implied` | the answer is a consequence worked out in this repository; the theory's author never printed it (manifest: `stated: false`) |
| `circular`, `unsandboxed` | consumes what it is asked to predict; ran without the sandbox |

A verdict of **PARTIAL** means the theory answered only some cases of the eval
and passes on those. It is not counted as a pass: otherwise a theory could
answer the one case it knows.

What the probes cannot do: tell a smooth table from a theory. Only description
length can, which is why everything readable is charged. A passed null test is
weak evidence on its own; it is the cheapest guess. See [../redteam/](../redteam/)
for the attempts that shaped these rules.

## Memorizing against saying nothing: two axes

The owner's question is where a theory sits between memorizing results and being
too loose to test. The board answers with two axes (the scope panels at the top of
[index.html](../index.html); `scoreboard/economy.png` is the older picture):

- **vertical: firm passes within the theory's own scope** (and, in the second panel, fails). Noise is at the bottom.
- **horizontal: description length** of everything the row runs (below). A lookup table is far to the right.

The good corner is the upper left.

**What an alternative adds.** Many answers of an alternative theory are identical
to a blessed row's (a modified gravity that reduces to Schwarzschild near the
Sun gives Einstein's perihelion). Such a cell cannot favour either. The first
table of the scoreboard therefore counts, for each theory, how many of its
answers are identical to a blessed row's (for a blessed row: another blessed row's) and, of those that differ, how many
get a better, the same or a worse verdict. The comparison is made on the answers
(same χ² against the data), not on who wrote the code: whether a module was
borrowed or retyped does not matter.

**Out of scope.** An eval a theory does not answer scores zero in every closeness mean (a measure of breadth). On
the scope charts and tables it is neutral outside the packs the theory claims, drawn light grey, and inside them an
owned gap (dark hatching) or a TODO (red stripes), counted as a fail on the strict side ('Scope', above). A constant
the theory consumes and the eval asks for is not a prediction of it either.

**What a row adds, as two numbers.** `distinct_breadth` ("closeness it adds", a column of
the table of theories) is the closeness over the row's own
answers that pass or are in tension on evals where every other blessed row is silent or gets a worse
verdict, not borrowed and without a qualifying flag. An answer is not the row's own if
it is identical to a blessed row's; if its manifest declares it another row's calculation
at lower order (`same_physics_as`); or, for a row constructed in this repository
(`built_here: true`), if it is identical to the answer of a published theory outside its
lineage (each cell lists these twins). `distinct_firm_pass` ("adds: firm passes no other blessed row
has", the solid marker of the earlier all-evals chart) counts firm passes of the row's own on evals
that no other blessed row also passes firmly, on cells that are not borrowed and carry none
of the qualifying flags (marginal, in-sample, restated, implied, approximate, selected,
carries-answer, lookup-like, fits-many-numbers). Both were introduced by the second review,
after the first versions rewarded, in turn, borrowing, differing in the fourth decimal, and
differing by being wrong ([journal/0007](../journal/0007-out-of-scope-a-fork-and-what-unified-means.md)).

**A union is cheap.** A row that takes each sector from a different published theory costs
few bits and covers much. Such a row is not allowed on the board: a row may borrow only from a row it
extends ([DECOMPOSITION.md](DECOMPOSITION.md)), and the fixture `_patchwork`, which stapled the
sectors `fluid4d` once borrowed, was deleted with those borrows (turn 5).

**Description length: the one complexity score** (`harness/complexity.py`, third session). "Bits
told" charges numbers only, so importing general relativity, which has no fitted number, was
free, and a union of imports sat up and to the left of the theories it was made of. The cost
axis of the chart is now the description length of everything a row runs, in bits of
compressed text (gzip or xz, whichever is shorter):

- its own source. Python in canonical form (comments and docstrings removed, so that length
  measures content and not style); any other language as written; a build recipe; program text
  in the manifest's command;
- every file of another row that it is granted;
- the physics helpers of the SDK it names;
- its parameters (values, digits in their names, words at six bits a character) and declared
  charges;
- any file that is not readable source, at its compressed size.

A row that incorporates another theory, by borrowing or by retyping, pays what that theory
costs. **Imported** is shown two ways: by answers (identical to a blessed row's, a twin of a
published row, a lower order of another row's calculation, or run from borrowed code) and
by code. The solid dot on the charts is still only what is a row's own; for one commit it was
"passes not run from borrowed code", which rewarded retyping a published answer and put the
lead's own fork first, and the reviewer had it reverted within ten minutes.

**Run what is charged** (`harness/staging.py`). The first version of this measure charged a
list of files and ran the row from its directory, where it could read more than the list. The
second reviewer of the third session wrote eleven rows that gave an honest row's answer for a
fraction of its charge: code in a docstring run with `exec(__doc__)`, code in the comments of a
shell wrapper, a program in the manifest's `command`, a build step that copied an uncharged
file into its product, one literal `borrow()` of a tiny file to narrow the charge and a computed
one to load the rest, a borrowed module that loads its lender's other modules, an SDK helper
imported under a computed name, numbers carried in parameter names or spelled in letters, a
pre-compressed blob, and a guess multiplied by (1 + 1e-12 x) to escape the word
`insensitive`. They are kept as `tests/test_gaming.py`. The repair is one rule and not
eleven: the harness no longer runs a row from its directory. It writes a **stage** that holds
exactly the charged text (the row's files in the form they are charged in; of each lender only
the files granted, which are those the manifest lists, or those the source names in
`borrow("lender", "file")` calls closed under what those files import or name, or the whole
lender if it names none; of the SDK the protocol module and the helpers named), and the
sandbox lets the row read the stage and nothing else of the repository. What is not charged
is not there to be read. A build step runs in a copy that holds the run-time files and the
recipe only. The eleven rows now either fail to start or are charged like the honest row.

The same reviewer then attacked the repair. A program cut into eight-character command
arguments, digits in parameter names, a product left in the row's directory that no build had
made, a program spelled in the names of empty files, a guess with an elasticity just above the
"dead" threshold, and a published law with its constant moved by a tenth (not a retyped copy,
and not told apart from the original by the data) each still worked, and a row with no declared
constant could read the gravitational constant and a table of 3,438 nuclear masses from the
TeX installation under `/usr/share`. So: every command argument that is not a file of the row
is charged; parameter names are charged like values; products live only in the harness's own
cache, keyed by a digest of what they were built from; file names are compressed with the
contents; a response is "dead" if the measurement could not see it were the input doubled; a
row built here gets no credit for an answer that lies within three sigma of a published row's
answer under the eval's own errors ("not told apart"); and the sandbox grants the system's
programs and libraries but not its documents.

Known limits, stated so that nobody has to find them: the numbers-told column counts numbers
and does not see text smuggled in file names (the description length does); the flag that a
cell runs borrowed code is declared in the manifest and not measured by the harness (a script,
`review/audit3b_borrow_flags.py`, measures it and is run before every full run); `built_here`
is itself a declaration; a probe cannot tell a weak real dependence on an input from a token
one (a guess with an exponent of 0.06 on any input is "smooth"), so on one-number evals the
defence stays `selected_for` and a reader; the measure is of this implementation
and not of the theory in the abstract (a terse programmer looks more elegant than a verbose
one; canonical form and compression remove most of that, and what is left is the same for
every row written here); a compressor stronger than gzip and xz could still save a row a few
per cent on a blob it unpacks itself; taking the shorter of gzip and xz, which closed the
pre-compressed blob, also shortened the longest rows, because xz gains most on long text (the
status quo by 8%, the Standard Model part by 7%, the fork by 3%, `fluid4d` by 1%, against a
median change of +3% and +10 to 20% for the smallest rows, whose file names are now charged:
`review/out/audit3b_description_before_after.txt`), a change of the measure made on the same
night as the board and in favour of long rows, two of them built here; the system's programs and libraries are readable and
not charged, so the numerical libraries are free to every row (the libraries that carry
measured constants are hidden behind stubs); rows of kind `engineering` are not staged
or charged at all, and for that reason are never compared on this axis.

**Eras.** Each eval carries two years: `discovered`, when the effect it asks about was first
established by measurement, and `year`, of the measurement it scores. The page files an eval
under the first (a 2020 measurement of the Balmer lines belongs to 1885) and counts, for each
row, firm passes out of the counted evals of five eras (before 1800; 1800 to 1899; 1900 to
1929; 1930 to 1974; 1975 to today): how far through the history of discovery a theory gets.
Most dates are from memory and say so (`evals/ERAS.md`).

**Cross-sector evals.** Each eval lists the `sectors` its calculation needs (gravity,
electromagnetism, quantum, thermal, nuclear, particle, cosmology). It is cross-sector when they
span two of three domains: spacetime (gravity, cosmology), fields (electromagnetism, quantum,
nuclear, particle), statistical (thermal). Quantum with electromagnetism is one theory and not
a crossing; quanta with heat (the black-body spectrum), quantum matter in its own gravity (a
white dwarf), nuclei in an expanding universe (primordial abundances) are. Only such evals can
tell a unified theory from a union of sector theories.

**Claims.** A manifest's `claims:` block says what the theory holds about things no eval tests:
faster-than-light influence, the number of dimensions, whether entanglement is real, what it
needs to exist unseen and what share of the energy budget that is, and predictions that await a
measurement. They are declarations with sources, shown as a table, and they are not scored.

**Badges** are superlatives computed by fixed rules from the numbers (`harness/ledger.py`).
They rank on what a row adds, not on what it imports; fixtures, superseded drafts, parts of the
status quo and engineering libraries cannot win one.

**Engineering rows** (kind `engineering`) are installed professional libraries answering through
an adapter. They are implementations, not theories: they run outside the sandbox, their cells
are flagged `library`, their knowledge is not charged, and they win nothing. They check the
status quo's own implementation and show what off-the-shelf physics gets right and wrong.

**Net bits** (gained bits − knob bits − 10 × numbers fitted) is kept as a
diagnostic. A negative value means a theory carries more than it explains, which
is how a table shows up. A large positive value mostly means the theory answers an
eval with many data points: bits are added per datum as if independent, so 2,500
nuclear masses reproduced to a per cent outweigh every precise single number on
the board, and a few hundred knob bits cannot offset that. It is not a ranking.
(The first version of this document called the top of that column "the goldilocks
zone". The independent review pointed out that it put a mass formula that fails
every eval second and visible-matter Newton ninth.)
