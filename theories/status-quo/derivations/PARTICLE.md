# status-quo, particle sector: what is derived, what is fitted, what is taken on trust

Module: [`../modules/particle.py`](../modules/particle.py). Manifest fragment:
[`../observables.d/particle.yaml`](../observables.d/particle.yaml). Owner: pk-particle.

## Fitted numbers (7)

| parameter | value | fitted on | script |
|---|---|---|---|
| `alpha_s_mz` | 0.1206 (+0.0022 −0.0022) | dev split of `particle/alpha-s-running`: Z-pole fit, ALEPH 1990, ATLAS TEEC 8 TeV (8 points, χ² = 2.2) | `fit_alpha_s.py` |
| `sigma_tot_m_gev`, `sigma_tot_p_mb`, `sigma_tot_r1_mb`, `sigma_tot_eta1`, `sigma_tot_r2_mb`, `sigma_tot_eta2` | 2.119, 34.83, 13.39, 0.5027, 7.380, 0.5368 | dev split of `particle/total-cross-section-pp`: 151 points below 1 TeV (χ² = 134.0) | `fit_total_cross_section.py` |

Neither script reads a held-out case. The world-average α_s(M_Z) is 0.1180 ± 0.0009;
the value here is higher because the dev split is dominated by the Z-pole fit
(0.1221 ± 0.0027). It is what the protocol gives and it is not adjusted by hand.
`alpha_s_mz` also enters R (through α_s/π) although nothing is fitted to R.

## Measured inputs declared as parameters (5)

`delta_alpha_had5_mz` (PDG 2024 p. 186), the charm and bottom MS-bar masses and
the open-charm and open-bottom thresholds (PDG 2025 mass table). Plus the
harness constants α, G_F, M_Z, Γ_Z, m_t, m_e, m_μ, m_τ, m_p, c, ħ, eV.

## Taken from the literature, not recomputed (2, declared 'postulated')

`qed_anomaly_four_loop` = −1.912245764926 and `qed_anomaly_five_loop` = 6.7:
coefficients of (α/π)⁴ and (α/π)⁵ in the electron anomaly. They are results of
QED, but nobody can rederive them in an afternoon, the papers are not on this
machine, and the values were typed from memory of the literature. They are
charged as knob bits. The two- and three-loop coefficients are evaluated from
their closed forms in the module (checked: −0.328478965579 and 1.181241456587).

## Formulae, with where they are written down

| quantity | formula | reference on this machine |
|---|---|---|
| R | N_c Σ_q [Q_q² − 2 Q_q v_e v_q Re χ + (v_e² + a_e²)(v_q² + a_q²) \|χ\|²] (1 + a + r₂a²), χ = G_F M_Z² s / (2√2 π α(s) (s − M_Z² + i M_Z Γ_Z)), a = α_s/π, r₂ = 365/24 − 11ζ(3) − n_f (11/12 − 2ζ(3)/3) | PDG 2024, Sec. 9.2.1, Eqs. (9.8)–(9.9), p. 154 (QCD series; c₂ = 1.9857 − 0.1152 n_f is the same r₂); Sec. 55.1, Eqs. (55.1)–(55.5), p. 817 (photon, Z and interference terms) |
| α_s(μ) | two-loop β function, n_f = 5 / 4 / 3 with continuous matching at m_b, m_c | PDG 2024, Sec. 9.1.1, p. 153 |
| σ_tot | H ln²(s/s_M) + P + R₁(s/s_M)^−η₁ ∓ R₂(s/s_M)^−η₂ | the form of the PDG's fits (COMPETE); PDG 2024, p. 409 (after Eq. 20.33) quotes its log² coefficient as 0.27 mb, and the fit here gives πħ²c²/M² = 0.272 mb |
| M_W | M_W²(1 − M_W²/M_Z²) = πα / (√2 G_F (1 − Δr)), Δr = Δα̂(M_Z) − ρ_t cot²θ_W | PDG 2024, Eqs. (10.12), (10.22), (10.23) |
| Γ(ℓ → ℓ′νν̄) | G_F² m⁵ F(ρ) [1 + H₁ α̂/π + H₂ α̂²/π²] [1 + 3(m² − m_μ²)/5M_W²] / 192π³ | PDG 2024, Eqs. (10.9), (10.10), (10.44) |
| a_e | Σ C_n (α/π)ⁿ + (m_e/m_μ)² (α/π)² / 45 | closed forms of C₂ (Petermann, Sommerfield 1957) and C₃ (Laporta, Remiddi 1996), from memory, checked numerically |

## What is left out, and shows

- R: quark-mass effects near thresholds, O(α_s³), electroweak loops.
- M_W: the non-leading one-loop bosonic terms and everything at two loops
  (the result is 36 MeV high; the full calculation quoted by the PDG is not).
- a_e: hadronic vacuum polarization, τ loop, weak loops (the result is
  1.8 × 10⁻¹² low, which is their known size).
- Γ: three-loop QED, the hadronic part of H₂.
- The Higgs mass: not predicted by the Standard Model; the theory abstains.
