# particle/electron-anomaly

**Question.** By how much does the electron's magnetic moment exceed one Bohr
magneton, a = (g − 2)/2?

**Why this eval.** It is the most precisely verified prediction in physics and
it is graded by construction: the first term, α/2π, gets three digits; each
further order of QED gets about three more. A theory that "explains g − 2" by
writing down α/2π is exactly three digits into a twelve-digit measurement, and
this eval says so in bits.

**Data.** PDG 2025 average of Penning-trap measurements,
a = 1 159 652 180.62(12) × 10⁻¹², from the PDG database by script.

**The error is not the experimental one, on purpose.** Every theory needs α.
The CODATA α that the harness hands out was adjusted *using this measurement*
(through five-loop QED), so the last digits of any prediction made with it are
circular. The determinations of α that do not use the anomaly, from the recoil
of rubidium and caesium atoms, disagree with each other by 5.5σ (PDG 2024,
p. 186; typed in [`data/pdg-rpp-typed/electroweak_inputs.yaml`](../../../data/pdg-rpp-typed/electroweak_inputs.yaml)).
The eval's σ is therefore

    σ² = (1.18 × 10⁻¹³)² + (a × 5.8 × 10⁻¹⁰)²  →  σ = 6.9 × 10⁻¹³,

the second term being half the Rb–Cs spread carried through a ∝ α. The eval
tests the anomaly to 6 parts in 10¹⁰, not to 1 part in 10¹⁰.

**Results (2026-12-15).**

| theory | a × 10¹² | residual × 10¹² | verdict | closeness |
|---|---|---|---|---|
| measured | 1 159 652 180.62 | | | |
| status-quo: QED to five loops + muon loop | 1 159 652 178.83 | −1.79 | PASS (2.6σ); within its own ±2.8: PASS | 95.7% |
| sm-lowest-order: α/2π | 1 161 409 732 | +1 757 551 | FAIL | 33.5% |
| asymmetric-tensor: α/2π (Cheat Sheet, L727) | 1 161 409 732 | +1 757 551 | FAIL | 33.5% |
| newton | | | ABSTAIN | |

The status-quo residual is the hadronic vacuum polarization (+1.7 × 10⁻¹²) and
the weak loops, which that implementation leaves out and declares. The
Schwinger term alone is high by 0.15%: right to three digits, which is the
33.5%.

**Known weaknesses.**

- One datum, no probe (the anomaly does not respond to the electron's own mass
  in QED, so there is nothing honest to jitter). A hard-coded answer is caught
  only by the literal count (3.3 bits per digit typed, against the 32 bits the
  datum is worth).
- The allowance for α assumes a ∝ α (see `theory_laden`).
- The four- and five-loop coefficients used by status-quo were typed from the
  literature from memory (no copy of the papers on this machine); they are
  declared as parameters of that theory with that caveat. The two- and
  three-loop coefficients are computed from their closed forms.
- The muon is not asked. Its anomaly needs the hadronic vacuum polarization, on
  which the consensus itself is divided; that deserves its own eval.

**Selftest (2026-12-15).** noise: FAIL. oracle: PASS at 100%, caught by the
literal count. Mutation detected.
