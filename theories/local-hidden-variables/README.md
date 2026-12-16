# local-hidden-variables

Local realism, the position of Einstein, Podolsky and Rosen (1935): each particle carries instructions
that fix the result of any measurement on it, and what is done to one particle does not affect the other.
Bell (1964) showed that every such theory obeys inequalities that quantum theory violates.

## What is claimed

- **L1 (Bell; Clauser, Horne, Shimony, Holt).** For results ±1 and two settings per side, every combination
  of the four correlators with one sign different from the other three is at most 2 in absolute value.
- **L2 (Clauser, Horne; Eberhard).** For click/no-click outcomes with every trial counted,
  P(++|ab) ≤ P(+0|ab′) + P(0+|a′b) + P(++|a′b′).

A class of theories gives bounds, not numbers. This row therefore answers with **the most generous
local answer**, so that where it fails, every local model with free settings fails:

| observable | answer | drawn from calibration |
|---|---|---|
| `bell.correlations` | Bell's own linear model of the singlet (correlation falling linearly with the angle), with a contrast ≤ 1 and an axis offset; at full contrast it sits on the boundary L1 at CHSH settings | 2 numbers (as the quantum row) |
| `bell.ch_ratio` | R = 1, the bound L2 itself | none |
| `ghz.fourth_correlation` | the asked product is the product of the three given ones, so its average is at least their sum minus 2; the row answers that lower end | none (the three are inputs) |
| `photon.delayed_choice_interferometer` | none: local realism puts no bound on a one-particle experiment | out of scope |
| `bell.correlation_scan` | an empirical harmonic description of the calibration rows, each voltage's four values then moved to the nearest point that satisfies all eight inequalities L1 | 9 numbers |

No quantum formula is used. The harmonic description in the scan is not a prediction of local realism;
it is the freedom any model has to describe a calibration sample, followed by the one constraint the
class imposes.

## Scores (2026-12-15, quantum pack, no probes)

| eval | verdict | what the failure is |
|---|---|---|
| quantum/bell-atoms-munich-2016 | FAIL, χ²/dof 6.6 (5.7σ) | the scored correlators sum to S = 2.24 and 2.13; the row cannot exceed 2 |
| quantum/bell-photons-nist-2015 | FAIL, 5.7σ | R = 1.109 ± 0.020 measured; the row cannot exceed 1 |
| quantum/bell-photons-innsbruck-1998 | FAIL, χ²/dof 47 | at 17 of 21 voltages the measured correlations lie outside the local set by more than 3σ |
| quantum/ghz-four-photons-2003 | FAIL, 100σ | the row's answer is +0.41 or more; measured −0.789 ± 0.012 |
| quantum/delayed-choice-single-photon-2006 | out of scope | one particle: no bound |

## What is honest to say

These failures were known before the evals were written; the row calibrates the pack (an eval that
could not fail it would not be a Bell test). The Innsbruck and GHZ failures assume fair sampling, as
those experiments did; the NIST and Munich failures do not. In the GHZ answer the row picks the end of
its allowed interval nearest to the measurement; that uses the direction of the result and is said in
the module. None of the three touches a theory in which the
settings are not free ([superdeterminism](../superdeterminism/), out of scope by construction).

A classical continuum model of space with local dynamics and free settings is in this class. Its best
possible answers to these three evals are this row's.
