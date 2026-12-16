# susy-gut

Supersymmetric grand unification: the MSSM's particle content with the postulate that the three
gauge couplings unify.

## What is claimed

If every Standard-Model particle has a superpartner near the TeV scale and there are two Higgs
doublets, the three gauge couplings, run upward from their measured values, meet at about 2e16 GeV
(Dimopoulos, Raby and Wilczek 1981; confirmed with the LEP measurements in 1991). With the Standard
Model's content alone they do not (row `su5-gut`). Turned round: given two couplings at the Z mass,
unification predicts the third.

## What is computed here

`modules/unification.py` runs the three couplings at two loops (gauge terms only), with the Standard
Model's content below the superpartner scale M_S and the MSSM's above it, and finds the alpha_s(M_Z)
for which they meet, given the eval's 1/alpha and sin^2(theta_W):

    python3 theories/susy-gut/derivations/unification_report.py
    M_S =   91.2 GeV:  alpha_s(M_Z) = 0.1298 at two loops, 0.1166 at one loop
    M_S =    300 GeV:  alpha_s(M_Z) = 0.1252 at two loops, 0.1132 at one loop
    M_S =   1000 GeV:  alpha_s(M_Z) = 0.1209 at two loops, 0.1100 at one loop;  couplings meet at 1.5e16 GeV
    M_S =   3000 GeV:  alpha_s(M_Z) = 0.1173 at two loops, 0.1072 at one loop
    M_S =  10000 GeV:  alpha_s(M_Z) = 0.1135 at two loops, 0.1042 at one loop

**The verdict depends on the undetermined superpartner scale: alpha_s = 0.1252 / 0.1209 / 0.1173 /
0.1135 for M_S = 0.3 / 1 / 3 / 10 TeV; the benchmark 1 TeV was fixed before the eval existed.**

The answer at the benchmark is 0.1209 +- 0.0055 (half the difference between the two orders) against
a measured 0.1180 +- 0.0009. The strict verdict on `particle/gauge-coupling-unification` is TENSION
(3.2 standard deviations of the measurement's error); within the stated uncertainty it passes.

## What is honest to claim

- The couplings meet to within 3% in alpha_s where the Standard Model's content misses by 40%. That
  is the claim, and it is robust against the choices made here.
- The residual is not a prediction: it moves by 0.004 per factor of three in M_S, and by a
  comparable amount with the masses of the heavy particles at the unification scale, which no
  postulate here fixes. A superpartner scale of 2 to 3 TeV would give the measured value exactly;
  that is not a measurement of the scale.
- The stated uncertainty covers only what the calculation leaves out (Yukawa terms at two loops,
  higher orders, threshold matching), not the free scale.
- The coefficients were typed from memory. The result at M_S = M_Z, 0.130 at two loops and 0.117 at
  one loop, agrees with the values in the literature of the 1990s as recalled.
- **Why this is not a cell of `susy-mssm`.** That row declares the measured alpha_s(M_Z) = 0.1180 as an
  input of its Higgs-mass calculation. A theory that carries the very number an eval scores cannot
  be allowed to answer that eval, whether or not the code path reads it. This row reads no measured
  constant and no parameter except the superpartner scale. (The harness's answer scan did not flag
  the combination, because it compares literals of four or more digits; it was separated by hand.)
- **The board is lopsided in this theory's favour.** The eval was added because the theory passes it
  (see the eval's README). Supersymmetric SU(5) also predicts proton decay through dimension-five
  operators, which excludes its minimal version (from memory), and no superpartner has been found;
  neither has an eval here.

## Out of scope

Everything else.

## References

Cited from memory; none is on this machine.

- S. Dimopoulos and H. Georgi, Nucl. Phys. B 193, 150 (1981).
- S. Dimopoulos, S. Raby and F. Wilczek, Phys. Rev. D 24, 1681 (1981).
- U. Amaldi, W. de Boer and H. Furstenau, Phys. Lett. B 260, 447 (1991).
- P. Langacker and M. Luo, Phys. Rev. D 44, 817 (1991).
- S. P. Martin and M. T. Vaughn, Phys. Rev. D 50, 2282 (1994).

## Proton decay to e⁺π⁰ (added in session 3 by pk-limits; additive files)

`modules/proton_decay.py` and `observables.d/proton_decay.yaml` answer the e⁺π⁰ case of
`particle/proton-decay-superkamiokande` with the same dimensional estimate as `su5-gut`
(Γ ≈ α_GUT² m_p⁵ / M⁴, hep-ph/0601023 Eq. 33, adopted) and this row's own meeting scale. The result is a
lifetime of 8 × 10³⁵ years: 0.05 expected events where 0 were seen over a background of 0.61. The cell reads
PARTIAL because μ⁺π⁰ is unanswered (run of 2026-12-16, no probes).

What this cell is not: the theory surviving proton decay. Supersymmetric SU(5) decays mainly to K⁺ν̄ through the
coloured partners of the Higgs, and that is where its minimal version is in trouble (the sentence above, from
memory; the review singles out the mode for the minimal supersymmetric model, p.144 of the PDF). The eval
does not ask for that mode: no K⁺ν̄ search with counts is on this machine. The statement above that proton
decay "has no eval here" remains true of the mode that matters.

For this cell the row carries two measured couplings as declared parameters (α⁻¹ and sin²θ_W at the Z mass, the
inputs of the unification eval, not its target). The sentence above that the row "reads no measured constant
and no parameter except the superpartner scale" is true of its unification cell only.
