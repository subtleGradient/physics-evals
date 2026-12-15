# maccullagh-ether — the rotationally elastic ether

The nineteenth-century continuum model of the vacuum that got electromagnetism right, forty years before
it was recognized. James MacCullagh (1839) asked what elastic medium would carry light with the observed
laws of reflection and double refraction, and found that an ordinary elastic solid would not, but a
medium that resists the **rotation** of its elements, and not their change of shape, would. FitzGerald
(1880) pointed out that its equations are Maxwell's. Larmor (1894–1900) built matter out of it.

None of the historical papers is on this machine; the attributions are from memory. The physics does
not rest on them: the equivalence with Maxwell's equations is **checked by machine** in
[derivations/rotational_elasticity_is_maxwell.py](derivations/rotational_elasticity_is_maxwell.py).

## Postulates

**M1 — the medium.** A continuum with displacement u(x, t), inertia ρ, and energy stored only in rotation:

    L = (ρ/2) |∂u/∂t|² − (κ/2) |∇×u|².

**M2 — matter (Larmor).** An electron is a centre of intrinsic rotational strain of the same medium;
matter is a stable configuration of such centres, held together by the medium's own stresses.

## What follows

From M1 (sympy, ten checks, all exact):

- the equation of motion is ρ ∂²u/∂t² = −κ ∇×∇×u;
- with **D = ∇×u, H = ∂u/∂t, E = κD, B = ρH** this is Faraday's law, and the kinematic identity
  ∂(∇×u)/∂t = ∇×(∂u/∂t) is the Ampère–Maxwell law; ∇·D = 0 identically and ∂(∇·B)/∂t = 0;
- 1/ε₀ = κ, μ₀ = ρ, **c² = κ/ρ**; plane waves are transverse, with ω² = c²k² for every k (no
  dispersion, because the energy contains no length) and no compressional wave at all (MacCullagh's
  answer to the missing longitudinal light that sank the elastic-solid ethers);
- the elastic energy is (E·D + B·H)/2 and its flux is E×H (Poynting's theorem).

So magnetic field is the velocity of the medium and electric displacement is its twist.

From M1 + M2: the forces inside any rod or clock propagate at c, which is Lorentz's hypothesis with no
free ratio; a moving body is then a contracted, slowed copy of the resting one, and the round-trip
speed of light measured with such rods and clocks is isotropic. That calculation is the one in
[`ether-lorentz`](../ether-lorentz/) and is **borrowed** from it.

| observable | status | how |
|---|---|---|
| `lorentz.photon_time_of_flight` | derived (M1) | 0: ω² = c²k² exactly. Contrast [`ether-lattice`](../ether-lattice/), a medium with a spacing |
| `lorentz.light_speed_anisotropy` | derived (M1, M2), borrowed calculation | 0 at matter_to_light_speed_ratio = 1, which M2 implies |
| `lorentz.electron_kinetic_anisotropy` | derived (M1, M2), borrowed calculation | 0 |
| `lorentz.doppler_two_laser_resonance` | derived (M1, M2), borrowed calculation | ν_a = ν₁ν₂/ν_p |
| `freefall.eotvos_parameter`, `gw.polarization_content`, gravity, cosmology, atoms | not implemented | the model has no gravity and no quantum of action |

## Scores (2026-12-15)

| eval | verdict | closeness | χ²/dof |
|---|---|---|---|
| lorentz/light-speed-isotropy | PASS (0.5σ) | 99.5% | 0.63 |
| lorentz/electron-isotropy | PASS | 100% | 0.07 |
| lorentz/time-dilation-ives-stilwell | PASS (0.6σ) | 100% | 0.41 |
| lorentz/vacuum-dispersion-grb | PASS (0.4σ; own derivation) | 99.8% | 0.70 |
| lorentz/free-fall-universality, lorentz/gw-polarization | not implemented | | |

The three borrowed answers are `ether-lorentz`'s, digit for digit, and respond to the eval's handle
(the ratio of matter's limiting speed to light's) as that theory's do.

## What this model is for on the board

- It separates two things the Lorentz pack could confuse. **A medium is not what fails**; a medium
  whose rods and clocks are made of something else fails ([`ether-rigid`](../ether-rigid/), which is this
  model without M2). With M2 the medium is undetectable by these experiments for a reason internal to
  it: there is one wave speed because there is one medium.
- It is the constitutive model behind `ether-lorentz`'s first postulate ("Maxwell's equations hold in
  the ether frame"): here that postulate is a derived property of an elastic energy with two constants.
- It marks what a continuum model of the vacuum has to add next. The medium carries a transverse
  *vector* wave (rotation of elements). Gravity's waves are transverse *tensor* waves (shear of the
  metric); a one-field medium of this kind has no such mode, and no account of why all matter falls
  alike. `polarizable-vacuum` adds a scalar and fails on polarization; `fluid4d` takes the whole metric
  as the medium's state.

## Known failures and gaps

- **No gravity.** Abstains on every gravitational eval.
- **M2 is a programme, not a calculation.** Larmor showed the contraction to second order for
  electromagnetically bound systems; that nuclear and quantum forces share the medium's speed is assumed.
  The passes on the isotropy evals are therefore as strong as that assumption, exactly as in `ether-lorentz`.
- **A rotationally elastic solid is mechanically odd**: it resists rotation absolutely (relative to what?)
  and offers no resistance to shear or compression. Kelvin's gyrostatic models were attempts to
  realize it. The preferred frame remains in the model and is unobservable in these evals.
- **No charge quantum, no ħ**: nothing fixes the strength or size of a strain centre.

## References

From memory; none is on this machine.

- J. MacCullagh, "An essay towards a dynamical theory of crystalline reflexion and refraction", Trans. R. Irish Acad. 21, 17 (read 1839).
- G. F. FitzGerald, Phil. Trans. R. Soc. 171, 691 (1880).
- J. Larmor, "A dynamical theory of the electric and luminiferous medium", Phil. Trans. R. Soc. A 185, 719 (1894); *Aether and Matter* (1900).
- E. T. Whittaker, *A History of the Theories of Aether and Electricity* (1910).
