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

**Counted and uncounted evals.** An eval marked `counts: false` is shown but not
summed into a theory's totals, because another eval already counts its data.

## 3. How was the answer produced? — metadata and probes

Accuracy alone cannot tell a theory from a table of answers. These can:

| measure | how it is obtained | what it exposes |
|---|---|---|
| **knob bits** | 3.32 bits per significant digit of every numeric literal in the theory's files and of every declared parameter | hard-coded results, hidden fits |
| **elasticities** (jitter probe) | the harness scales one input by 1.001 and 1.002 and watches the outputs | a lookup table is `dead` or `brittle`; a real theory is `smooth`, and its exponent (d ln v / d ln M = 0.5 or 0.25) is physics you can compare |
| **GDF** (generalized degrees of freedom) | for evals with calibration data, the harness perturbs that data and measures trace(∂prediction/∂data) | how many numbers were fitted at run time, whatever the manifest says |
| **off-grid questions** | the eval asks about objects that were never measured (unscored) | a table cannot answer them |
| **determinism** | the same question twice | noise |
| **constants in** | the harness hands out only the constants listed in `theory.yaml`; evals that ask for a constant refuse theories that consume it | circular "derivations" |
| **declared parameters** | `theory.yaml`, each marked fitted / postulated / measured / derived | the theory's own account, to compare with the measured ones |
| **source size** | bytes and gzip bytes, by language | complexity |
| **time** | seconds inside the theory | performance |

## One number: net bits

    net bits = gained bits − knob bits − 10 × GDF

It is a crude description-length balance: what the theory explains minus what it
had to be told. Noise is near zero because it explains nothing. The oracle is
negative because it carries every digit it reproduces. A fit with a free number
per data point is near zero. A short theory that reproduces many precise
measurements is at the top. That maximum is the goldilocks zone between
memorizing and saying nothing.

Its limits: literal counting is a heuristic; bits from different evals are added
as if independent; 10 bits per fitted number is a convention. Read the columns,
not only the total.
