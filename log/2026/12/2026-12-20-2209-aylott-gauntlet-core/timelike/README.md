# A1 · A later choice at the other end

**Survives for two distinct ends.** At 932f4ffe the frozen rule has no time
argument. Label A as already recorded and let B choose freely later. Apply the
[predeclared test](../../2026-12-20-2207-aylott-invalidator-gauntlet.md)
to the unconditional earlier bit. A model of two successive interventions on
the *same* end needs dynamics for release, memory and preparation. This test
cannot predict a Leggett–Garg statistic.

**Conditional argument.** For a real diagonal stretch, the first-end arc mixture
at port i has mass Dᵢ/S, with Dᵢ = ‖Teᵢ‖² and S = a²+b². The last arc at port j
has mass (eⱼᵀTeᵢ)²/Dᵢ when Dᵢ is positive, by integrating the Lambert half.
A zero first probability skips that branch. Their product is unchanged when
the order reverses (transpose the coupling). Summing over a complete pair of
ports j gives Dᵢ/S for any B orientation. This also covers orthogonal changes of
principal axes. With complex ports use conjugated analyzer components in the
contraction and squared moduli in this verification identity. The identity uses
the principal decomposition of a pair. It does not establish it for arbitrary
junctions. Mixing equal joint laws adds no preferred order.

**Numerically checked.** [Timelike.lean](Timelike.lean) calls both logical orders
and the actual average at 37 × 37 settings per preparation (36 linear director
angles in 5° steps and one circular basis). Before evaluating the A marginal,
it checks every cell, total mass and order disagreement. The [output](output.txt)
gives maxima over the sweep. The largest A+ range is below 8 × 10⁻¹⁶. The ++
cell moves by at least 0.5 for each preparation, so the sweep really changes
joint probabilities. Operational tolerance 10⁻¹². No experimental records used.

Run from the repository root.

```sh
cd theories/aylott
lake build
lake env lean --run ../../log/2026/12/2026-12-20-2209-aylott-gauntlet-core/timelike/Timelike.lean
```
