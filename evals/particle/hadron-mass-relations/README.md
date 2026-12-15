# particle/hadron-mass-relations

**Question.** Given the masses of the other members of a hadron family, what is
the mass of the remaining one? Three cases:

| case | given | asked | measured (MeV) | error used (MeV) |
|---|---|---|---|---|
| `lambda-from-octet` | N 938.92, Σ 1193.15, Ξ 1318.28 | Λ | 1115.683 | 0.07 |
| `omega-from-decuplet` | Δ 1232.0, Σ(1385) 1384.58, Ξ(1530) 1533.40 | Ω⁻ | 1672.45 | 1.4 |
| `eta-from-pion-and-kaon` | π 138.04, K 495.64 | η | 547.862 | 0.02 |

Particles are identified by baryon number, spin, strangeness and isospin;
charge states are averaged.

**Why this eval.** The Ω⁻ is the textbook case of a particle whose mass was
predicted before it was seen, from exactly this question. The eval is small and
cheap, and it is graded: exact flavour symmetry gets one digit, first-order
breaking gets two, and the measurements have five to seven. Nobody calculates
hadron masses to experimental precision, so the verdict column reads FAIL for
every entrant and is not the interesting column here.

**Data.** PDG 2025 mass table, vendored ([provenance](../../../data/pdg-2025/PROVENANCE.md)).

**Results (2026-12-15).**

| theory | Λ | Ω⁻ | η | closeness | verdict | within its own ± |
|---|---|---|---|---|---|---|
| measured | 1115.68 | 1672.45 | 547.86 | | | |
| status-quo: Gell-Mann–Okubo (first-order SU(3) breaking) | 1107.08 (−0.8%) | 1684.73 (+0.7%) | 566.74 (+3.4%) | 51.8% | FAIL | PASS, vagueness 57% |
| sm-lowest-order: exact flavour symmetry (mean of the known members) | 1150.12 (+3.1%) | 1383.33 (−17%) | 316.84 (−42%) | 25.8% | FAIL | |
| asymmetric-tensor, newton | | | | | ABSTAIN | |

The status-quo entry states its own uncertainty as (spread of the known
masses)²/(mean mass), the natural size of the second order: 22, 11 and 101 MeV.
Its misses are 8.6, 12.3 and 18.9 MeV, so it passes within its own error bar,
and the scoreboard records that the error bar gives up 57% of what the
measurements know.

**Known weaknesses.**

- The question presupposes the quark model's families (`theory_laden`). A
  theory that builds hadrons differently should predict the masses outright;
  an eval that asks for them without the family as a crutch would be the fair
  version, and no theory on the board could enter it today.
- Three numbers, and they are the three for which the relations are famous.
  The same formula applied to the vector mesons or to the charmed baryons does
  worse and is not asked.
- The η case really tests η–η′ mixing, which first-order octet breaking does
  not contain; the 3.4% miss is that.
- Isospin averaging and Breit–Wigner resonance masses are conventions at the
  level of the relations' accuracy.
- The elasticity with respect to the known masses is 1 for every theory by
  dimensional analysis; the jitter probe only tells a formula from a table.

**Selftest (2026-12-15).** noise: FAIL. oracle: PASS at 100% and flagged
`lookup-like`. Mutation detected.
