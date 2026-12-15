# atomic/heliumlike-ionization

> **The targets of this eval are calculations, not measurements.** It is shown on the scoreboard
> and not summed into any total (`counts: false`).

**Question.** How much energy removes one electron from the ground level of ⁷Li⁺, ⁹Be²⁺, ¹¹B³⁺,
¹²C⁴⁺?

**Why keep it.** It is the out-of-sample test for any two-electron formula that was adjusted
or discovered on helium: correlation energy, screening and relativistic corrections all change
along the sequence in a way a single-Z coincidence cannot follow. The measured member of the
sequence is [atomic/helium-ionization](../helium-ionization/README.md).

**Data.** NIST ASD 5.12. All four values are in parentheses; ASD's notes say the limits of
Li II, Be III, B IV are "theoretical … calculated by Drake 1988" and that of C V is from
Yerokhin & Surzhykov 2019. Uncertainties (2 × 10⁻⁸ to 1 × 10⁻⁷) are the calculators' estimates.
The measured information on these ions in ASD (binding energies of excited levels from Rydberg
series) is not used here.

**Results (2026-12-15, run here).**

| theory | verdict | closeness | χ²/dof | note |
|---|---|---|---|---|
| bohr | FAIL | 18.6% | 1.2 × 10¹³ | ring model |
| status-quo | TENSION | 96.9% | 4.3 | differs from the reference calculations by 5 × 10⁻⁸ (Li⁺, +2.8σ) … 3 × 10⁻⁷ (C⁴⁺, −2.8σ); within its stated error (PASS, vagueness 20%) |
| asymmetric-tensor | ABSTAIN | | | closure evaluated by the manuscript at Z = 2 only |
| dirac, newton | ABSTAIN | | | |

For reference, not as a score: applying the manuscript's closure at other Z, which its author
does not do, gives 75.612 eV for ⁷Li⁺ (reference 75.640, −3.7 × 10⁻⁴) against +2.4 × 10⁻⁴ at helium:
the constant 9/160 does not follow the correlation energy along Z. (Computed with the
theory's own formula; the same conclusion is in the audit kept in that repository,
`empirical/constants/REPORT.md` §4.3.)

**Known weaknesses.**

- Agreement of status-quo here is agreement of two implementations of the same theory; the
  3σ tension is this implementation's approximations (hydrogenic Bethe logarithm, no
  electron–electron terms of order α⁴), not a discrepancy in the physics.
- Four points.
- Inputs as in atomic/hydrogenlike-ionization (derived nuclear masses; radii from Angeli &
  Marinova 2013).

**What would make it a counted eval.** Measured 1s² ¹S₀ – 1s2p ¹P₁ resonance-line wavelengths of
Li⁺ … C⁴⁺ with experimental errors, or the excited-level term values of Herzberg & Moore (1959),
Jupén et al. (2001) and Kramida et al. (2008) as their own eval (needs excited-state
calculations in the theories).

**Selftest (2026-12-15).** noise FAIL; oracle PASS at 100%, flagged lookup-like; mutation
detected; provenance verified (6 sources).
