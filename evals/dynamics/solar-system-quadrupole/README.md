# dynamics/solar-system-quadrupole

**Question.** The solar system falls towards the centre of the Galaxy with an acceleration of about
2 × 10⁻¹⁰ m/s². In a linear theory of gravity a uniform external field cancels out of the internal
dynamics. In a nonlinear one it does not: the Sun's field is distorted along the direction of the fall.
The leading distortion is a quadrupole, −(Q₂/2) xⁱxʲ(eᵢeⱼ − δᵢⱼ/3), and the theory returns Q₂.

**Why it is here.** MOND is nonlinear by construction, and Milgrom (2009) showed that its external-field
effect produces exactly this term inside the solar system, with a size that depends on how fast the law
returns to Newton's above a₀. It is the place where the solar system tests the same function that galaxy
rotation curves fit. The critique paper in `~/Uploads/02a_…/mond-aqual` (Hees, Famaey, Angus and Gentile,
arXiv:1510.01369) combines the two.

**Data** (typed in `data/modified-gravity-tests/solar_system_quadrupole.yaml`, PDF p.7, machine-checked):
Q₂ = (3 ± 3) × 10⁻²⁷ s⁻², from nine years of Cassini range and Doppler tracking (Hees et al. 2014 as
quoted in Eq. 13 of the paper above).

**What the theory sees.** GM of the Sun and the external acceleration, 1.9 × 10⁻¹⁰ m/s² (the lower of the
two values the source uses). Three more external fields are asked and not scored, among them the
source's other value, 2.4 × 10⁻¹⁰.

**Error model (fixed before any theory was run).** The published Gaussian error. PASS for p ≥ 0.0027
(about three standard deviations: −6 to +12 in units of 10⁻²⁷ s⁻²).

**Counted?** Yes as written: a measured value with a published error, from data no counted eval uses
(Cassini ranging also enters `dynamics/solar-system-extra-acceleration`, which is shown and not counted).
The rows named under `selected_for` are flagged: the eval was added knowing their answers from the
source's Table 2.

**Who is favoured by this eval existing.** Every theory that is linear in the weak field answers zero,
one standard deviation from the measurement, and passes without work: Newton, general relativity, dark
matter. The eval exists for the theories it can fail: MOND with a gradual interpolating function (the
"simple" one, or the exponential one that fits the galaxy acceleration relation) predicts Q₂ of about
3 × 10⁻²⁶ s⁻² and is excluded at about nine standard deviations; MOND with a sharp function passes. The
source's conclusion is the same.

**Weaknesses.** One number, quoted second-hand, fitted inside a general-relativistic ephemeris with an
assumed direction. A constant zero does not respond to the inputs, so the jitter probe cannot tell a
derived zero from an asserted one. A blind draw from the prior is not a FAIL about 0.9% of the time.
