# atomic/proton-electron-mass-ratio

**Question.** How many times heavier than the electron is the proton? No input is given.

**Why this eval.** With α, it is the other dimensionless number that fixes the scale of atomic
and molecular spectra, and no accepted theory predicts it. The eval records who claims it and
how far off they are: 1836.152 673 426(32) (CODATA 2022, 1.7 × 10⁻¹¹).

**Circularity rule.** `forbidden_constants: [m_p]`. A theory may use the electron mass as its
unit; it may not also be handed the proton mass. (The harness can forbid single constants only,
so a theory that takes m_p as its unit and derives m_e is refused too; it should ask for m_e.)

**Results (2026-12-15, run here).**

| theory | verdict | closeness | note |
|---|---|---|---|
| eddington | FAIL | 23.4% | ratio of the roots of 10m² − 136m + 1 = 0: 1847.60, 6.2 × 10⁻³ off |
| status-quo | ABSTAIN | | not predicted: the proton mass is QCD binding energy, the electron mass a Yukawa coupling |
| asymmetric-tensor | ABSTAIN | | the manuscripts state no ratio; a relation m_n/m_e = 27/(2α) is implied by their "0.95 fm convergence" but not printed |
| others | ABSTAIN | | |

**Known weaknesses.**

- One number and, so far, one theory that answers.
- The measured value assumes equal magnitudes of the proton and electron charges and uses
  bound-state QED for the electron's g-factor in the trap (see `theory_laden`).

**Selftest (2026-12-15).** noise FAIL; oracle PASS at 100%; mutation detected; provenance verified.
