# brans-dicke

The scalar-tensor theory of Jordan, Fierz, Brans and Dicke. Gravity is the
metric of general relativity plus one massless scalar field φ whose local value
sets the strength of gravity, G ∝ 1/φ. Matter couples to the metric alone. One
dimensionless coupling ω; general relativity is ω → ∞.

Declared at **ω = 5**, on purpose: a coupling of order one, where the scalar
field does something. The solar system requires ω > 40,000 (Will,
arXiv:1403.7377, p.42). The theory is here as the classic rival and as the
comparator that the Nordtvedt and G-dot evals need; nobody is asked to believe
in ω = 5.

| observable | Brans–Dicke | at ω = 5 | source |
|---|---|---|---|
| light deflection, Shapiro delay | (1 + γ)/2 of Einstein's, γ = (1+ω)/(2+ω) | 0.929 | Will, Table 3 |
| perihelion advance | (2 + 2γ − β)/3, β = 1 | 0.905 | Will, Table 3, Eq. 64 |
| geodetic precession | (1 + 2γ)/3 | 0.905 | parallel transport in the PPN metric |
| frame dragging | (1 + γ)/2 | 0.929 | Will, Eq. 69 |
| black-hole shadow | as general relativity | 1 | Will, Sec. 5.4 |
| wave speed | c (tensor and scalar) | | linearized field equations |
| extra acceleration at the planets | 0 | | massless scalar: 1/r² |
| Nordtvedt parameter η | 1/(2 + ω) | 0.143 | Will, p.46 |
| Ġ/G | −H₀/(1 + ω) in a matter-dominated flat universe | −1.2×10⁻¹¹/yr | `derivations/bd_cosmology.py` |
| α₁, α₂, ξ | 0 | | Will, Table 3 |
| binary pulsars | abstains | | needs neutron-star sensitivities (Will, Table 6) |

## What is and is not derived here

- The weak-field answers use the PPN metric truncated at first post-Newtonian
  order with the γ and β of Will's Table 3, evaluated by the exact-geodesic
  library. The exact static solution of the theory is not in a source on this
  machine, so nothing is claimed for strong fields except the black-hole
  statement Will quotes.
- Ġ/G is the power-law solution for pressureless matter, derived and checked
  symbolically in `derivations/bd_cosmology.py` (the field equations used there
  are written from memory of the standard form; no source on this machine
  prints them). The real universe has a
  cosmological constant, and the present rate then depends on how vacuum
  energy is coupled to the scalar; it stays of order H₀/ω. The observable is
  declared `postulated` for that reason. Even a rate seven times smaller fails
  the lunar-ranging bound by more than a hundred standard deviations.
- Binary pulsars: the equations of motion and energy flux are in Will's
  Sec. 5.4, but every term carries the sensitivities s_A = d ln M_A/d ln φ of
  the neutron stars, which need an equation of state. The theory abstains, and
  that understates what it could say: for ω = 5 and any plausible sensitivity
  the Einstein delay and periastron advance would be off at the percent level.
