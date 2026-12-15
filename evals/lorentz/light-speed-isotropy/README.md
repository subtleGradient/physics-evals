# lorentz/light-speed-isotropy

**Question.** A laboratory moves at speed *v* through the frame in which the theory's medium (if it
has one) is at rest. Light runs back and forth along a solid length standard. By what fraction
does the two-way speed across the motion exceed the two-way speed along it?

    dc_over_c = [c₂(⊥) − c₂(∥)] / c

This is the Michelson–Morley question in its modern form: two orthogonal optical resonators on a
turntable, whose resonance frequencies ν = m·c₂/2L are compared while the apparatus and the Earth
rotate.

**Why it is first in the pack.** It is the cheapest test that a theory with a medium can fail. A
rigid ether predicts (v/c)²/2 = 7.6 × 10⁻⁷ for the Sun's motion against the microwave background;
the measurement is zero to 1.2 × 10⁻¹⁷.

## What the theory sees

| input | meaning |
|---|---|
| `frame` | `"cmb"`, `"sun"` or `"earth"`: which frame is hypothesised to be the rest frame. A label. |
| `lab_speed_kms` | speed of the laboratory through that frame: 370, 29.68, 0.280 km/s |
| `cavity` | `"vacuum"` (Fabry–Pérot on a fused-silica block) or `"sapphire"` (whispering-gallery modes inside a crystal) |
| `matter_to_light_speed_ratio` | the null handle, 1 in the real world (below) |

Each case asks for one output, named after the frame (`dc_over_c_cmb`, `dc_over_c_sun`,
`dc_over_c_earth`), because the ignorance prior is ±2(v/c)² of that frame. A theory answers every
requested name with the same function of the inputs.

## What a derivation of zero requires

An exactly Lorentz-invariant theory answers zero at any speed, and so does a table of zeros. To
tell them apart the eval gives the theory one more number, *r* = `matter_to_light_speed_ratio`:
the limiting speed of the matter of which the length standard is made, divided by the speed of
light, both in the rest frame. In the real world *r* = 1 (this is the parameter *c* of the c²
formalism and 1 + κ̃_tr of the Standard-Model Extension; see Will, arXiv:1403.7377, Sec. 2.1.2).

A theory that *derives* the null has to say why a moving rod is the right length. The known
answer (Lorentz 1904, Bell 1976) is that a rod is an equilibrium of fields that obey the same wave
equation as light, so it contracts by √(1 − v²/c_m²) with the matter's own limiting speed c_m.
Then, with β = v/c and q² = (1 − β²)/(1 − β²/r²),

    dc_over_c = q − q²   ≈ (β²/2)(1 − 1/r²)

which is zero at r = 1 and (β²/2) for a rigid rod (r → ∞). The jitter probe scales `lab_speed_kms`
and `r` by 0.1%: a derived null responds to *r*; a rigid ether responds to *v* (elasticity 2); a
theory that responds to neither is flagged `asserted-null`. For a continuum model this means: the
equilibrium size of whatever its rods are made of must be computed from the same dynamics that
carries its light. Writing "the rod contracts by √(1 − β²)" is an assertion, and is flagged.

## Data

| case | frame, *v* | measured A = dc_over_c/(v/c)² | how |
|---|---|---|---|
| `herrmann2009-cmb` | cmb, 370 km/s | (−4 ± 8) × 10⁻¹² | published Robertson–Mansouri–Sexl fit, arXiv:1002.1284 Sec. II B |
| `nagel2015-cmb` | cmb, 370 km/s | (0.0 ± 1.2) × 10⁻¹² | our projection of the published κ̃e− on the velocity tensor, arXiv:1412.6954 Table 1 |
| `nagel2015-sun` | sun, 29.68 km/s | (−6 ± 4) × 10⁻¹⁰ | published κ̃_tr (A = κ̃_tr in the frame where light is isotropic) |
| `herrmann2009-earth` | earth, 0.280 km/s | (0.5 ± 27) × 10⁻⁶ | year-mean lab-fixed amplitude C0 = (A/2)(v/c)² |

The targets are A(v/c)². The three frames are three hypotheses about where a medium rests: with
the microwave background, with the solar system, or carried along with the Earth's centre (but
not with its rotation). A medium that co-rotates with the laboratory is not tested by any
interferometer of this kind.

**Reductions of ours** (code in [`../_shared.py`](../_shared.py), cross-checks in
[`../check_reductions.py`](../check_reductions.py)):

- *κ̃e− → A.* A cavity along the unit vector **p** has δν/ν = ½ **p**·κ̃e−·**p**; a preferred-frame
  effect is κ̃e− = −2A(**ββ**ᵀ − β²/3). We fit A to the five published components by least squares
  with the published errors, taken as uncorrelated.
- *Direction of the CMB apex.* No file on this machine gives it, and the right ascension printed
  in arXiv:1002.1284 (100°) is a suspected misprint (the declination, −7°, is right). For
  `nagel2015-cmb` the right ascension is treated as unknown: A is the mean over right ascension and
  the scatter is added to the error. At the printed direction A = (−0.7 ± 1.1) × 10⁻¹²; over all
  right ascensions |A|/σ never exceeds 0.8.
- *C0 → A.* The rotation speed at the laboratory is 2πR sin χ / (sidereal day), with the IAU nominal
  equatorial radius (from astropy) and the colatitude printed in the paper (37°): 0.280 km/s. For a
  laboratory carried east at that speed the anisotropy is fixed in the laboratory: C = (A/2)(v/c)² at all times. The authors warn that C0 and S0 are the amplitudes "most
  prone to constant systematic effects"; we use their year-mean and standard error (−0.2 ± 11.7) × 10⁻¹⁸.
- *Check.* Fitting the ten published year-mean amplitudes of arXiv:1002.1284 with our amplitude
  model gives (3 ± 7) × 10⁻¹² for the published (4 ± 8) × 10⁻¹² (in the paper's sign convention).

## Scores (2026-12-15)

| theory | verdict | closeness | chi2/dof | answered | flags |
|---|---|---|---|---|---|
| status-quo | PASS | 99.5% | 2.5/4 | 4/4 |  |
| ether-lorentz | PASS | 99.5% | 2.5/4 | 4/4 |  |
| newton | FAIL | 1.1% | 3.91e+21/2 | 2/4 |  |
| ether-rigid | FAIL | 1.1% | 3.91e+21/2 | 2/4 |  |
| asymmetric-tensor | PASS | 99.5% | 2.5/4 | 4/4 | asserted-null |

`newton` and `ether-rigid` answer the two vacuum-cavity cases (6 × 10¹⁰ σ and 2 × 10⁴ σ) and abstain
on sapphire: Fresnel's drag coefficient fixes only the first order in v/c. `asymmetric-tensor`
states the null (Preprint Sec. 16.1, a roadmap entry) without tying the contraction to the matter
of the rod, and is flagged.

## Known weaknesses

- **One coefficient, one functional form.** Every target is a coefficient of a test theory in which
  the anisotropy is ∝ v² sin²θ. A theory with a different angular pattern or a term linear in v
  is not scored correctly by A(v/c)².
- **Sign.** arXiv:1002.1284 defines its parameter so that the Galilean transformation gives −1/2 and
  prints a formula that gives the opposite sign; we follow the parameter (A = −(β+δ−½)). All
  measured values are within 1.5σ of zero.
- **Printed Table III of arXiv:1002.1284** has the opposite sign to the geometry (and to the paper's
  own Table II) in the four amplitudes that are odd in declination. Only the cross-check and the
  unscored sun-frame reduction of that paper depend on it.
- **Sapphire.** In arXiv:1412.6954 the light travels inside a dielectric and the published
  coefficients assume Lorentz-invariant electrons (κ̃e− stands for κ̃e− − 2.25c, κ̃_tr for
  κ̃_tr + 1.5c₀₀). We take the photon-sector numbers at face value as vacuum anisotropies.
- **κ̃_tr of Nagel et al.** is obtained from terms of second order in the orbital velocity; its
  normalization relative to κ̃e− in their Supplementary Table 3 differs by a factor 2 from our
  kinematics. We use the published κ̃_tr as it stands.
- **Correlations ignored.** The cmb and sun cases of one experiment use the same year of data.
- **Unused.** The sun-frame reading of the ten amplitudes of arXiv:1002.1284 (A = (−6 ± 5) × 10⁻⁹)
  is computed and not scored: the dates of the 64 days of data are not published, so the
  semi-annual terms have to be profiled, and the published κ̃_tr answers the same question twelve
  times better.
- The typed numbers have been checked by machine against the PDFs
  ([`../check_typed_numbers.py`](../check_typed_numbers.py)), not yet by a second reader.
