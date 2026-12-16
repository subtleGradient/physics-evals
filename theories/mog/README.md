# mog — Moffat's Scalar-Tensor-Vector Gravity (MOG / STVG)

A published rival of general relativity with a following: general relativity plus a massive vector
field and two scalar fields that set the strength of gravity and the vector's mass.  In the weak
field the acceleration of a point mass M is Newton's times a Yukawa factor,

    g(r) = G_N M / r² · F(r),    F(r) = 1 + α − α (1 + μ r) e^(−μ r),

Newtonian (with G_N) well inside 1/μ, stronger by 1 + α far outside: a larger effective G at galactic
distances instead of dark matter.  The two numbers are declared universal by the authors and were
fitted by them to galaxy rotation curves: **α = 8.89 ± 0.34, μ = 0.042 ± 0.004 kpc⁻¹** (1/μ = 24 kpc),
Moffat & Rahvar, MNRAS 436, 1439 (2013).  Both are declared `fitted` in `theory.yaml` with that
`fitted_on`.  Light bends in the same enhanced potential (Moffat & Toth 2009).  After GW150914 and
GW170817 Moffat's reading is tensor waves of the metric at the speed of light (Moffat 2016).

**Sources are cited from memory.**  None of Moffat's papers is on this machine; the formula, the two
values and the readings above are what the author of this directory remembers of them, and a
reviewer with the papers should check them.  Nothing here is fitted in this repository.

## What is answered, and how

| eval | answer | verdict (./pe run -t mog) | how |
|---|---|---|---|
| galaxies/sparc-rotation-curves | v² = v_N² F(r) at each radius, v_N from the eval's Newtonian components at the adopted mass-to-light ratios | **FAIL**: median χ²/n 5.08, pooled χ²/dof 13.7, closeness 71 % | point-mass factor applied pointwise (flagged `approximate`, see below) |
| galaxies/sparc-outer-from-inner (not counted) | the same, with one stellar mass-to-light scale per galaxy fitted to the inner half (0.1 dex prior, as mond) | **FAIL**: median 11.3, pooled 51.6 | fitted = 1 per galaxy |
| galaxies/sparc-btfr (not counted) | v_flat² = v_baryon² F(r_outer) | **FAIL**: χ²/dof 22.9 | same factor at the outermost measured radius |
| galaxies/sparc-rar-binned (not counted) | abstain | – | MOG's g is g_N times a function of r, not of g_N alone; the binned relation gives no radius |
| galaxies/kids-lensing-rar | thin-lens projection of a point mass whose apparent mass inside r is M F(r) | **FAIL**: χ²/dof 10.7 (14.7σ) | light in the same potential as matter; SDK projection (`pe_lensing`) |
| galaxies/slacs-light-vs-matter | ratio 1 | **PASS**, χ²/dof 0.40 | same potential for light and matter |
| gravity/* (perihelion, deflection, Shapiro, redshift, gyroscope, shadow) | general relativity's values, borrowed from theories/status-quo | all **PASS**, flagged `approximate, borrows:status-quo` | the Yukawa correction is negligible (table below); the shadow is Schwarzschild's, MOG's own black holes are not implemented |
| dynamics/solar-system-extra-acceleration | g_N α [1 − (1 + μr) e^(−μr)] | **PASS**, χ²/dof 9e-15 | the series α(μr)²/2 − … for μr < 0.01, 1.1e-21 m/s² at 1 AU |
| dynamics/gw170817-speed, gw170817-shapiro-delay | 0, 0 | **PASS**, **PASS** | tensor waves on the metric at c; waves and light on the same null rays |
| lorentz/gw-polarization | tensor modes present (three tensor-less classes: 0) | **PASS** | the metric's two polarizations; extra vector/scalar modes, if any, are not separable by the eval's products |

Scope declared in `theory.yaml`: gravity, dynamics, galaxies, lorentz/gw-*.  The other dynamics
observables (binary pulsars, preferred frames, G-dot, Nordtvedt) are not implemented: MOG's
answers to them need the full field equations and are not worked out here.

## The Yukawa term in the solar system

From [derivations/solar_system_correction.out](derivations/solar_system_correction.out), the ratio of
the Yukawa term to Newton's pull, α[1 − (1 + μr)e^(−μr)] ≈ α(μr)²/2:

| place | μr | Yukawa / Newton |
|---|---|---|
| solar limb (light deflection) | 9.5e-13 | 4.0e-24 |
| Gravity Probe B orbit | 9.6e-15 | 4.1e-28 |
| Mercury | 7.9e-11 | 2.8e-20 |
| Earth, 1 AU | 2.0e-10 | 1.8e-19 |
| Saturn (Cassini) | 1.9e-09 | 1.7e-17 |
| Neptune | 6.1e-09 | 1.7e-16 |
| 8 kpc (the Sun in the Galaxy) | 0.34 | 0.40 |
| 24 kpc = 1/μ | 1 | 2.35 |

Every solar-system datum of the suite is coarser than 1e-8 of the quantity, so general relativity's
answers are returned for the gravity pack and the correction is stated here rather than computed
in the metric; the cells carry the `approximate` flag for that reason.

## The approximation in the galaxies, and what it means for the verdict

F(r) is the factor for a point mass.  The exact MOG field of an extended disk is (1 + α) times the
Newtonian field minus α times the force of the same mass through a repulsive Yukawa kernel of range
1/μ; for μ → 0 the two cancel to Newton for any distribution.  For a galaxy whose mass lies well
inside 1/μ = 24 kpc (every dwarf and most of the sample) the Yukawa kernel differs from Newton's by
(μd)²/2 with d the separations of the mass elements, so the enhancement is of order α(μr)²/2 whatever
the shape: at 3 kpc, F − 1 = 0.07, where the observed speeds exceed the Newtonian ones by factors of
2 to 3.  The point-mass factor is therefore a fair stand-in where the failure comes from, the dwarfs
and the low-surface-brightness galaxies; for large galaxies with μr of order 1 the exact integral
differs at order unity and was not computed.  The FAIL on the rotation curves, the Tully–Fisher
relation and the KiDS lensing relation is the failure of the universal (α, μ) of Moffat & Rahvar
with this approximation on the SPARC and KiDS samples, which are not the samples those numbers
were fitted to.  The eval's inputs (Newtonian speeds and surface brightnesses) would allow the disk
integral; that is the next step if someone wants to defend MOG here.

## Files

- `modules/galaxies.py`: the Yukawa factor, rotation curves, Tully–Fisher, lensing.
- `modules/gravity.py`: `borrow("status-quo", "modules/gravity.py")`.
- `modules/dynamics.py`: the solar-system Yukawa term (series for small μr), wave speed, wave delay.
- `modules/lorentz.py`: polarization.
- `derivations/solar_system_correction.py` (+ `.out`): the table above.
