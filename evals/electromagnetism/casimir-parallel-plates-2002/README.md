# electromagnetism/casimir-parallel-plates-2002

**What is asked.** Two neutral, parallel chromium-coated plates, 0.5 to 1.1 µm apart in vacuum at room temperature,
the residual voltage between them cancelled. The pressure is written P = K/d⁴: what is K?

**Data.** Bressi, Carugno, Onofrio and Ruoso, Phys. Rev. Lett. 88, 041804 (2002), arXiv:quant-ph/0203002, Eq. (4):
**K = (1.22 ± 0.18) × 10⁻²⁷ N m²**, from the frequency shift of a cantilever facing a rigid plate (1.2 × 1.2 mm²)
whose parallelism was set to 30 nm. Typed in [data/casimir-bressi-2002](../../../data/casimir-bressi-2002/PROVENANCE.md).
It is still the only measurement in Casimir's own geometry; the precise ones (Lamoreaux 1997, Mohideen and Roy 1998,
Decca et al. 2007) use a sphere and a plate.

**Why it is here (invalidation).** It is the plainest macroscopic consequence of the zero-point modes of the
quantized field. A classical field with no thermal radiation (classical electrodynamics at T = 0) puts no stress on
neutral plates and gives zero: 6.8 σ away. Any theory of light or of the vacuum that claims electromagnetism has to
give its K here: a medium whose ground state has no fluctuations, or a theory with no field quanta, fails it unless
it finds the force elsewhere.

| row | K (10⁻²⁷ N m²) | verdict (2026-12-20, no probes) |
|---|---|---|
| standard-model (QED, ideal conductors) | 1.300 | PASS, 0.4 σ (flag approximate) |
| maxwell-electrodynamics (no field in the gap) | 0 | FAIL, 6.8 σ |

Every other row that claims the electromagnetism pack has no answer: an owned gap.

**Weaknesses.**
- One number at 15 %. The finite conductivity of chromium (order 10 % at half a micrometre) and the thermal
  correction (a few per cent) are inside the error and not computed by the passing row.
- K comes from a ratio of two fitted coefficients; the electrostatic calibration also fixes the gap offset.
- The fit uses the nine smallest gaps; the authors say the curve misses the points between 1 and 2 µm.
- A theory whose force is not a power −4 of the gap is scored on the coefficient it gives across the range.
