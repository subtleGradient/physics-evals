# bimetric-massive-gravity

**What it is.** The ghost-free theory of a massive graviton (de Rham, Gabadadze and Tolley 2010,
arXiv:1011.1232) and its extension with a second dynamical metric. The mass m is a free parameter. The
theory is studied because a mass of the order of the Hubble rate would change gravity on the scale of the
observable universe and might account for its acceleration: "the graviton mass is typically bounded to be
a few times the Hubble parameter today, that is m ≲ 10⁻³⁰ − 10⁻³³ eV" (de Rham's review, arXiv:1401.4173,
PDF p.7).

**What is declared.** m c² = ħH₀, the low end of that window, with the Hubble constant the eval supplies.

**What is computed.**

| observable | answer | measured | verdict |
|---|---|---|---|
| `gravity.graviton_mass` (dynamics/graviton-mass-bound) | 1.6 × 10⁻³³ eV | < 2.42 × 10⁻²³ eV at 90% | passes by ten orders of magnitude |
| `gw.speed` (dynamics/gw170817-speed) | c/v − 1 = ½(mc²/hf)² = 7 × 10⁻⁴² at 100 Hz | about 10⁻¹⁵ | passes by twenty-six orders |

**What is honest to say.** These two cells show that the gravitational-wave bounds do not reach the theory
where it is interesting; they are not evidence for it. The mass is postulated, so the first cell is
`postulated`. The tests that do constrain the theory are the ones this row does not compute: the
corrections to orbits left over by the Vainshtein screening (lunar laser ranging), the radiation of the
extra polarizations by binary pulsars, and cosmology, where the single-metric theory has no flat or closed
homogeneous solution (review, Sec. 12.2.1). The row's value for the wave speed uses a declared Hubble constant of
70 km/s/Mpc because that eval supplies none.

**How the general-relativity cells are treated.** Out of scope (treatment 3 of 3: borrow / own
calculation / out of scope). The source does say that general relativity is recovered near masses, but
through a nonlinear mechanism with computable residuals, so borrowing the status quo's solar-system
answers would hide exactly what is distinctive. They are left unanswered.

**Stances and invokes.** A graviton mass, a second metric and the Vainshtein mechanism, none observed.
Superluminal propagation on some backgrounds is allowed by the equations; whether that is harmless is
argued in the review (Sec. 10.6) and not settled.
