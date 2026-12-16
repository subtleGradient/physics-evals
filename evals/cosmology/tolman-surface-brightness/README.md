# cosmology/tolman-surface-brightness (not counted)

**This eval is not a refutation of a static universe and must not be cited as one.** The supernova
time-dilation evals ([supernova-spectral-aging](../supernova-spectral-aging/README.md),
[supernova-time-dilation](../supernova-time-dilation/README.md)) carry that. This one shows what the Tolman
test can and cannot say with the numbers on this machine.

**Question.** Surface brightness, light per unit solid angle, does not depend on distance in a static
Euclidean space; with tired light it falls as (1 + z); in an expanding universe as (1 + z)⁴. Early-type
galaxies in three clusters at z = 0.76 to 0.92 are compared with nearby ones of the same linear radius. Their
mean surface brightness is fainter by 2.5 log₁₀(1 + z)ⁿ magnitudes. What is n?

**Data.** Lubin & Sandage 2001 (arXiv:astro-ph/0106566), Eq. 7: n = 2.59 ± 0.17 in R (one cluster) and
3.37 ± 0.13 in I (two clusters), with linear radii computed for q0 = 1/2. Neither 4 nor 1. The paper prints the
same measurement redone in three other geometries (2.28/3.06 for q0 = 0, 2.81/3.55 for q0 = 1, 1.61/2.27 with
a tired-light distance) and the evolution its population-synthesis models allow. Typed into
`data/tolman-surface-brightness/lubin_sandage2001.yaml` with pages; `check_typed_numbers.py` there ties the
numbers to one another.

**What the theory sees.** The redshifts, the distance the reduction assumed, the rule that converts a change
of assumed radius into a change of n (3.1 per dex, which reproduces the paper's three re-analyses to 0.12), and
the midpoint of the paper's evolution band. It returns, per band, the n that reduction would measure:
its own dimming law, minus the evolution it accepts, restated in the reduction's frame. A static row answers
in its own geometry and with its own statement about evolution.

**Scoring.** Two numbers, one covariance: the statistical errors, plus the evolution band as one systematic
fully correlated between the bands (σ = half-width/√3: 0.44 in R, 0.38 in I; ours). Fixed before any run.

**Why it is not counted** (settled with the reviewer audit-evals-a before any theory was run). The verdict is
set by the luminosity-evolution assumption and by the geometry used to turn angles into radii, not by the
photometry. Expansion predicts n = 4 − p; p is not measured; it comes from one population-synthesis code
whose best model misses these galaxies by 0.4 mag (p.18), and the paper's "10σ" against a static universe
comes from asserting p > 0.7. The comparison also assumes that galaxies do not change size. And the
measurement is one side of a dispute: Lerner, Falomo & Scarpa (arXiv:1405.0275) report constant ultraviolet
surface brightness of disc galaxies to z = 5 in a static geometry with no evolution (their Table 5: eight
matched pairs, weighted mean difference 0.027 ± 0.033 mag/arcsec²), and contest this paper's tired-light redo
and its local sample. **That table is the static side's own data set; it could be scored and is not scored
anywhere on this board.**

## Expected before any run, by hand

Written down before any theory was run against this eval.

- As told to the reviewer when the eval was proposed: expansion passes; a static universe lands near 3σ if it
  denies evolution and near 5σ if it accepts it.
- Arithmetic done after that message and before the red commit, with the covariance above: flat ΛCDM (radii
  about 0.1 dex larger than the reference) gives roughly 2.7 and 2.9 against 2.59 and 3.37; because the
  systematic is common to both bands, the difference between the bands is tested sharply, χ² ≈ 10 for 2
  numbers, a marginal pass near 2.7σ. Tired light with no evolution gives roughly 2.1 and 2.0, χ² ≈ 29, about
  5σ. With the systematic uncorrelated the same answers give χ² ≈ 1.6 and 12.7 (about 3σ). So the treatment
  of the band-to-band correlation moves the static rows between "tension" and "fail", which is one more reason
  the eval is not counted.

## The run (2026-12-16 UTC, with probes), beside the expectations

Measured: 2.59 ± 0.17 (R), 3.37 ± 0.13 (I). χ² for two numbers; σ is the two-sided equivalent.

| row | answer (R, I) | its geometry | its evolution | χ², σ as scored (systematic common to both bands) | same answers, systematic uncorrelated | statistical errors only |
|---|---|---|---|---|---|---|
| status-quo | 2.76, 2.92 | flat ΛCDM | the eval's midpoint, not computed | 9.2, 2.6σ: PASS | 1.4, 0.7σ | 12.7, 3.1σ |
| milne | 2.70, 2.86 | sinh(ln(1+z))/(1+z) | the eval's midpoint | 9.9, 2.7σ: PASS (marginal) | 1.7, 0.8σ | 15.7, 3.5σ |
| rh-ct | 2.61, 2.78 | ln(1+z)/(1+z) | the eval's midpoint | 10.1, 2.7σ: PASS (marginal) | 2.2, 1.0σ | 20.4, 4.1σ |
| tired-light | 2.10, 2.01 | ln(1+z), static | none (its postulate: the same at all times) | 28.5, 5.0σ: TENSION (FAIL with errors 10% smaller) | 12.7, 3.1σ | 118, 10.6σ |
| lerner-static-euclidean | 2.56, 2.43 | z, static (its source's law) | none (its source, p.8) | 23.4, 4.5σ: TENSION | 5.5, 1.9σ | 52, 6.9σ |

The run agrees with the arithmetic done by hand before it (2.7σ and 5σ), and with the first expectation given
to the reviewer only under the uncorrelated treatment (3σ for a static universe that denies evolution).

What this says, and no more:

- With the paper's statistical errors alone, every row is at 3σ or worse, the expanding ones included: the
  two bands disagree about how much evolution expansion needs (1.41 in R, 0.63 in I) by more than the models'
  band-to-band difference. The paper's "10σ" against tired light is the last column.
- Whether a static row is at 2σ or at 5σ depends on whether the evolution uncertainty is shared by the two
  bands, a choice the paper gives no basis for. The row that uses its own source's distance law,
  `lerner-static-euclidean`, is within 2σ under one treatment.
- The expanding rows pass because they are handed an evolution correction of 1.4 to 1.6 in the exponent,
  with an error of 0.4, from outside; none of them computes it. Their three answers differ by geometry only.

The eval ranks the rows in the order expected and separates none of them firmly. It is kept as a record of
what the classic test needs before it can decide anything: a measured, not modelled, evolution of the
comparison galaxies; their size evolution; and the same reduction applied to the static side's own sample.
