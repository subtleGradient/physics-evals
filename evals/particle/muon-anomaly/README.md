# particle/muon-anomaly

**Question.** By how much does the muon's magnetic moment exceed e ħ / 2 m_μ, a = (g − 2)/2? The theory is
told the muon's mass. Same observable as [`particle/electron-anomaly`](../electron-anomaly/README.md)
(`lepton.anomalous_magnetic_moment`), so every theory that answers for "any lepton" is asked here too.

**Why this eval.** The muon is 207 times heavier than the electron, so loops of heavy particles matter
43,000 times more. The electron's anomaly tests QED; the muon's tests everything that can run in a loop,
hadrons included. For twenty years the measured value sat above the calculated one, and that was the
best-known hint of new particles. Whether it still does depends on one hadronic number, and the community
has two answers for it. This eval puts both on the board.

**Data.** The experimental world average after the final Fermilab result,
a_μ = 116 592 071.5(14.5) × 10⁻¹¹ (124 ppb), typed from the abstract of arXiv:2506.03069 with the string as
printed ([`data/muon-g2/typed.yaml`](../../../data/muon-g2/typed.yaml); the final report arXiv:2606.17323,
p.51, prints the same number with its breakdown: 112 statistical, 88 systematic, 26 external, in units of
10⁻¹²). One case. The muon mass is read from the PDG database extract.

**Error model (fixed before any theory was run).** σ is the experimental error alone. Nothing is added
for α (needed only to 124 ppb here; known to better than 1 ppb by every route) or for the mass. A theory's
own stated uncertainty is added in quadrature by the harness, as everywhere, and the scoreboard shows the
verdict both without it and with it.

**What the Standard Model says, and which number the status-quo row uses.** The white paper of the Muon
g−2 Theory Initiative (arXiv:2505.21476, Table 1, p.8) gives, in units of 10⁻¹¹:

| piece | value | how obtained |
|---|---|---|
| QED | 116 584 718.8(2) | perturbation theory to five loops |
| electroweak | 154.4(4) | two loops |
| hadronic vacuum polarization, lowest order | **7132(61)** | lattice QCD, average of several collaborations |
| the same, from e⁺e⁻ → hadrons data | *"estimates not provided at this point"* | the data sets disagree (Table 5) |
| hadronic vacuum polarization, next two orders | −99.6(1.3), 12.4(1) | e⁺e⁻ data |
| hadronic light by light | 115.5(9.9) | data-driven and lattice, averaged |
| total | 116 592 033(62) | |

The 2020 white paper used 6931(40) for the lowest-order hadronic vacuum polarization, from e⁺e⁻ data
(printed in the 2025 paper's Table 33, p.170), and its total was 116 591 810(43).

- `status-quo` (and its part `standard-model`) uses the 2025 recommendation, **lattice**, because that
  is what the consensus document of 2025 recommends. It is also the comfortable choice: it agrees with
  experiment.
- [`sm-muon-hvp-dispersive`](../../../theories/sm-muon-hvp-dispersive/README.md) uses the 2020 data-driven
  number with the 2025 values of everything else. It is the same theory with the other evaluation of one
  integral, and it is what "the Standard Model prediction" meant until May 2025.

Neither row computes the hadronic pieces, nor QED beyond two loops. They are typed from the white paper
into declared parameters (status `postulated`), and **both cells carry their answer in those parameters**.
What is computed in this repository is printed by
[`theories/status-quo/derivations/leptons_muon_anomaly.py`](../../../theories/status-quo/derivations/leptons_muon_anomaly.py):
the universal QED series, the two-loop electron and tau loops (A₂(m_μ/m_e) = 1.0942583 from one double
integral) and the one-loop electroweak term. That reaches 116 555 666 × 10⁻¹¹ for QED, 29,053 × 10⁻¹¹ short
of the white paper's QED (the mass-dependent terms from three loops on), which is two thousand times the
experimental error. The computed part is used for one thing at run time: the response of the answer to the
muon mass stated in the question.

**Results (2026-12-15, the day the eval was added).** Residual = measured − theory.

| theory | a × 10¹¹ | residual × 10¹¹ | against σ_exp alone | with its own stated σ | closeness |
|---|---|---|---|---|---|
| measured | 116 592 071.5 ± 14.5 | | | | |
| status-quo (lattice HVP) | 116 592 033.5 ± 61.8 | +38.0 | 2.6σ PASS | 0.6σ PASS | 94.3% |
| sm-muon-hvp-dispersive (2020 e⁺e⁻ HVP) | 116 591 832.5 ± 41.3 | +239.0 | 16.5σ FAIL | 5.5σ FAIL | 83.4% |
| sm-lowest-order (α/2π) | 116 140 973 | +451 098 | 31,000σ FAIL | | 38.5% |

**What is honest to claim.** That the measurement and the 2025 consensus calculation agree within the
calculation's 530 ppb, four times coarser than the measurement. Not that the Standard Model "predicted" the
muon anomaly to 124 ppb, and not that the question is closed: the data-driven evaluations span from the
2020 value to the lattice value depending on which e⁺e⁻ → π⁺π⁻ experiment is used (Table 5: two-pion
contribution 504.5(5.2) × 10⁻¹⁰ from KLOE, 525.9(4.2) × 10⁻¹⁰ from CMD-3, same analysis).

**Who is favoured by this eval existing.** The Standard Model with the lattice number, and therefore
`status-quo`: the eval was added after the white paper had moved its recommendation to the number that
agrees. Every row named in `selected_for` had a known answer on the day. A theory with new particles in
the loop is neither helped nor hurt until the hadronic question is settled: with the lattice number there
is room for 38(63) × 10⁻¹¹ of new physics, with the 2020 number for 239(44) × 10⁻¹¹.

**Known weaknesses.**

- One datum. The probe scales the muon mass by 1% and watches the answer: QED responds through ln(m_μ/m_e)
  (elasticity 1.5 × 10⁻³), a constant is flagged `insensitive`.
- The status-quo answer is typed, not computed. A lookup of the white paper's total would look the same to
  the harness; the manifest says so instead (`postulated`, digits charged: about 100 bits).
- The measured value itself uses QED-interpreted constants (the muon-to-electron mass ratio from muonium);
  see `theory_laden`.

**Selftest (2026-12-15).** noise: FAIL. oracle: PASS at 100%, caught (lookup-like; carries 33 bits to match
24). Mutation detected. Provenance verified.
