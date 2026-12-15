# nuclear/excitation-energies

**Question.** For the fifteen N = Z even–even ("α-conjugate") nuclei from ⁸Be to ⁶⁴Ge:
at what excitation energy is the lowest 2⁺ state, the lowest 4⁺, the lowest 3⁻, and
the first excited 0⁺? The theory is told Z, N, the spin, the parity and the ordinal.

**Why this eval.** Ground-state energies say how strongly a nucleus is bound; the
spectrum says what it is. A vibrating drop, a rigid rotor, a cluster of α particles
and a shell-model configuration predict different patterns: equally spaced phonons
with E(4⁺)/E(2⁺) = 2, a rotor with 10/3, a triangle of α particles with a 0⁺ at
7.65 MeV in ¹²C. The measured E(4⁺)/E(2⁺) runs from 1.35 (⁴⁰Ca) through 2.0
(³²S) to 3.0 (²⁴Mg) and 3.75 (⁸Be). These are the nuclei where geometric and
cluster pictures are most natural, and the 47 numbers are known to better than a
part in a thousand.

**Data.** ENSDF adopted levels as served by IAEA LiveChart (`data/iaea-livechart/levels/`,
extracted 2026-12-15). A state is a case only if ENSDF gives it a definite J^π, quotes
an uncertainty, and lists no lower level whose assignment is blank or is a tentative
or multiple one that includes the same J (function `could_be` in `build.py`):
15 × 2⁺₁, 14 × 4⁺₁, 9 × 3⁻₁ and 9 × 0⁺₂, 47 cases. The rule was written before any
theory was run and removes, among others, the excited 0⁺ of ³⁶Ar (a level at 4329 keV
is assigned (0,1,2)⁺) and the 4⁺ of ¹²C.

**Scoring.** Published level-energy errors (5 eV to 150 keV). A strict FAIL is
expected of any model. Closeness is in log energy (prior 0.1–50 MeV, log-uniform):
every state a factor of 2 off would score 6%, 10% off 26%, 1% off 49%.

**Split.** By nuclide, the pack-wide draw: all states of ¹⁶O, ²⁴Mg, ⁵⁶Ni and ⁶⁰Zn
(12 cases) are held out.

**Probes.** Integer inputs, so no jitter; twelve off-grid questions (the lowest 2⁺ of
even–even nuclei that are not in this eval's files).

**What the theories score (2026-12-15).**

| theory | strict verdict | closeness (holdout) | how far off | within its own ± | answered |
|---|---|---|---|---|---|
| `liquid-drop` (harmonic surface phonons, no number fitted to spectra) | FAIL | 2.4% (4.6%) | median ratio to experiment 2.7; rms of ln ratio 1.12 dev, 0.97 holdout | PASS (χ²/dof 0.96), vagueness 99% | 47 |
| `asymmetric-tensor-tables` (lookup) | FAIL | 1.8% | ⁸Be 2⁺ +9.6%, ¹²C 2⁺ −6.4%, ¹²C 0⁺₂ +9.4% | – | 3, flagged lookup-like |
| `status-quo` | ABSTAIN (shell model not implemented) | | | | |
| `asymmetric-tensor`, `newton` | ABSTAIN | | | | |

**Known weaknesses.**

- Fifteen nuclei chosen because their level files were supplied and because they
  are the natural ground of cluster models: not a sample of the chart, and small
  (35 dev cases).
- "Lowest state of given J^π" is only as good as the completeness of the level
  scheme; the selection rule is conservative but cannot prove completeness.
- Broad unbound states (⁸Be 2⁺ and 4⁺) have convention-dependent energies.
- The status-quo answer (shell model or cluster model with fitted interactions) is
  not implemented, so the scoreboard shows no accepted theory here; the eval can
  currently rank only the harmonic liquid drop and the three level energies in the
  asymmetric-tensor tables. It is a target, not yet a comparison.
- Transition strengths (B(E2)), which discriminate rotors from vibrators far more
  sharply than energies, are in the gamma files of the same source and are not yet used.

**Selftest (2026-12-15).** noise FAIL (closeness −1%); oracle PASS at 100% and flagged
lookup-like; mutation detected; 15 data files verified.
