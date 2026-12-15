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

A `loguniform` prior means residuals are taken in log10.

## 2. Is it excluded? — tension

χ² with the eval's covariance (published errors, correlated systematics, nuisance
offsets profiled where the eval says so), plus the theory's own `sigma` if it
states one. The verdict is per eval:

| rule in `eval.yaml` | PASS | TENSION | FAIL |
|---|---|---|---|
| `p_min: 0.0027` (default) | p ≥ 0.0027 (3σ) | 3σ – 5σ | > 5σ |
| `chi2_per_dof_max: x` (indicative error models) | χ²/dof ≤ x | ≤ 2x | > 2x |

ABSTAIN: the theory declined. ERROR: malformed, late or circular answers.
Scores are also reported on the `holdout` split (a fixed pseudo-random share of
cases that parameter fits must not use; `./pe dev-data EVAL` prints the rest).

## 3. How was the answer produced? — metadata and probes

Accuracy alone cannot tell a theory from a table of answers. These can:

| measure | how it is obtained | what it exposes |
|---|---|---|
| **knob bits** | 3.32 bits per significant digit of every numeric literal in the theory's files and of every declared parameter | hard-coded results, hidden fits |
| **elasticities** (jitter probe) | the harness scales one input by 1.001 and 1.002 and watches the outputs | a lookup table is `dead` or `brittle`; a real theory is `smooth`, and its exponent (d ln v / d ln M = 0.5 or 0.25) is physics you can compare |
| **GDF** (generalized degrees of freedom) | for evals with calibration data, the harness perturbs that data and measures trace(∂prediction/∂data) | how many numbers were fitted at run time, whatever the manifest says |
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
