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

## 3. How was the answer produced? — metadata and probes

Accuracy alone cannot tell a theory from a table of answers. These can:

| measure | how it is obtained | what it exposes |
|---|---|---|
| **knob bits** | The rule is *what a theory can read, it pays for*. The sandbox shows a theory only its run-time files. In those, every numeric literal costs 3.32 bits per significant digit (one-digit numbers are free); every declared parameter value costs its digits whatever its status; a file that is not readable source costs 8 bits per compressed byte; literals in borrowed modules are charged to the borrower. | hard-coded results, hidden fits, tables in odd places |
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
| `borrows:X` | the calculation is theory X's module, reused |
| `changed-after-data` | the theory's manifest lists this eval under `changed_after_data`: its answer here was changed after its score had been seen (for instance a misreading of a source corrected). The cell is never counted among passes that could have failed |
| `reads-own-text` | (row flag) the description length charges a theory for its code with comments and docstrings removed. `./pe skeleton` asks every Python theory again from a copy whose files have been reduced to exactly that (one case, drawn at random, of every eval it answered; the lenders' files reduced too; same sandbox); if an answer changes, and an exact copy does repeat it, the prose is part of the calculation: the row carries this flag and is charged for its files whole, comments and all. Until a row has been checked this way (or after its files change: the check records a hash of them), a list of suspicious words (`eval(`, `__doc__`, `open(` …) charges single files whole as a first line of defence; the fixture `_cheat_docstring` evades the word list and is caught by the run. Compiled and non-Python theories are not checked this way |
| `circular-pair` | a theory may read a measured constant in one module and be asked to predict it from another: the constant is then withheld from the process for that eval (the cell records `withheld_constants`), instead of the row being ruled out of the eval. When the two modules are one relation read in both directions (the status quo gets the W mass from the Fermi constant in one, and the muon lifetime, which is the Fermi constant, from the W mass in the other), both cells carry this flag, neither is a pass without caveat, and at most one of the two evals is counted |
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
too loose to test. The board answers with two axes (the Pareto panels at the top of
[index.html](../index.html); `scoreboard/economy.png` is the older picture):

- **vertical: closeness**, averaged over packs. Noise is at the bottom.
- **horizontal: bits the theory had to be told**: knob bits plus ten bits per number
  fitted at run time. A lookup table is far to the right.

The good corner is the upper left.

**What an alternative adds.** Many answers of an alternative theory are identical
to the status quo's (a modified gravity that reduces to Schwarzschild near the
Sun gives Einstein's perihelion). Such a cell cannot favour either. The first
table of the scoreboard therefore counts, for each theory, how many of its
answers are identical to the status quo's and, of those that differ, how many
get a better, the same or a worse verdict. The comparison is made on the answers
(same χ² against the data), not on who wrote the code: whether a module was
borrowed or retyped does not matter.

**Out of scope.** An eval a theory does not answer scores zero in every mean and is drawn
dark and hatched, never blank. A constant the theory consumes and the eval asks for is out
of scope for it too (an input is not a prediction). The parts of the status quo are rows of
their own (kind `status-quo-part`) so that the page shows which part earns which cells.

**What a row adds, as two numbers.** `distinct_breadth` ("closeness of the answers that
differ", the solid marker on the closeness panel) is the closeness over the row's own
answers that pass or are in tension on evals where the status quo is silent or gets a worse
verdict, not borrowed and without a qualifying flag. An answer is not the row's own if
it is identical to the status quo's; if its manifest declares it the status quo's calculation
at lower order (`same_physics_as`); or, for a row constructed in this repository
(`built_here: true`), if it is identical to the answer of a published theory outside its
lineage (each cell lists these twins). `distinct_firm_pass` ("own firm passes the status quo
lacks", the solid marker on the firm-pass panel) counts firm passes of the row's own on evals
that the status quo does not also pass firmly, on cells that are not borrowed and carry none
of the qualifying flags (marginal, in-sample, restated, implied, approximate, selected,
carries-answer, lookup-like, fits-many-numbers). Both were introduced by the second review,
after the first versions rewarded, in turn, borrowing, differing in the fourth decimal, and
differing by being wrong ([journal/0007](../journal/0007-out-of-scope-a-fork-and-what-unified-means.md)).

**A union is cheap.** A row that takes each sector from a different published theory costs
few bits and covers much. The fixture `_patchwork` does exactly that with no postulates; read
any row's position on the Pareto panels against it.

**Net bits** (gained bits − knob bits − 10 × numbers fitted) is kept as a
diagnostic. A negative value means a theory carries more than it explains, which
is how a table shows up. A large positive value mostly means the theory answers an
eval with many data points: bits are added per datum as if independent, so 2,500
nuclear masses reproduced to a per cent outweigh every precise single number on
the board, and a few hundred knob bits cannot offset that. It is not a ranking.
(The first version of this document called the top of that column "the goldilocks
zone". The independent review pointed out that it put a mass formula that fails
every eval second and visible-matter Newton ninth.)

## 4. The measures added in the third session, and what each cannot do

The page ([index.html](../index.html)) uses these words; the manifest keys and flags keep their older names.

**Known beforehand** (flag `selected`). An eval added by someone who already knew a theory's answer to it names that
theory in `selected_for`. A firm pass there is printed apart, as "28 (+27 known beforehand)", and is kept out of the
number, out of the chart and out of the order of the rows. A row inherits the mark when its answer is the same
answer: borrowed, declared the same physics or law, or equal (next paragraph).

**The same answer.** Two answers to one eval are the same if their chi-squared agree to one part in 10⁴, or, where
the answers are on record (evals of up to 200 numbers), if every number of one is within a tenth of the measurement's
error of the other. An answer shifted in a late digit is the same answer. This decides "identical to the status
quo's", twins among rows, and the inheritance of "known beforehand". On larger evals only the chi-squared test
applies, so a refit that moves the curve by less than the errors (`w0wa-cdm`, `chaplygin-gas` against ΛCDM) counts
as a different answer; the page says so beside their names.

**Passes of its own.** The one number printed for a row: firm passes, by the row's own code, not known beforehand and,
for every row other than the status quo and its parts, not the same answer as the status quo's. An answer is by the
row's own code when the cell does not declare a borrow, the trace (below) does not show most of the executed code in
borrowed files, and the manifest does not call it another row's physics (`same_physics_as`) or law (`same_law_as`).
For a row built here an answer equal to a published theory's is that theory's. A trace can take ownership away and
never grants it. A firm pass whose answer is one constant that no change of the question moved (flag `insensitive` or
`asserted-null`, or the same number for every case) is not in the number either: it is counted beside it as
"constant", for every row alike. Many evals are null tests, and the fixture `_nothing_happens`, which answers zero to
everything, passes them as well as general relativity does; a row that predicts an effect fails them, which is
what they are for. *Cannot do:* tell a derived number from a typed one on an eval of one number with no input
to vary; the fixture `_cheat_small_integers` passes single-number evals that way with no flag.

**Description length** (kilobits). The gzip size of what runs: the row's own files and, in full, every file of
another theory that it loads, each reduced to its executable text (Python: parsed and unparsed without docstrings and
comments; any other file, and any file of a row that is not Python, whole), plus its parameters (text parameters as
text), the numbers it fits at run time (10 bits each), declared choices among alternatives, opaque files whole, and
for a `lib-*` row the whole library. A row with a build step pays for every file in its directory. `./pe skeleton`
runs each Python row from exactly the charged text, its lenders' files reduced too, one random case per eval, and
flags `reads-own-text` when an answer changes. The constants of nature are free. *Cannot do:* compare a compiled row
fairly (its sources are charged whole, its product is trusted to come from them); see through arithmetic that lands
on a number; measure an idea rather than this implementation of it in this language.

**Imported** (a share). Of the code that ran for a row's passing answers on counted evals, the part that sits in
borrowed files plus the part in its own files that ran only for answers that are not its own (a published
calculation typed again imports as much as one borrowed). From the trace; where the trace saw none of the row's own
answers the page falls back on the borrowed share of the description length.

**Lines shared between sectors.** The share of a row's executed code that ran for passing answers *of its own* in
two or more areas of physics (gravitation; cosmos; quantum; electromagnetism; nuclear and particle; matter and heat).
It was meant as the mark of a unified theory. No row has it above zero. It can be forged by running formulas kept as
data through one interpreter; the tracer labels code that has no file and the share is then withheld. That label
also fires on code generated by libraries (numpy's dispatchers), so on the final board the share is withheld for
nearly every row; the bytes shared (`shared_bytes`), which are counted in any case, are zero for every theory. The
fixture `_cheat_top_level_borrow` shows 100 % by forging its trace.

**The trace** behind the last two is recorded by the SDK inside the theory's own process, for one question per
eval, in a fresh process, and kept only if the traced answer equals the scored one. It is a description of the
implementation reported by the party it describes. Rows not started as `python3 main.py` on the stock SDK loop are
not traced; a declared borrow with no borrowed line in its trace voids the row's numbers.

**Closeness, mean over sectors, and "of which its own".** A sector's closeness is the mean of its packs'; the
headline is the mean over sectors, so each area of physics has one vote. It is generous to wrong answers and counts
borrowed ones, so it is never printed without the part earned by the row's own answers that are not the status
quo's and do not fail. A pack enters with three counted evals; until then it is a preview.

**Unseen share.** The part of the cosmic energy budget that a theory's manifest says it needs and nobody has
observed directly (`invokes`), or the larger share of a lender whose cosmology or galaxy cells the row shows
(a part of the status quo excepted). **Stances** are what a theory says where no eval here decides. Neither is scored.

**Ages.** Every eval carries the age of the physics its measurement first decided (`era`), not the year of the best
data: newton (to 1800), electric (1800–1895), einstein (1895–1930), nuclear (1930–1975), modern (1975 on).

**Withheld constants and circular pairs.** See the flags table (`circular-pair`): a theory that reads a measured
constant in one module and is asked to predict it by another gets the question with the constant withheld.

The scoring tests of the third session ([redteam/README.md](../redteam/README.md)) and the reviewer's rounds
([review/REPORT-3-theories.md](../review/REPORT-3-theories.md)) list what was tried against each of these and what
still gets through.

