# dynamics/gw250114-ringdown

**What is asked.** A binary of two compact objects of nearly equal mass (detector-frame total 71.5 M☉, mass ratio
0.96, effective spins −0.03 and 0.11) merges. What are the frequency and damping time of the dominant ringing mode
of what is left?

**Data.** GW250114, the loudest binary-black-hole signal so far (network SNR about 80). The pSEOBNR analysis of the
whole signal lets the 220 and 440 modes deviate from Kerr and reconstructs **f₂₂₀ = 251.7 (+5.1 −5.0) Hz,
τ₂₂₀ = 4.09 (+0.42 −0.38) ms** (90 %; arXiv:2509.08099, p.5); the masses and spins are Table I of the discovery
paper (arXiv:2509.08054, PRL 135, 111403). Typed in [data/lvk-gw250114](../../../data/lvk-gw250114/PROVENANCE.md).

**Why it is here (invalidation).** The ringdown is the strong-field, dynamical regime that the static-field and
binary-pulsar evals do not reach: a theory must say what a merger leaves behind and how it rings. A Kerr black hole
of the mass and spin general relativity assigns from the inspiral rings at 249 Hz with τ = 4.08 ms. A theory with no
horizons (a star-like remnant, a surface, an echo), with extra fields that ring (scalar or vector modes), or with
corrections to the Kerr spectrum at the 2 % level in frequency (δf₂₂₀ = 0.02 ± 0.012) has to give its own numbers.
The analysis already bounds the coupling of dynamical Chern-Simons gravity (√α < 32 km).

| row | f₂₂₀ (Hz) | τ₂₂₀ (ms) | verdict (2026-12-20, no probes) |
|---|---|---|---|
| general-relativity | 249.0 | 4.08 | PASS, 0.4 σ (flag approximate: fits to numerical relativity, coefficients from memory) |

Every other row that claims the dynamics pack has no answer yet: an owned gap. Brans-Dicke would give the same
numbers (black holes in vacuum carry no scalar hair), but the row does not implement it.

**Weaknesses.**
- The inputs are general relativity's reading of the inspiral (NRSur7dq4). A theory with another inspiral would
  infer other masses; the eval tests consistency with that reading, as the LVK test does.
- The targets come from an analysis whose inspiral and merger are general relativity's; only the ringdown is free.
  The ringdown-only analysis (pyRing) is ten times less precise and is kept in the data, not scored.
- One event, the medians and 90 % intervals as printed; the posterior samples (public) were not used, so the
  correlation of f and τ is ignored.
