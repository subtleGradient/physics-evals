# particle/z-pole-tau-polarization

**Question.** At the Z resonance, e⁺e⁻ → τ⁺τ⁻ produces polarized taus. What are the asymmetry
parameters A = 2g_V g_A/(g_V² + g_A²) of the Z's coupling to the tau (minus the mean polarization)
and to the electron (from the dependence of the polarization on the production angle)?

**Why this eval.** Two things in one measurement: lepton universality of the neutral current
(A_e against A_τ), and the weak mixing angle at the loop level. A is very sensitive to the angle
(dA ≈ −7.9 d sin²θ): the tree-level angle from α, G_F and M_Z gives A = 0.30, the measured value is
0.145, and the difference is radiative corrections.

**Data.** The A_τ and A_e columns of three HEPData tables (ALEPH 2001, DELPHI 2000, OPAL 2001),
copied unmodified from the owner's upload ([`data/hepdata-tau-polarization/`](../../../data/hepdata-tau-polarization/)).
Nothing is typed.

| | ALEPH | DELPHI | OPAL | weighted mean (scored) |
|---|---|---|---|---|
| A_τ | 0.1451 ± 0.0060 | 0.1359 ± 0.0096 | 0.1456 ± 0.0095 | 0.1432 ± 0.0045 |
| A_e | 0.1504 ± 0.0068 | 0.1382 ± 0.0116 | 0.1454 ± 0.0114 | 0.1469 ± 0.0052 |

**Error model, stated before any theory was run.** Each experiment's statistical and systematic
errors in quadrature; the three experiments combined per lepton by an inverse-variance mean
(χ² of their agreement: 0.7 and 0.8 for 2 degrees of freedom each); no common systematic and no
correlation between A_τ and A_e, because the records give none. The combination is ours, not the
LEP Electroweak Working Group's.

**What is theory-laden.** The polarization is inferred from tau decay distributions assuming V−A
in the decay; the two-parameter form assumes one vector boson in the s channel; photon exchange
and radiation are corrected with the Standard Model. See `eval.yaml`.

**Known weaknesses.** Two numbers. L3 is missing (its record here has only the binned
polarization). No probe beyond one off-grid question (the muon).

**Results.** At the end of this file, filled in after the rows were written.
