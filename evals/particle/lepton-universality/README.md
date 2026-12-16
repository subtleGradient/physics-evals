# particle/lepton-universality

**Question.** A pion, a kaon or a W decays to a charged lepton and a neutrino; a Z decays to a
lepton pair. Given the masses, what is the ratio of the rates for two lepton flavours?

**Why this eval.** In the Standard Model the three charged leptons couple to the W and the Z with
one strength, so each ratio is fixed by the masses alone. The pion ratio is the sharpest simple test
of the Lorentz structure of the weak interaction: a vector or axial-vector coupling suppresses the
electron mode by (m_e/m_μ)² and gives 1.2 × 10⁻⁴; a scalar or pseudoscalar coupling has no such
suppression and gives about 5.

**Data.** PDG 2025 averages from the PDG API database by script
([`data/pdg-2025-lepton-ratios/`](../../../data/pdg-2025-lepton-ratios/)); masses from the PDG 2025 mass table.

| case | ratio | PDG 2025 | main measurements |
|---|---|---|---|
| pion | Γ(π → eν(γ)) / Γ(π → μν(γ)) | (1.2327 ± 0.0023) × 10⁻⁴ | PIENU 2015 and three older |
| kaon | Γ(K → eν) / Γ(K → μν) | (2.488 ± 0.009) × 10⁻⁵ | NA62 2013, KLOE 2009 |
| z | Γ(Z → μμ)/Γ(Z → ee), Γ(Z → ττ)/Γ(Z → ee) | 1.0001 ± 0.0024, 1.0020 ± 0.0032 | LEP and SLC 2006 |
| w | Γ(W → μν)/Γ(W → eν), Γ(W → τν)/Γ(W → μν) | 1.000 ± 0.004, 1.002 ± 0.020 | ATLAS 2024, CMS 2022, ATLAS 2021, LEP 2013 |

**Error model, stated before any theory was run.** The PDG errors (with its scale factors). The two
Z ratios share the electron and get a covariance built from the three published errors of the
family (correlation +0.60). The two W ratios are scored as independent: the same construction
fails there. Details in `eval.yaml` under `theory_laden`.

**Not scored, and why.**
- τ → μνν / τ → eνν: its two branching fractions are already scored in `particle/leptonic-decay-rates`.
- The LHCb likelihood scans of R(K*) (2017) and R(K) (2021) in the owner's upload
  `05_hepdata-muons-leptons`: both are the results that showed a 2.1 to 3.1 σ deficit of muons
  and that LHCb itself replaced in 2022 after finding an underestimated background; the
  replacement is not on this machine. Scoring the superseded scans would record a failure of
  lepton universality that the experiment has withdrawn.

**Known weaknesses.** Six numbers. For Z and W the answer of any theory with universal couplings
is 1 to a part in a thousand, so those four numbers mostly test that a theory has universality at
all. The pion and the kaon carry the eval.

**Results.** At the end of this file, filled in after the rows were written.
