# quantum/bell-atoms-munich-2016

**What is asked.** Two rubidium atoms, 398 m apart, are put into an entangled spin state by a heralding
signal. Each side then measures along one of two directions, chosen at random so late that the other side
cannot know the choice. For each of the four pairs of directions: the correlation of the two results.

**Data.** The group's own event tables for the two runs it published (15 April and 14 June 2016; the
second was announced in advance and streamed in public), from its 2026 Zenodo archive. Each row is one
heralded event: which Bell state was heralded, the two settings, the two results. The eval counts them
([../_shared.py](../_shared.py)); with the experimenters' stopping rule (the first 5000 events per state)
the counts reproduce every integer of Tables S8 and S10 of the paper.

| run | state | E(0°,−45°) | E(0°,45°) | E(90°,−45°) | E(90°,45°) | S | role |
|---|---|---|---|---|---|---|---|
| April | Ψ− | −0.511 ± 0.024 | −0.615 ± 0.022 | +0.608 ± 0.023 | −0.507 ± 0.025 | 2.240 ± 0.047 | scored |
| April | Ψ+ | −0.535 ± 0.024 | −0.603 ± 0.023 | −0.603 ± 0.022 | +0.463 ± 0.025 | 2.204 ± 0.047 | calibration |
| June | Ψ− | −0.636 ± 0.021 | −0.407 ± 0.026 | +0.470 ± 0.025 | −0.620 ± 0.022 | 2.134 ± 0.048 | scored |
| June | Ψ+ | −0.580 ± 0.023 | −0.478 ± 0.025 | −0.444 ± 0.026 | +0.555 ± 0.023 | 2.057 ± 0.048 | calibration |

(Counted here; S = |E₁ + E₂| + |E₃ − E₄|, the paper's Eq. 1. A local model has S ≤ 2.)

**Why a calibration sample.** Ideal quantum theory gives |E| = 0.707 and S = 2.83; the experiment measures
|E| near 0.55 because the heralded state and the read-out are imperfect, and the paper gives no
independent number for that. So the question offers the other heralded state of the same run as a sample
of the same apparatus. Quantum theory draws two numbers from it (a visibility and an offset between the
two laboratories' axes); a local model may draw what it likes and is still bound by S ≤ 2.

**Error model.** Binomial, per correlator; stated in `eval.yaml` before any theory was run. The strict
verdict treats a prediction as exact, so the noise of the calibration sample counts against whoever
uses it.

**Weaknesses.**
- Two cases, eight numbers. The scored sample (Ψ−) was chosen after reading the paper's tables; see
  `theory_laden`.
- The excess over the local bound in the scored samples is 5.1 and 2.8 standard deviations. This eval
  alone is a strong but not overwhelming case against local models; the paper's own figure (6.7σ) uses
  both states of the April run.
- The calibration assumes nothing, but a theory that uses it assumes the two heralded states share the
  apparatus's imperfections.
- Superdeterminism is not tested by this or any Bell experiment.

**What a classical continuum model of space has to say.** If its dynamics are local (influences travel
through the medium no faster than light) and the two settings are free, it is a local hidden-variable
theory and must give four correlators with S ≤ 2: at best the answers of `local-hidden-variables`. To
give the measured values it needs something that connects the two atoms outside the light cone at the
moment of measurement, and then it should declare `ftl: allowed` and `entanglement: real` in its claims
and say what carries the connection.
