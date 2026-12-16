# cosmology/supernova-spectral-aging

**Question.** A Type Ia supernova at redshift z is observed on several nights. Its spectrum tells how old the
explosion is in its own time. How much of the supernova's time passes per unit of the observer's time?

**Why it is here.** It asks what the redshift *is*. If wavelengths are stretched because space expanded while
the light travelled, every interval of time in the signal is stretched by the same factor: aging rate
1/(1 + z), whatever the expansion history. If the redshift is an energy loss of photons crossing a static
universe (tired light), nothing stretches the interval between two signals: aging rate 1. The two answers
differ by 0.22 to 0.38 for the thirteen distant supernovae, two to six times their typical error.
The board's static rows (`tired-light`, `lerner-static-euclidean`) had no decisive test of this kind; the
supernova distance evals are fitted by adjusting how light dims.

**Data.** Table 3 of Blondin et al. 2008 (arXiv:0804.3595, p.8): for each of 35 supernovae the slope of spectral
age against observer time, with a 1σ error. 22 supernovae at z < 0.04 (where both answers are close to 1) and
13 at 0.28 ≤ z ≤ 0.62. Extracted from the PDF text by a script into
`data/supernova-time-dilation/blondin2008_table3.csv`; `check_typed_numbers.py` there reproduces the six
χ² values the paper prints in its Table 4.

**What the theory sees.** The redshift (and the supernova's name, a label). It returns `aging_rate`. Three
unscored questions ask for redshifts 0.1, 1 and 3.

**Scoring.** 35 independent cases with the published Gaussian errors, 30% held out by the harness. Strict
verdict by p-value. No part of the error model is ours.

**What is theory-laden** (full list in `eval.yaml`, written before any theory was run). The clock is the
assumption that distant supernovae run through the same sequence of spectra at the same intrinsic rate as
nearby ones; the template library was itself corrected by 1/(1 + z) at z ≤ 0.05 (at most about a day); the 35
slopes share that library and are scored as independent.

**Who is favoured.** Every expanding metric, equally: the eval cannot tell ΛCDM from Milne, Einstein–de Sitter
or R_h = ct, and a pass here is not evidence for any one of them. It was added to test the static rows, whose
answers were known beforehand (`selected_for`).

**Known weaknesses.** The 22 nearby supernovae carry almost no information on the question (the paper's own fit
to them alone gives b = 3.18 ± 1.28) but their scatter enters χ²: against 1/(1 + z) the paper finds
χ² = 23.4 for these 22 and 3.6 for the 13 distant ones, so the distant errors look generous and the strict
verdict is dominated by how well the nearby scatter matches its errors. A theory that predicts an aging rate
between 1/(1 + z) and 1 by a few per cent is not separated from expansion by these data;
[supernova-time-dilation](../supernova-time-dilation/README.md) does that with one number.

## First run (2026-12-16 UTC, no probes)

| theory | verdict | closeness | χ² / dof | σ | whose answer |
|---|---|---|---|---|---|
| status-quo | PASS | 93.9% | 0.77 | 0.2 | derived: null geodesics of a Robertson–Walker metric |
| milne | PASS | 93.9% | 0.77 | 0.2 | the same number (relativistic Doppler factor) |
| rh-ct | PASS | 93.9% | 0.77 | 0.2 | the same number |
| tired-light | FAIL | 68.3% | 4.30 | 8.2 | aging rate 1 |
| lerner-static-euclidean | FAIL | 68.3% | 4.30 | 8.2 | aging rate 1 (our inference from its flux law; flagged implied) |

The three passes are one answer, 1/(1 + z); they are not three results. The paper's own figure for the static
hypothesis is Δχ² ≈ 123 for 35 points; the harness's 8.2σ is the p-value of χ² = 150.6 on 35 degrees of freedom.
