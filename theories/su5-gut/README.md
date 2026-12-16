# su5-gut

Minimal SU(5) grand unification with the Standard Model's particle content: a historical row, the
famous miss of gauge-coupling unification.

## What is claimed

The three gauge groups of the Standard Model are subgroups of one simple group, SU(5) (Georgi and
Glashow 1974). Above the scale where SU(5) breaks there is one coupling. Below it the three couplings
run apart, each at a rate fixed by the particles that carry its charge (Georgi, Quinn and Weinberg
1974). With no new particles between the Z mass and the unification scale, two measured couplings
fix the third. The model also predicts that the proton decays.

## What is computed here

`modules/unification.py` integrates the two-loop renormalization-group equations of the three gauge
couplings with the Standard Model's content from the Z mass upward, and finds the alpha_s(M_Z) for
which all three meet, given the eval's 1/alpha and sin^2(theta_W):

    python3 theories/su5-gut/derivations/unification_report.py
    alpha_s(M_Z) = 0.0738 at two loops, 0.0711 at one loop;  the couplings meet at 1.1e13 GeV

The measured value is 0.1180 +- 0.0009. The stated uncertainty, half the difference between the two
orders (0.0013), does not come near the gap: `particle/gauge-coupling-unification` FAILS. Put the
other way round, as it was in the 1970s and 80s: from alpha and alpha_s the model predicts
sin^2(theta_W) near 0.21, and the measured 0.2313 excludes it.

## What is honest to claim

- The miss is robust: no choice within the model moves 0.074 to 0.118. Threshold corrections from
  the heavy SU(5) particles are a few per cent.
- The second failure is not on this board. With the couplings meeting near 1e13 to 1e15 GeV the
  proton lifetime comes out far below the experimental limit (above 1e34 years for the main channel,
  from memory). There is no eval for proton decay; see docs/WISHLIST_alternatives.md.
- The two-loop coefficients were typed from memory. The one-loop answer, which needs only
  (41/10, -19/6, -7), already gives the result.
- The eval was written by the same hand, knowing that this row would fail it and `susy-gut` would not.

## Out of scope

Everything else. The fermion mass relations of SU(5) (the bottom and tau masses meeting at the
unification scale) have no eval.

## References

Cited from memory; none is on this machine.

- H. Georgi and S. L. Glashow, Phys. Rev. Lett. 32, 438 (1974).
- H. Georgi, H. R. Quinn and S. Weinberg, Phys. Rev. Lett. 33, 451 (1974).
- U. Amaldi, W. de Boer and H. Furstenau, Phys. Lett. B 260, 447 (1991).
- M. E. Machacek and M. T. Vaughn, Nucl. Phys. B 222, 83 (1983).

## Proton decay (added in session 3 by pk-limits; additive files)

`modules/proton_decay.py` and `observables.d/proton_decay.yaml` answer `particle/proton-decay-superkamiokande`
(counts in 306 kiloton-years of water; an exclusion test scored on the count, not on the limit).

- What is postulated: the X and Y bosons have a mass of the order of the scale where the couplings meet.
- What is adopted and not derived: the dimensional estimate Γ ≈ α_GUT² m_p⁵ / M⁴ (Nath and Fileviez Perez,
  hep-ph/0601023, Eq. 33, p.22 of the PDF in `~/Uploads/01c_arxiv-outsider-toes/gut-proton-decay/`). The cell's
  status is `postulated`.
- The scale is this row's own: where α₁ and α₂ meet at two loops, 1.06 × 10¹³ GeV, with 1/α_GUT = 42.2. That gives a
  lifetime of 6.4 × 10²³ years and 6 × 10¹⁰ expected events in the e⁺π⁰ search, where 0 were seen over a background
  of 0.61. FAIL, by a margin that no factor in the estimate touches.
- The historical route fixed the scale from α and the strong coupling: 4.2 × 10¹⁴ GeV and 1.5 × 10³⁰ years at two
  loops, 1.0 × 10³¹ years at one loop (`derivations/proton_lifetime_report.py`). The experimenters quote
  10^(31±1) years for the model (arXiv:1610.03597, p.2). That would be about 26 000 events: also a FAIL. The row
  does not take this route because it would carry the measured strong coupling, which its other cell is scored on.
- p → μ⁺π⁰ is unanswered: the branching fraction needs the mixing of the generations at the unification scale.
- No uncertainty is returned. The review calls such estimates good to a factor of ten; a Gaussian error bar of
  that size on 10¹⁰ events would reach zero and hide the miss.

The sentence above that "there is no eval for proton decay" is superseded by this section.
