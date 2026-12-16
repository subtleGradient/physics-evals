# electromagnetism/fizeau-drag

**What is asked.** Light runs through flowing water. By what fraction x of the water's speed is the
speed of the light changed? Three runs of Michelson and Morley's repetition (1886) of Fizeau's experiment
(1851): tubes of 3.0 m and 6.2 m, water at 8.7, 7.7 and 5.7 m/s, 65 observations in all.

**Why these data.** Fizeau's own paper is not in the owner's files; the 1886 repetition is, as a
transcription, with its numbers. It is the better measurement. The experiment was built to decide between
three answers: an ether carried along by matter (x = 1), an ether that matter does not disturb (x = 0), and
Fresnel's partial drag (x = 1 − 1/n²). Special relativity later gave Fresnel's number from the addition of
velocities, with no ether.

**The data and two slips in them.** `data/classic-experiments/fizeau_michelson_morley_1886.yaml` holds
the printed constants, the three series means and the published result x = 0.434 ± 0.02. Two things in the
source do not fit together and are kept as printed: the wavelength is printed ".00057 cm" and must be
millimetres for the paper's own arithmetic to come out within 2 %; and one observation of the third series
is printed .026 where the series mean requires .626. Neither enters the targets, which are built from the
published x and the ratios of the series means.

**The error model** is in `eval.yaml` (one common error of 0.02, the paper's; an independent 0.007 per
series from the scatter of the three). It was written before any theory was run.

**What is scored by whom.**

| theory | answer | verdict expected |
|---|---|---|
| status-quo, classical-electrodynamics | (1 − 1/n²)/(1 + w/(nc)) from the relativistic addition of velocities | pass |
| ether-lorentz | the same, from Lorentz's transformation | pass |
| ether-rigid | 1 − 1/n², Fresnel's coefficient as Lorentz's electron theory gives it in a fixed ether | pass |
| stokes-dragged-ether | 1 | fail, 28 standard errors |

**Who is favoured by this eval existing.** Special relativity and Fresnel's ether equally: the eval
cannot tell them apart, and that is the historical situation (the experiment was counted as evidence for a
stationary ether for fifty years). It disfavours a carried ether, which is the answer that saves the
Michelson-Morley null result most cheaply. A theory with a medium must pass this eval and
`lorentz/light-speed-isotropy` with one account of what the medium does near moving matter.

**Does a verdict depend on the error that is ours?** No. The common error (0.02) is the paper's. The
independent 0.007 per series is ours; halving or doubling it moves the chi-squared of the passing rows
between 0.6 and 8.1 for 3 values (p of 0.04 or more, a pass in every variant), and the carried ether fails
by more than 26 standard errors in every variant. The eval is counted.

**Known weaknesses.**
- One experiment, one liquid, one number in effect: three series with a common error.
- The dispersion term that separates Lorentz's prediction from Fresnel's (measured by Zeeman in 1914-15)
  cannot be tested: the source gives no dispersion and Zeeman's papers are not in the owner's files.
- The transcription has at least two misprints (above); the page images of the journal are not on this
  machine, so the numbers were checked against the HTML only.
- The targets lean on the authors' arithmetic (0.434); our recomputation from their printed constants gives
  0.442. The verdicts do not depend on which is used.
