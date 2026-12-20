# quantum/positron-talbot-lau-2019 (shown, not counted)

**What is asked.** Single positrons (one every 10 ms, 10 ns in flight) pass two gratings of periods 1.210 and
1.004 µm, 118.1 mm apart, and land one by one in a nuclear emulsion 573 mm further on, where fringes of period
5.9 µm build up. The geometry is set for the largest contrast at 14 keV. At 16, 11, 9 and 8 keV, what is the
fringe contrast divided by the contrast at 14 keV?

**Data.** Sala et al., Sci. Adv. 5, eaav7610 (2019), CC BY-NC 4.0, Table 1: contrast 45.8 ± 1.5, 49.1 ± 0.5,
43.6 ± 0.8, 26.7 ± 0.8, 14.4 ± 0.8 % at 16, 14, 11, 9, 8 keV; ratios 0.93, 0.89, 0.54, 0.29. Typed in
[data/positron-talbot-lau-2019](../../../data/positron-talbot-lau-2019/PROVENANCE.md).

**Why it is here (invalidation).** It is the double-slit question for matter, and the first one with
antimatter: does a particle that is detected as a point travel as a wave of length h/p? The fringe period alone
does not decide it, since ballistic particles through the same two gratings cast a shadow (moiré) of the same
period. The energy does: a shadow does not depend on it, a wave does, because the Talbot parameter
ξ = λL1L2/d2²(L1+L2) moves with λ = h/p (ξ = 1.00 at 14 keV, a revival; 1.32 at 8 keV). A theory in which a
positron is a classical particle, or has no wavelength set by its momentum, answers 1 at every energy and fails.

| row | relative contrast (16, 11, 9, 8 keV) | verdict (2026-12-20, no probes) |
|---|---|---|
| standard-model (own code: free Dirac positron, Fresnel propagation, Born rule; [module](../../../theories/standard-model/modules/matter_waves.py)) | 0.98, 0.92, 0.71, 0.52 | PASS, χ²/dof 0.89 with the allowance |
| ballistic particles (no row; by hand) | 1, 1, 1, 1 | would FAIL, χ²/dof 8.0 |
| measured | 0.93, 0.89, 0.54, 0.29 | |

No other row answers. quantum-theory is the framework without a Hamiltonian or constants and cannot give a
wavelength; pilot-wave, csl, csl-adler and diosi-penrose would give the same number (for one positron the
collapse rates are negligible) but none has matter-wave code of its own, and the eval is not counted, so none
gains a gap by staying silent.

**Weaknesses (and why it is not counted).**
- With the printed errors (0.017 to 0.032 on the ratios) the ideal wave answer **fails** at 9 keV (9σ) and
  8 keV (13σ), and no single open fraction of the gratings fits all four energies. The authors call their own
  model "only suitable for a qualitative comparison" (p.5). The gap is the apparatus (real gratings, partial
  coherence, positrons crossing the bars at higher energies), not described in numbers a theory could use.
- The error is therefore an allowance of 0.15 per ratio, set by a builder who knew it passes the wave and fails
  the shadow: `counts: false`, as for [delayed-choice-single-photon-2006](../delayed-choice-single-photon-2006/README.md).
- Four ratios from one table; the per-view contrasts are a figure and were not digitised.
- What would make a counted matter-wave double-slit eval (far-field fringe spacings with errors from neutrons,
  atoms, molecules or electrons) is listed with its blocker in [evals/PLANNED.yaml](../../PLANNED.yaml).
