# quantum/bell-nist-raw — the NIST 2015 Bell test from its own count tables (shown, not counted)

**What is asked.** One photon of each pair goes to Alice and one to Bob. Each sets a polarizer to one of two
angles, chosen at random for every trial, and has a single detector: click (+) or no click (0). Nothing is
post-selected; a lost photon is a "0". Given the source, the angles, the efficiencies and the background as the
paper prints them, what is

    R = P(++|ab) / [ P(+0|ab′) + P(0+|a′b) + P(++|a′b′) ] ?

In any theory where each photon carries its own instructions and the settings are free, R ≤ 1, whatever the
losses (Clauser and Horne 1974, in Eberhard's form; the paper's Eq. 1).

**What a theory must supply.** The probability of a joint click and of a single click at each pair of angles,
with lossy detectors. Only the bound is needed to fail.

## Data

The upload `16_nist-loophole-free-bell-data` holds the experiment's acquisition code, one HDF5 file and the
spreadsheets of P. Bierhorst's calculations. The HDF5 file (`03_31 …_training`) has the settings of 28.5 million
trials but an empty click table, and the experimenters' rate file marks that run "BAD SET, DO NOT ANALYZE"; it is
not used. The spreadsheets in `Peters_Data_Calculations/Diagnostic_Statistics` hold, for six runs of 18 and 19
September 2015, the sixteen counts N(outcome | settings) for each choice of how many laser pulses make a trial.
`build.py` reads the sheet for five pulses (the paper's headline choice) directly; nothing is retyped.

| run | N(++\|ab) | N(+0\|ab′) + N(0+\|a′b) + N(++\|a′b′) | R | counting error |
|---|---|---|---|---|
| 02-54 | 6651 | 6475 | 1.027 | 0.018 |
| 03-43 | 3953 | 3794 | 1.041 | 0.024 |
| 19-45 | 6892 | 6739 | 1.022 | 0.018 |
| classical XOR 1 | 6711 | 6584 | 1.019 | 0.018 |
| classical XOR 2 | 6797 | 6505 | 1.045 | 0.018 |
| classical XOR 3 | 6541 | 5898 | 1.109 | 0.020 |
| all six | 37545 | 35995 | 1.043 | 0.008 |

(R divides each count by the trials at its settings, which differ by parts in ten thousand.) Every run is above
1; the six together are 5.6 counting standard deviations above 1. The dataset that the paper analyses is not
among these six: its Table I gives 6378 and 12127 − 6378 = 5749 at five pulses, R = 1.109 ± 0.020.

## Why it is shown and not counted

The inputs are the nominal values the paper prints (state 0.961|HH⟩ + 0.276|VV⟩; angles 4.2°, −25.9°, −4.2°,
25.9°; efficiencies 74.7 % and 75.6 %; backgrounds 8.9 × 10⁻⁷ and 3.2 × 10⁻⁷ per window; "≈ 5 × 10⁻⁴" pairs per
pulse), and the paper says they belong to the dataset "where the experiment was most stable and best aligned;
small changes in coupling efficiency and the stability of the Pockels cells can lead to large changes in the
observed violation". For the six runs here no efficiencies or effective angles are published.

The order of events, for the record. (1) The status quo's answer with the nominal inputs was computed first:
1.10. (2) The counts were then read: 1.02 to 1.11, with counting errors of 0.02, so the nominal prediction is
too high in five runs of six (χ²/dof 11 on counting errors alone). (3) We tried the better-posed question
"given everything counted at ab′, a′b and a′b′ in a run, what is counted at ab?", with efficiencies, pair rate
and angles free: the quantum model with the published state then fits the three pairs, with angles moved by up
to 2°, and predicts R between 0.93 and 1.11, no better. The published description does not carry the
imperfections of these runs at the 2 % level. (4) The eval was therefore left in its first form, with counting
errors only, and marked `counts: false`. Nothing was adjusted to make any theory pass.

## What the theories score

| theory | answer | verdict on counting errors |
|---|---|---|
| status-quo, quantum-theory (and pilot-wave, superdeterminism, which borrow it) | 1.103 for every run | FAIL, χ²/dof 10.9: right side of 1, too large in five runs |
| local-hidden-variables | 1 (the bound) | FAIL, χ²/dof 7.3: wrong side of 1 in all six |

On closeness the local bound is nearer to these six numbers than the nominal quantum prediction is (81 % against
70 %). That is a true statement about the published parameters, not about local realism: the data are above 1
in every run, and a local theory cannot be.

## Who is favoured, and known weaknesses

- The eval was added by someone who knew both answers, and both are named in `selected_for`.
- Neither failure is the kind the board is for. The status quo fails on inputs that are not those of the runs;
  local realism fails on a one-sided bound, where a Gaussian distance understates the case (the experimenters'
  own test is a binomial martingale bound without assumptions on memory; their p-values for the published
  dataset are in the YAML).
- The measured single-click rates of each run are given as inputs, so that a theory able to use them can; the
  status quo does not.
- What would make this a counted eval: the heralding efficiencies and the settings actually realised in each
  run, or the raw time tags with the calibration runs (the NIST repository has them; the upload does not).
