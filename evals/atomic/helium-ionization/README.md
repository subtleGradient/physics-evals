# atomic/helium-ionization

**Question.** How much energy removes one electron from the ground level of ⁴He?

**Why this eval.** Helium is the simplest atom in which two electrons interact. No formula in
closed form gives its energy; the answer has to be computed, and every approximation to the
correlation of the two electrons shows up in the fourth digit or earlier. It is one number,
measured to 1 × 10⁻⁹: 24.587 389 011(25) eV.

**Data.** NIST ASD 5.12, the only two-electron ionization energy in the H–C table that the
database flags as measured (Kandula et al. 2010, per ASD's He I note). Its siblings Li⁺ … C⁴⁺ are
calculations and live in [atomic/heliumlike-ionization](../heliumlike-ionization/README.md),
which is not counted.

**What the theory sees.** Z = 2, the alpha-particle mass and radius, two electrons, the labels
of the ground level.

**Scoring.** One datum, p-value verdict. Prior: log-uniform, 1 eV to 10 keV.

**Results (2026-12-15, run here).**

| theory | answer (eV) | verdict | closeness | note |
|---|---|---|---|---|
| bohr | 28.9 | FAIL | 11.3% | 1913 ring model, each electron sees Z − ¼ |
| asymmetric-tensor | 24.593 17 | FAIL | 42.0% | closure [(Z − 5/16)² + 9/160 − Z²/2]·μ_M α² m_e c² at Z = 2; +2.4 × 10⁻⁴, 2.3 × 10⁵ σ |
| status-quo | 24.587 387 02 | FAIL | 79.4% | −8 × 10⁻⁸, 80σ; within its stated error (PASS, vagueness 27%) |
| dirac | | ABSTAIN | | one-electron equation |
| newton | | ABSTAIN | | |

The status-quo answer is a calculation run in this repository: a 95-term Hylleraas variational
wave function, finite nuclear mass with mass polarization, the Breit–Pauli correction of order α²
and the leading radiative correction of order α³ as expectation values with that wave function,
higher orders scaled from the one-electron ion. Its residual, −2.0 × 10⁻⁶ eV, equals the known
incompleteness of the 95-term basis (the non-relativistic energy is 7 × 10⁻⁸ hartree above the
converged value); the theory's stated uncertainty includes a basis-convergence term of that size.

The asymmetric-tensor number is the manuscript's own (24.5932 eV). Two remarks that belong to
the scoring of that claim: the closure energy, −2.903 906 hartree, lies 1.8 × 10⁻⁴ hartree *below*
the variational energy computed here for the same Hamiltonian (−2.903 724 3, converged to about
10⁻⁷), so it is not a variational result; and the manuscript evaluates it at Z = 2 only, so the
theory abstains on the off-grid questions H⁻ and ⁶Li⁺.

**Known weaknesses.**

- One data point.
- An ionization energy is not observed directly: it is a measured transition to an excited
  level plus that level's binding energy, which comes from calculation or Rydberg-series data.
  The paper is not on this machine, so the theoretical content of that step is not quantified
  here. Excited levels are far less sensitive to correlation and QED than the ground level.
- The alpha-particle radius input comes from muonic helium through QED; it matters at 10⁻⁹.

**Next data.** Measured intervals of helium (2³S–2³P, 2¹S–2³S, 2³P fine structure) would make a
far richer eval; ASD's He I level table cannot supply them because its excited levels are
Drake's calculations shifted by this one measurement.

**Selftest (2026-12-15).** noise FAIL; oracle PASS at 100%, flagged lookup-like; mutation
detected (TENSION at exactly 5σ, one datum); provenance verified.
