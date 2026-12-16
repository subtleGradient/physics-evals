# particle/neutrality-of-matter-sf6

**What is asked.** The net charge of a body made of given numbers of protons, electrons and neutrons, in units
of the elementary charge. The scored case is a molecule of SF₆ (70 protons, 70 electrons, 76 neutrons).
Observable `matter.net_charge`; one case, one number.

**Why these data.** That the proton's charge and the electron's cancel to many decimal places is among the
best-tested facts there is, and no eval asked for it. The paper (Bressi et al., arXiv:1102.2766, in
`~/Uploads/12_arxiv-tabletop-classic-experiments/millikan-fractional-charge/`) fills a spherical capacitor with
SF₆, drives it with an oscillating field, and listens for the acoustic resonance that charged molecules would
excite. Its result is a value with an error, ε_q = (−0.1 ± 1.1) × 10⁻²¹ per nucleon; its headline is a limit,
ε_q ≲ 10⁻²¹. The value is scored, the limit is not. Typed numbers:
[data/bressi-2011-neutrality/bressi2011.yaml](../../../data/bressi-2011-neutrality/bressi2011.yaml).

| | value | where |
|---|---|---|
| ε_q, charge per nucleon of the molecule in units of e | (−0.1 ± 1.1) × 10⁻²¹ | p.13 |
| nucleons in SF₆ | 146 | Table I, p.2 |
| target: charge of the molecule | (−15 ± 161) × 10⁻²¹ e | 146 × the line above |

## What is theory-laden

Listed in `eval.yaml`. The one to read first: the 36 determinations split by the sign of the bias voltage into
two groups with averages (+9.1 ± 1.4) and (−9.3 ± 1.6) × 10⁻²¹, each six standard deviations from zero. The authors
ascribe that to a spurious effect of unknown origin that changes sign with the excitation, and take the
half-sum. The published error assumes the cancellation is exact. It is used here as published.

## Who is favoured, and who answers

Every theory with exact neutrality is favoured. The status quo answers zero and derives it: the cancellation
of anomalies fixes the hypercharges of a generation up to one normalization, which makes the proton's charge
exactly opposite to the electron's and the neutron's zero (worked in `theories/status-quo/modules/charge_neutrality.py`,
with the exception it has to state: a right-handed neutrino with a Dirac mass only leaves room for a neutron
charge). The famous miss is `lyttleton-bondi-1959`: the proposal that a charge excess of two parts in 10¹⁸ per
hydrogen atom drives the expansion of the universe, which gives this molecule about 3 × 10⁵ in the eval's units.
That row's failure was known to the builder and it is named under `selected_for`.

## Known weaknesses

- One number, and its error rests on the cancellation described above.
- A passed null is cheap; the eval earns its place by the row it fails and by the off-grid questions (an ion, a
  helium atom, a hydrogen atom, a free neutron), which a theory that adds up charges answers and a table cannot.
- The paper's Table I lists a dozen earlier experiments (gas efflux, beam deflection, levitated bodies), but
  as one-sigma upper limits without central values; they are not scored. The free neutron's charge measured by
  beam deflection, which would separate the neutron from the proton-electron difference, is among them.
- The two other papers in the same folder (searches for free fractional charges in 17 mg and 70 mg of silicone
  oil, hep-ex/9910064 and hep-ex/0204003) found 1 and 0 anomalous drops. They are not an eval: no row predicts
  an abundance of free fractional charges per nucleon, and the printed limits could not be reproduced from the
  printed sample sizes without the authors' treatment of the charge range (0 drops in 4.5 × 10²² nucleons gives
  6.7 × 10⁻²³ at 95%, the paper prints 1.17 × 10⁻²²).
