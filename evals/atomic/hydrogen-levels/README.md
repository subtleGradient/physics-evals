# atomic/hydrogen-levels

**Question.** One proton, one electron. How far above the ground level 1s1/2 does the level
(n, l, j) lie? Asked for the 27 excited fine-structure levels of H I that NIST flags as
experimental, from 2p1/2 to 12d5/2.

**Why this eval.** It is the most precisely measured simple system there is, and the standard
theory reproduces it to twelve digits. A theory that gets five digits is neither right nor
worthless; here that shows as a number. The closeness is computed in log space, so it reads as
"share of the measured digits reproduced".

**Data.** NIST Atomic Spectra Database 5.12, H I levels, which are the level fit of Kramida (2010)
to measured optical frequencies and radio-frequency intervals. Only unbracketed values are used;
NIST calls them "essentially experimental" ([NOTES.md](../../../data/nist-asd/NOTES.md)).
Uncertainties range from 1 × 10⁻⁹ cm⁻¹ (2s: the two-photon 1s–2s frequency,
2 466 061 413 187 070(30) Hz as tabulated) to 5 × 10⁻⁵ cm⁻¹.

**Why excitation energies and not binding energies.** What is measured are transition
frequencies. A binding energy needs the ionization limit, and the limit NIST tabulates for
hydrogen is a QED value. The price: every target is counted from 1s, so every answer carries
the theory's error on the 1s level.

**What the theory sees.** Z, the proton mass in u, the proton charge radius, the labels of the
level and of the reference level. Never a frequency.

**Scoring.** χ² with the published uncertainties, levels treated as independent; verdict by
p-value. Prior: log-uniform from 10³ to 10⁶ cm⁻¹. 30% of the levels are a holdout.

**Results (2026-12-15, run here).**

| theory | verdict | closeness | χ²/dof | note |
|---|---|---|---|---|
| asymmetric-tensor | FAIL | 31.2% | 7.2 × 10¹⁹ | Bohr formula without reduced mass: 5 × 10⁻⁴ off |
| bohr | FAIL | 46.6% | 2.2 × 10¹⁶ | 1 × 10⁻⁵ off (no relativity) |
| dirac | FAIL | 52.3% | 2.1 × 10¹⁵ | 3 × 10⁻⁶ off: the 1s Lamb shift, 0.27 cm⁻¹, common to all levels |
| status-quo | FAIL | 86.5% | 8.6 × 10⁷ | 5 × 10⁻¹⁰ off; within its own stated truncation error (PASS, vagueness 18%) |
| newton | ABSTAIN | | | no discrete levels |

Holdout closeness (9 levels) is within two points of the full-sample value for every theory; nothing is fitted.
The status-quo theory fails strictly because it stops at the order this repository computes
(see its module docstring): the omitted numerical coefficients of order α(Zα)⁶ and α²(Zα)⁵
shift the 1s level by 1.6 MHz, and the data resolve 10 Hz. With every known term, QED agrees.

**Known weaknesses.**

- *The scale is partly circular.* The constants R∞ and m_e (kg) that the harness hands out
  were obtained by CODATA from these very frequencies. A theory that consumes them is tested on
  the pattern of levels at full precision, on the overall scale only to about 10⁻¹⁰. The
  scoreboard lists the constants each theory consumed; status-quo consumes R∞, bohr and dirac
  compute it from α, m_e, h, c (which is the same information).
- The levels come out of one fit and are correlated; no covariance is published, so the eval
  treats them as independent. Several levels are tied to 2s by a single measured interval.
- The proton radius given as an input comes from muonic hydrogen through QED. It moves the s
  levels by at most 1.1 MHz (4 × 10⁻¹⁰); a theory can ignore it down to that level.
- Levels are hyperfine centroids; the centroid was formed with theory for all but 1s and 2s.
- 12 of the 27 levels have n ≥ 5; the bracketed (interpolated) and parenthesised (QED)
  neighbours were excluded, which leaves an irregular set of levels.

**Selftest (2026-12-15).** noise FAIL at 0%; oracle PASS at 100% and flagged lookup-like
(dead to the nuclear mass, silent on the four off-grid levels); mutation detected; provenance
verified.
