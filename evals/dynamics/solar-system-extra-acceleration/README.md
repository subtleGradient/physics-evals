# dynamics/solar-system-extra-acceleration

**Question.** A test body at rest at distance r from an isolated point mass:
in the theory's Newtonian limit, by how much does its acceleration toward the
mass exceed GM/r²? Asked at the orbits of Mercury, Venus, the Earth–Moon
barycentre, Mars, Jupiter and Saturn (and, unscored, Uranus and Neptune).

**Why it is in the suite.** Every proposal that changes gravity at low
acceleration to explain galaxies has to say what is left of the change where
the acceleration is a million times larger. The planets answer to about
10⁻¹⁴ m/s², which is 10⁻⁴ of the acceleration scale of galaxies. A law that
approaches Newton's slowly is dead here before it reaches a galaxy.

**Data.** No paper on this machine publishes a bound on an extra acceleration.
The nearest published quantity is the *supplementary perihelion advance*: how
fast the perihelion of each planet may turn beyond what a general-relativistic
ephemeris already contains. We use Fienga & Minazzoli (arXiv:2303.01821),
Table 10, column "Fienga et al. 2011b" (typed in
`data/gravity-tests/fienga2023.yaml`), and convert
(`../_shared.py`, `uniform_acceleration_of_perihelion_rate`):

    d(ω)/dt = −A √(1−e²) / (n a)      for a sunward acceleration A that is the same all along the orbit

| planet | bound on the extra perihelion rate (mas/yr) | σ_A (m/s²) | σ_A / (GM/r²) |
|---|---|---|---|
| Mercury | 0.006 | 4.5×10⁻¹⁴ | 1.1×10⁻¹² |
| Venus | 0.015 | 8.1×10⁻¹⁴ | 7.1×10⁻¹² |
| Earth–Moon | 0.009 | 4.1×10⁻¹⁴ | 6.9×10⁻¹² |
| Mars | 0.0015 | 5.6×10⁻¹⁵ | 2.2×10⁻¹² |
| Jupiter | 0.42 | 8.4×10⁻¹³ | 3.9×10⁻⁹ |
| Saturn | 0.0065 | 9.6×10⁻¹⁵ | 1.5×10⁻¹⁰ |

Targets are zero; see the second entry of `theory_laden` for why that is a
property of the method and not a measured central value.

**What a perihelion measures.** Not A but A + (r/2) dA/dr
(`perihelion_rate_numerical` and the unit tests check this by quadrature). For
A ∝ r^k the conversion above is exact for k = 0, too lenient by the factor
(1 + k/2) for laws that grow outward (k = 2, a factor of two), too strict by
the same factor for −2 < k < 0, and blind to k = −2 (a change of GM, which the
ephemeris fits). The eval asks for A itself because that is what a force law
states; an author choosing a law near the boundary should apply the factor.

**What this means for interpolating functions.** With the Newtonian
acceleration g_N = GM/r² and a scale a₀ ≈ 1.1×10⁻¹⁰ m/s² (the value
`theories/mond` fits to rotation curves), for g_N ≫ a₀:

| law | extra acceleration | at Saturn (g_N = 6.5×10⁻⁵) | verdict |
|---|---|---|---|
| "simple" μ(x) = x/(1+x) | → a₀ | 1.1×10⁻¹⁰ | 1.1×10⁴ σ at Saturn, 2×10⁴ σ at Mars |
| "standard" μ(x) = x/√(1+x²) | a₀²/(2 g_N) | 9×10⁻¹⁷ | 0.01 σ (0.02 σ with the factor 1 + k/2) |
| exponential ν(y) = 1/(1 − e^(−√y)) of `theories/mond` | g_N e^(−√(g_N/a₀)) | e⁻⁷⁷⁰ | nothing |
| generic tail a₀ (a₀/g_N)^p | | 1.1×10⁻¹⁰ × (1.7×10⁻⁶)^p | needs p ≳ 0.7 for 1 σ at Saturn |

Mars is stricter for slowly falling tails (p < 0.15), Saturn for the rest.

**Scoring.** Gaussian, targets 0, σ as above, six cases taken as independent,
pass at p ≥ 0.0027. Prior ±10⁻⁹ m/s² (the size of the Pioneer anomaly).

**Scores** (full table in [../README.md](../README.md)). General relativity with the cosmological
constant of the cosmology pack: a push of 5×10⁻²⁴ m/s² at Saturn, PASS. Newton, Nordström, Brans–Dicke,
Einstein-aether: zero, PASS, flagged `insensitive`. The asymmetric-tensor manuscripts state Newtonian
motion wherever g > a₀: zero at the planets, PASS. `mond-simple-mu`: 1.1×10⁻¹⁰ m/s² everywhere, FAIL
(20,000 σ at Mars, 11,000 σ at Saturn, 130 σ at Jupiter).

**Known weaknesses.**

- The authors of the table discourage exactly this use (third entry of
  `theory_laden`). The eval is safe for orders of magnitude and not for factors
  of a few: nothing within a factor of ~3 of a bound should be called excluded
  on this evidence.
- Zero is the cheapest answer. There is no symmetry-breaking handle (the
  harness jitters inputs multiplicatively and the natural handle, a background
  density or an acceleration scale, is zero in the symmetric case), so a
  constant zero is flagged `insensitive`, not `asserted-null`. General
  relativity escapes the flag only because the cosmological constant gives it a
  tiny non-zero answer.
- Only the spherically symmetric part of a modification is tested. Theories
  with an external-field effect also predict a quadrupole along the direction
  to the Galactic centre; the fitted value Q₂ = (3 ± 3)×10⁻²⁷ s⁻² (Hees et al.
  2014, quoted by Fienga & Minazzoli p.112, with the prediction
  3.8–4.1×10⁻²⁶ s⁻² they attribute to Blanchet & Novak) is the only fully
  refitted outer-solar-system bound on this machine and would make a second
  eval once a theory here can compute its own Q₂.
- Tighter direct fits exist (the other column of the table) but their central
  values are not on this machine.
