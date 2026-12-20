# quantum/multipath-interference-2017

**What is asked.** The double slit generalised: light in a five-path interferometer whose paths can be blocked one by
one. With the rate p_S for each set S of open paths, the k-path term is the alternating sum over all subsets
(three paths: p_ABC − p_AB − p_AC − p_BC + p_A + p_B + p_C − p_0), normalised by the pairwise interference. What are
the three-, four- and five-path terms κ₃, κ₄, κ₅, for laser light, for unheralded photons and for heralded single
photons?

**Data.** Kauten et al., New J. Phys. 19, 033017 (2017), arXiv:1508.03253, Table II (corrected for detector
nonlinearity): laser (0.0 ± 3.1, 4.3 ± 4.4, 4.2 ± 5.1) × 10⁻⁵; unheralded (1.3 ± 1.8, −1.6 ± 2.1, −3.8 ± 4.0) × 10⁻⁴;
heralded (0.0 ± 1.6, 0.6 ± 1.8, −2.7 ± 2.9) × 10⁻³. Typed in
[data/sorkin-kauten-2017](../../../data/sorkin-kauten-2017/PROVENANCE.md). The first such test was the three-slit
experiment of Sinha et al. (Science 2010), at 10⁻².

**Why it is here (invalidation).** Born's rule, that a probability is the square of a sum of amplitudes, allows
interference only between pairs of paths (Sorkin 1994): the k ≥ 3 terms vanish identically. Theories that change
the rule (generalized probabilistic theories, density-cube and quaternionic extensions, some nonlinear and
emergent-quantum proposals) predict them; this bounds them at 3 × 10⁻⁵ of the pairwise term for classical light and
2 × 10⁻³ for single photons. It is the board's first multi-slit question: the double slit itself (a fringe spacing
from h/mv) is still a placeholder.

| row | κ | verdict (2026-12-20, no probes) |
|---|---|---|
| quantum-theory, standard-model (own copies); pilot-wave, csl, csl-adler, diosi-penrose (borrowed) | 0 (rounding, 1e-16) | PASS, 0.2 σ |
| semiclassical-radiation (intensity of a classical field) | 0 | PASS, 0.2 σ |

Rows claiming the quantum pack with no answer (owned gaps): fluid4d, light-corpuscles, local-hidden-variables,
lerner-static-euclidean, eng-qutip. A null test without a symmetry-breaking handle: every passing row answers a
constant and is flagged insensitive with probes on.

**Weaknesses.**
- The corrections subtract the apparent term that the detectors' nonlinearity produces, computed with quantum theory
  from a tomography of the interferometer; the raw laser κ₃ is (9.7 ± 0.1) × 10⁻⁵ (Table I, in meta).
- No row on the board predicts a non-zero term, so the eval separates nothing yet; it constrains future rows.
- Classical wave optics also gives zero: the test is of the squaring rule, not of quantization.
