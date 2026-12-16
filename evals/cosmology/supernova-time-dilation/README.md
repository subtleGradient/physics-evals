# cosmology/supernova-time-dilation

**Question.** Seen at redshift z, the light curve of a Type Ia supernova lasts (1 + z)^b times as long as
nearby. What is b?

**Why it is here.** Same physics as [supernova-spectral-aging](../supernova-spectral-aging/README.md), measured
another way and fifteen times more precisely: expansion says b = 1 exactly, a static universe with tired light
says b = 0.

**Data.** White et al. (Dark Energy Survey) 2024, arXiv:2406.05050: the widths of the light curves of 1504
supernovae at 0.1 ≲ z ≲ 1.2, each compared with a reference curve stacked from other supernovae observed at
the same rest-frame wavelengths. Result (abstract; Fig. 8): b = 1.003 ± 0.005 (stat) ± 0.010 (sys). The five
numbers typed are in `data/supernova-time-dilation/white2024.yaml` with their pages.

**What the theory sees.** The redshift range of the sample. It returns `stretch_exponent`; for a law that is
not a power of (1 + z), the mean logarithmic slope over the range. Two unscored questions ask for other ranges.

**Scoring.** One number, σ = 0.015: the paper's own "upper limit to the uncertainty", the linear sum of the
statistical error and of the upper bound on the systematic one (p.9). Decided before any theory was run.

**Why it counts beside the spectral eval.** Other supernovae (the Dark Energy Survey against ESSENCE, SNLS and earlier
searches), another instrument, another clock (the width of the light curve in a fixed rest-frame band against
the sequence of spectral features). The assumption they share is that distant supernovae are the same
objects as nearby ones.

**What is theory-laden** (full list in `eval.yaml`). The clock again: no drift of the mean intrinsic duration
with redshift; the paper's bound on such a drift is its systematic error. The survey is flux limited; the
paper argues the effect of that on b is small and gives no number. The reduced χ² of the fit is 1.44 and
the statistical error is not rescaled for it.

**Known weaknesses.** One fitted exponent: the per-supernova widths are a figure in the paper (Fig. 8) and were
not digitised, so there is no holdout and the inputs cannot be varied; an honest row is flagged
`insensitive` here. With one number and a prior of width 3, a random guess passes about 3% of the time.
The eval separates expansion from no expansion and nothing else; every expanding metric returns exactly 1.

**Who is favoured.** As for the spectral eval: all expanding models equally; `selected_for` names the rows
whose answers were known when the eval was added.

## First run (2026-12-16 UTC, no probes)

| theory | verdict | closeness | answer | σ |
|---|---|---|---|---|
| status-quo, milne, rh-ct | PASS | 100.0% | 1 (one answer, not three results) | 0.2 |
| tired-light | FAIL | −14.4% | 0 | 66.9 |
| lerner-static-euclidean | FAIL | −14.4% | 0 (our inference from its flux law; flagged implied) | 66.9 |
