# particle/three-jet-angular (shown, not counted)

**What is asked.** In e⁺e⁻ → three jets at the Z, order the jets by energy, x₁ ≥ x₂ ≥ x₃ with
xᵢ = 2Eᵢ/√s and x₁ + x₂ + x₃ = 2. Given the mean x₁ of a sample, what is the mean of
|x₂ − x₃|/x₁? For massless jets this is the cosine of the Ellis–Karliner angle: the angle
between the fastest jet and the axis of the other two, seen in their rest frame. It measures how
unequally the two slower jets share the energy the fastest one leaves.

**Why it decides the spin of the gluon.** A quark that radiates a spin-1 quantum does so with a
spectrum that rises towards soft and collinear emission, so one of the slower jets is usually much
slower than the other and the mean cosine is large. A spin-0 quantum coupled by a Yukawa vertex is
radiated with a flat spectrum, and the mean is smaller. At fixed x₁ neither the size of the
coupling nor the colour factor enters: the question isolates the spin.

**Data.** L3, 43 000 three-jet events from Z decays (Phys. Lett. B 263 (1991) 551, Table 3), read
from the HEPData JSON ([provenance](../../../data/hepdata-qcd-jets/PROVENANCE.md)). Six bins; the
record gives the means of x₂, of x₃ and of |x₂ − x₃|/x₁ in each. The first two fix the input
(x₁ = 2 − ⟨x₂⟩ − ⟨x₃⟩, from 0.974 down to 0.748); the third is the target (0.681 down to 0.142,
published errors 0.010 to 0.011).

**Error model (fixed before any theory was run through the harness).** The published error of the
target, plus the error of the input carried to the target: the errors of ⟨x₂⟩ and ⟨x₃⟩ in
quadrature (0.007 to 0.008 on x₁), multiplied by the slope of the measured target against x₁
between neighbouring bins (2 to 3). That gives 0.018 to 0.025 per bin, about twice the published
error: it is deliberately the larger reading, because the record gives no correlation between the
columns. Bins are taken as uncorrelated.

What the author had computed before writing this down: the lowest-order spin-1 and spin-0 means at
the six x₁, in a scratch script, to check that the columns of the table had been read correctly (the
spin-1 numbers came out within 0.05 of the data, the spin-0 numbers 0.18 low in the first bin).
The error model was chosen after seeing those numbers, on the grounds above, and has not been
touched since. The eval is therefore `selected_for` all three rows below.

**Why it is not counted.** The error model is this eval's own and was settled after the
lowest-order numbers had been seen (previous paragraph). It decides the status quo's verdict: with
the published errors alone lowest-order QCD has χ² = 46 for 6 points and fails; with the error of
the input carried in, 13.3, and passes. An independent reviewer asked for the eval to be shown
and not counted, and that is what `counts: false` records. The scalar gluon fails under either
reading (χ² = 167 with the wide errors, above 600 with the published ones).

**Results (2026-12-15, first run).**

| theory | verdict | closeness | χ² (6 points) | χ² with its own stated uncertainty |
|---|---|---|---|---|
| status-quo (QCD, spin-1 gluon, lowest order) | PASS (2.1σ) | 86.9% | 13.3 | 2.0 |
| abelian-qcd (one neutral vector gluon) | PASS (2.1σ), identical answer | 86.9% | 13.3 | 2.0 |
| scalar-gluon (spin-0 colour octet) | FAIL (12σ) | 52.6% | 166.8 | 18.8 |

Answers against data, bin by bin:

| x₁ | measured | spin 1 | spin 0 |
|---|---|---|---|
| 0.974 | 0.681 ± 0.010 | 0.669 | 0.502 |
| 0.940 | 0.596 ± 0.010 | 0.565 | 0.470 |
| 0.892 | 0.500 ± 0.010 | 0.453 | 0.407 |
| 0.841 | 0.373 ± 0.010 | 0.348 | 0.329 |
| 0.792 | 0.263 ± 0.011 | 0.253 | 0.247 |
| 0.748 | 0.142 ± 0.011 | 0.168 | 0.166 |

**What is honest to claim.** The spin-0 gluon is excluded by the two bins where the fastest jet
has more than 93% of the beam energy (it is low by 0.18 and 0.13, nine and seven times the error
used here). Below x₁ = 0.85 the two spins give the same answer to within the errors, and the data
do not choose. Lowest-order QCD is not a good description in detail: it is low by 0.03 to 0.05 in
the second and third bins and high in the last, 3σ to 5σ of the published errors alone. L3 found
agreement at the next order; that order is not computed in this repository, and the status quo's
pass here rests on the wide reading of the input error, not on its calculation being complete.
If the scalar theory is given the same 11.5% allowance for an uncomputed next order that the status
quo states for itself, its misfit falls to 2.8σ: the exclusion stands on the published errors and
does not survive a generous theory error. The abelian theory cannot be told from QCD here, as
expected: one radiated gluon does not know whether gluons carry colour.

**Who is favoured by this eval existing.** QCD. The data were corrected from hadrons to partons
with a Monte Carlo that contains spin-1 gluons; the observable and the binning were chosen by L3 to
show the difference from the scalar model; and the author knew the outcome. It is a check of a
claim made in 1991, not a test that could have surprised.

**Known weaknesses.**

- Six numbers from one experiment. OPAL's distributions of x₂ and of the Ellis–Karliner angle
  (HEPData ins317142) would triple the evidence, but the record does not carry the event selection
  and the paper is not on this machine (see the provenance file).
- A theory is asked at the mean x₁ of a bin, not for an average over the bin; the spread of x₁
  within a bin is not in the record.
- The x₁ of the input is reconstructed from the jet directions under the assumption of massless
  jets. The bins of the table are in the measured mass of the two slower jets, which is not
  1 − x₁ for real jets.
- Orientation of the event plane (TASSO 1990, ins282845) would be an independent test of the
  gluon spin; the table in the record is empty.

**Selftest (2026-12-15).** noise: FAIL, closeness −14%, χ²/dof 362. oracle: PASS at 100% and
flagged `lookup-like`. Mutation detected (χ²/dof 4.2). Provenance verified.
