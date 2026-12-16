# particle/proton-decay-superkamiokande

**What is asked.** Given the number of proton-years in which a decay p → e⁺π⁰ (or p → μ⁺π⁰) would have been
recorded, how many were recorded beyond the simulated background? A theory answers with its partial decay
rate per proton times the exposure. Observable `proton.decay_signal_events`; two cases, one per mode.

**Why these data.** Proton decay is the prediction grand unification is known for. The board already scores
the meeting of the gauge couplings (`particle/gauge-coupling-unification`), where the supersymmetric version
does well; this is the measurement on which the minimal version died. The paper
(arXiv:1610.03597, in `~/Uploads/01c_arxiv-outsider-toes/gut-proton-decay/`) prints, per detector period and
momentum box, the exposure, the selection efficiency, the expected background and the observed count
(Table I, p.6). Those are typed in [data/superk-proton-decay-2016/table1.yaml](../../../data/superk-proton-decay-2016/table1.yaml).

## The datum is a limit. How it is scored

The published result is one-sided: τ/B > 1.6 × 10³⁴ years (e⁺π⁰) and > 7.7 × 10³³ years (μ⁺π⁰) at 90%
confidence. A limit is not a measurement and is not scored as one. What was measured is a count:

| mode | efficiency-weighted exposure | observed | expected background | target (observed − background) | sigma |
|---|---|---|---|---|---|
| e⁺π⁰ | 118.5 kt·yr = 3.964 × 10³⁴ proton-years | 0 | 0.61 | −0.61 events | 2.30 |
| μ⁺π⁰ | 106.1 kt·yr = 3.547 × 10³⁴ proton-years | 2 | 0.87 | +1.13 events | 2.74 |

The harness scores numbers with Gaussian errors; a count of 0 or 2 is Poisson. The stand-in, fixed before any
theory was run: with a flat prior on the signal s ≥ 0 the posterior is e^−(s+b) (s+b)ⁿ (the experimenters'
Eq. 1 without the systematic priors); its 90% upper point s₉₀ is put 1.2816 σ above the target. To that are
added in quadrature the background systematic (about 30%, Table II) and the efficiency systematic (10% and 18%
in the two boxes) taken at s₉₀. The parts are in each case's `meta.sigma_parts`.

The stand-in is exact at 90% and approximate elsewhere. For zero observed events the true probability of
seeing nothing when s + b = 6.5 is 0.15%, which is 3.2 σ; the Gaussian says 2.8 σ. So the Gaussian is
somewhat lenient above the limit. Because the errors are ours, the verdict is a band in χ² per degree of
freedom: PASS up to 2, TENSION up to 4, FAIL beyond. For a theory with signal only in e⁺π⁰ that means PASS
below 3.9 events (partial lifetime above 1.0 × 10³⁴ years) and FAIL above 5.8 events (below 6.8 × 10³³ years).

**Check of the reduction against the printed limits (not used for scoring).** Exposure / s₉₀ gives
1.72 × 10³⁴ years and 7.8 × 10³³ years; the paper prints 1.6 × 10³⁴ and 7.7 × 10³³ from a combination of the
eight period-by-box searches with priors for the systematic errors.

## What is theory-laden

Listed in `eval.yaml`. The main ones: the efficiencies for the eight bound protons of each water molecule
come from a nuclear model (Fermi motion, pion rescattering, correlated decays); the background is a
simulation of atmospheric neutrinos; the selection assumes a two-body decay at rest into exactly these
particles, so a theory in which the proton decays mostly to a kaon and a neutrino is not tested here.

## Who is favoured, and who answers

Every theory that conserves baryon number is favoured by this eval existing. The status quo answers zero
(baryon number is an accidental symmetry of the Standard Model) and passes, as any null passes: cheaply.
The eval earns its place by failing `su5-gut`, whose unification scale gives a lifetime many orders of
magnitude too short: 6.4 × 10²³ years from the row's own meeting scale, 1.5 × 10³⁰ years by the historical
route. The row returns no uncertainty, on purpose. The prediction the experimenters quote for the model is
10^(31±1) years (p.2 of the paper), a band of two decades; its upper end, 10³² years, would still be about
400 events. The FAIL is of the central value by many decades and does not hang on the missing error bar. Both grand-unified rows are named under `selected_for`: their outcomes were known to
the builder.

## Known weaknesses

- Two numbers; no holdout.
- A passed exclusion test says little. A theory that predicts 1 event and a theory that predicts none are
  not told apart; only the next detectors can do that (the off-grid probe asks for ten times the exposure).
- The e⁺π⁰ and μ⁺π⁰ searches share the detector simulation and are scored as independent.
- No other decay mode is on this machine with counts. The mode that matters for minimal supersymmetric SU(5),
  p → K⁺ν̄, is quoted in the review hep-ph/0601023 as a limit only, without counts, and is not an eval.
