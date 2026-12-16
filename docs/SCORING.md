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
OUT_OF_SCOPE: the theory declined an eval it does not claim to cover (see *Scope* below).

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

**Scope.** A theory of gravity alone says nothing about nuclei, and that is not
the same silence as a theory of everything that cannot compute a nucleus. The
manifest may therefore declare what the theory claims to cover
(`scope: all`, or a list of packs, eval ids with wildcards and observables; see
[WRITING_A_THEORY.md](WRITING_A_THEORY.md)). When it does not, the scope is the set
of packs in which the theory answers at least one eval. An abstention on an eval
outside the scope is recorded as **OUT_OF_SCOPE**; an abstention inside it stays
ABSTAIN; an answer outside the scope is scored like any answer. Both OUT_OF_SCOPE
and ABSTAIN count as zero in closeness (the denominator is every counted eval),
so the grade does not change; what changes is the reading of the board. Each
theory's **coverage** is the share of the counted evals inside its scope and the
share it answered. Pictures draw an out-of-scope cell purple-grey and an
abstention light grey ("no answer"); the tables list both counts. The split of
the status quo into `general-relativity` and `standard-model` shows what the
cells mean: each is identical to the status quo inside its scope and out of scope
elsewhere, and neither covers the whole board.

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
| `reads-own-source` | the answers change when the theory is run from a copy of its directory with every comment and docstring removed: numbers in prose were data (harness/run.py, probe_stripped_source; Python sources only, compiled theories are not probed) |
| `fits-many-numbers` | draws at least as many independent numbers from the calibration data as the probe can count |
| `rough-response`, `nondeterministic` | response not proportional to the step; different answers to the same question |
| `borrows:X` | the calculation is theory X's module, reused |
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
too loose to test. The board answers with two axes (`scoreboard/economy.png`):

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

**Net bits** (gained bits − knob bits − 10 × numbers fitted) is kept as a
diagnostic. A negative value means a theory carries more than it explains, which
is how a table shows up. A large positive value mostly means the theory answers an
eval with many data points: bits are added per datum as if independent, so 2,500
nuclear masses reproduced to a per cent outweigh every precise single number on
the board, and a few hundred knob bits cannot offset that. It is not a ranking.
(The first version of this document called the top of that column "the goldilocks
zone". The independent review pointed out that it put a mass formula that fails
every eval second and visible-matter Newton ninth.)
