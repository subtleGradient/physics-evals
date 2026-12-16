# matter/glass-maxwell-loss-peak

**Not counted for this round** (`counts: false`): shown on the board, not summed into any total. It is
the only eval of the pack whose targets are measurements, but its error model was set by the eval's
author after seeing the measured ratios (no errors are published for these quantities), and a single
eval of 42 numbers must not carry a pack's share of every theory's average. It is to be counted when
an independent error model exists and the pack has more evals on measured data.

**Question.** A viscous liquid is sheared sinusoidally at small amplitude. Its viscosity η divided by
its shear modulus at very high frequency G∞ is a time, measured on the same sample at each
temperature. At what frequency is the shear loss modulus G″ largest?

    shear_loss_peak_frequency_hz, one per temperature

**Why it is here.** Close to its glass transition a liquid is a solid on short time scales and flows
on long ones. The textbook description is Maxwell's model of 1867: a spring and a dashpot in series,
one relaxation time τ = η/G∞, loss peak at 2π f τ = 1. It has no adjustable number, it is what a
continuum theory says when it knows only η and G∞, and it is a prediction that measured spectra can
contradict. There is no accepted first-principles theory of the glass transition to put in its place.

## Data

Measured by the "Glass and Time" group at Roskilde University with a piezoelectric shear-modulus
gauge and published with the papers
([provenance](../../../data/roskilde-glass/PROVENANCE.md)):

| liquid | source | temperatures | loss-peak frequency | measured peak / Maxwell |
|---|---|---|---|---|
| DC704 (a silicone oil) | Jakobsen et al., J. Chem. Phys. 136, 081102 (2012) | 10, 212 K to 230 K | 0.045 Hz to 12 kHz | 1.13 to 1.48 |
| 5PPE (a polyphenyl ether) | the same | 8, 245 K to 265 K | 0.008 Hz to 2.4 kHz | 0.89 to 1.43 |
| squalane | Roed et al., J. Chem. Phys. 154, 184508 (2021) | 7, 172 K to 184 K | 0.34 Hz to 1.3 kHz | 0.78 to 1.45 |
| 1,2,6-hexanetriol | the same | 17, 200 K to 220 K | 0.025 Hz to 1.7 kHz | 1.13 to 1.52 |

A case is one liquid with all the temperatures at which both quantities were published. Input:
η/G∞ at each temperature. Target: the frequency of the maximum of G″ at each temperature. As we read
the archives, both come from the same measured spectrum (η from its low-frequency end, G∞ from its
high-frequency end), so the calibration of the gauge cancels; the papers are not on this machine and
this reading should be checked against them. In every liquid the ratio rises with temperature.

## Error model (ours: the archives give no errors for these quantities)

In decades of frequency:

- **0.031, uncorrelated, per temperature.** The spectra are sampled at 16 frequencies per decade; a
  maximum located on that grid is taken to be good to half a step.
- **0.041, common to all temperatures of one liquid.** η/G∞ needs G′ extrapolated to infinite
  frequency; ten per cent is allowed for that.

These two numbers were fixed by the author of the eval **after** seeing the measured ratios in the
table above, and before any theory was run through the harness. They are a judgement, and the
verdict of an answer of exactly "ratio one" depends on them:

| χ²/dof of Maxwell's model (42 points) | common 0 | common 0.041 (10 %) | common 0.097 (25 %) |
|---|---|---|---|
| point error 0.015 | 62 | 12 | 12 |
| point error 0.031 (used) | 14 | **3.2** | 2.8 |
| point error 0.0625 (a whole grid step) | 3.6 | 1.1 | 0.8 |

With the bands of this eval (PASS up to 2, TENSION up to 4) that is anything from PASS to FAIL. Two
facts that do not depend on the choice: the scatter of the ratio about its own neighbours in
temperature is 0.006 to 0.034 decades, so the point error used is not too small; and the ratio
drifts by 0.1 to 0.2 decades across each liquid's range, which no common error can absorb. The
closeness (82 %) moves much less than the verdict.

## Scores (2026-12-15)

| theory | verdict | why |
|---|---|---|
| status-quo | TENSION, χ²/dof 3.2, closeness 82 %, flagged approximate | Maxwell's model, f = G∞/(2π η) |
| thermodynamics | the same, borrowed from the status quo | |
| every other theory | out of scope | |

The measured peak is within a factor 1.5 of the Maxwell frequency over five decades, and it is not
equal to it. Maxwell's model gets the scale and misses the shape.

## Known weaknesses

- The error model is unpublished and decides the verdict (above).
- Both the input and the target are reductions of the same spectrum by the authors; G∞ in
  particular is an extrapolation whose recipe is in the papers, not in the files.
- Four liquids from one laboratory.
- The question has an easy answer that is nearly right. A harder and more discriminating question
  on the same kind of data is the temperature dependence of the relaxation time given G∞(T) (the
  "shoving model"); it needs G∞(T) tables, which these archives do not contain as numbers.
