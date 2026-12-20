# teves — Bekenstein's tensor–vector–scalar theory

The first relativistic field theory that contains MOND (Bekenstein 2004). It is on the board for two
reasons: it turns the lensing *assumption* of [`mond`](../mond/) into a *consequence*, and it is the
textbook case of a modified-gravity theory killed by one measurement, the arrival of GW170817's
gravitational waves and gamma rays within two seconds of each other.

Bekenstein's paper is not on this machine. The theory is implemented **as C. M. Will's review states it**
(arXiv:1403.7377, Sect. 3.3.5, on this machine), with what Kramer et al. 2021 (arXiv:2112.06795, on this
machine) add about binary pulsars. Where those sources leave something free, the theory abstains.

## Postulates (Will 2014, Sect. 3.3.5)

**T1.** Gravity has three fields: an "Einstein" metric g̃, a unit timelike vector u, a scalar φ. "The
action for gravity is the standard GR action … but defined using the Einstein metric."

**T2.** "The matter action is that of a standard metric theory, using" the physical metric

    g = e^{−2φ} g̃ − 2 u u sinh(2φ)                                               (Eq. 48)

**T3.** The scalar's action contains a free function F; "F(y) is chosen so that μ(y) ≡ dF/dy is unity in
the high-acceleration … regimes, and nearly zero in the MOND regime", where a²/a0 = Gm/r².

**T4.** "The PPN parameters of the theory have the values γ = β = 1 and ξ = α₃ = ζᵢ = 0", while α₁ and α₂
depend on the vector couplings, on k and on the asymptotic value of the scalar (Eqs. 50–55).

## What follows

From T1 and T2, for a weak static field with u along time and g̃ = diag(−(1 + 2V), (1 − 2V)):
g₀₀ = −e^{2φ}(1 + 2V) and g_ij = e^{−2φ}(1 − 2V) δ_ij (three lines, in `modules/fields.py`). So

- **bodies fall in V + φ, and light is bent and delayed by the same V + φ**: the scalar is the
  "dark matter" of a galaxy for light exactly as for stars. Lensing mass equals dynamical mass.
- **gravitational waves are waves of g̃ and travel on its null cone; light travels on the null cone of g.**
  Along a ray the coordinate speeds are (1 + 2V) and e^{2φ}(1 + 2V): the wave is not delayed by the
  scalar part of a galaxy's potential, light is. c_light/v_gw − 1 = e^{2φ} − 1 < 0 inside a galaxy's well.

| observable | status | how |
|---|---|---|
| `lensing.mass_ratio` | derived (T1, T2) | 1 |
| `lensing.galaxy_acceleration` | derived (T1–T3) | the MOND potential of a point mass, projected; module and interpolating function borrowed from `mond` |
| `galaxy.rotation_curve`, `galaxy.radial_acceleration`, `galaxy.tully_fisher` | postulated | the MOND law with the interpolating function and the a0 of `mond` (T3 leaves F free); borrowed whole |
| `orbit.perihelion_advance`, `light.deflection`, `light.shapiro_delay`, `clock.gravitational_redshift`, `gyro.precession` (geodetic) | derived (T4) | the post-Newtonian metric with γ = β = 1, truncated at that order, through `pe_geodesics` |
| `gyro.precession` (frame dragging), `bh.shadow_diameter` | abstains | α₁ is free; the strong-field solution is not in a source on this machine |
| **`gw.speed`** | derived (T1, T2) + a path model | see below |
| **`gw.potential_delay`** | derived (T1, T2) + the borrowed MOND law | light is delayed by the dynamical potential, the wave by the visible matter's only; the visible mass is what the MOND law needs at the inner radius (3% of the dynamical mass the eval gives) |
| `orbit.anomalous_acceleration` | postulated | g_N(ν − 1) with the borrowed ν: zero to every digit at the planets. With another interpolating function it is not (see `mond-simple-mu`) |
| `gravity.preferred_frame` | derived for ξ (= 0, T4); abstains for α₁, α₂ | free couplings |
| `binary.*`, `freefall.self_gravity`, `gravity.constant_drift` | abstains | free couplings. Kramer et al. (Sect. VII B) compute the binary case: no dipole radiation, but a modified Einstein delay and quadrupole damping that "clearly falsify that theory" for a natural scalar coupling, leaving \|α₀\| < 9 × 10⁻³ |
| `gw.polarization_content` | derived (T1) | tensor modes are present (plus vector and scalar ones, which the eval does not score in a mixture) |
| `lorentz.*` laboratory null tests | out of scope | one physical metric for all matter and light makes them special relativity's answers, which TeVeS does not compute (until turn 5 the calculation was borrowed from `ether-lorentz`) |
| `freefall.eotvos_parameter` | postulated (T2) | 0, asserted |
| cosmology | not implemented | needs F |

## The prediction that kills it: `gw.speed`

The signal of GW170817 left and entered galaxies. Through the Milky Way's scalar field light lags the
wave. Path model (all declared in `theory.yaml`): a straight radial line from the Sun at R0 = 8.34 kpc
to r_max, the rotation curve flat at V = 240 km/s (both measured: Reid et al. as quoted by Weisberg &
Huang 2016), so φ(r) = −(V²/c²) ln(r_max/r), and r_max = 300 kpc (postulated, a round number for where
the neighbours' fields take over). Then

    c/v_gw − 1 = (1/D) ∫ (e^{2φ} − 1) dr ≈ −(2V²/c²) [r_max − R0 − R0 ln(r_max/R0)] / D = −1.3 × 10⁻⁸

over D = 26 Mpc: **the gamma rays should have arrived about 400 days after the gravitational waves**,
not 1.7 s. The measured value is (+1.2 ± 1.1) × 10⁻¹⁵. The number is an order-of-magnitude prediction
(the host galaxy's field is left out, the path is not radial, r_max is a guess) and is nearly
proportional to r_max; it stays above the bound for any r_max more than about 30 pc beyond the Sun, and
above the widest emission window the source paper considers (±1000 s, 4 × 10⁻¹³) for any r_max beyond 0.4 kpc.
This is the argument of Boran, Desai, Kahya & Woodard (2018), "GW170817 falsifies dark matter emulators"
(from memory; not on this machine); Kramer et al. state the conclusion: "Bekenstein's TeVeS has
recently been falsified by the multi-messenger observation of the LIGO/Virgo merger event GW170817".

The same physics is asked per potential by `dynamics/gw170817-shapiro-delay` (observable
`gw.potential_delay`; not counted, it is the same arrival lag). There the path model is the eval's (a point
mass of 2.5 × 10¹¹ M☉ outside 100 kpc) and needs none of this theory's three path numbers: the answer is
−1.33 × 10⁷ s, the wave 154 days ahead of the light, against a measured (+3.3 ± 2.9) s.

## Numbers

| name | value | status | source |
|---|---|---|---|
| `a0_m_s2` | 1.1e-10 | fitted | copied from `mond` (fitted there on the dev split of the SPARC rotation curves); not refitted |
| `upsilon_scatter_dex` | 0.1 | measured | SPARC paper; as in `mond` |
| `galactic_circular_speed_kms` | 240 | measured | arXiv:1606.02744, Sect. 4.1 (quoting Reid et al. 2014) |
| `sun_galactocentric_radius_kpc` | 8.34 | measured | same sentence |
| `galactic_field_extent_kpc` | 300 | postulated | implementer's round number; see above |

## Scores (2026-12-15)

| eval | verdict | closeness | χ²/dof |
|---|---|---|---|
| **dynamics/gw170817-speed** | **FAIL (10⁷ σ)** | 51% | 1.4 × 10¹⁴ |
| **dynamics/gw170817-shapiro-delay** (uncounted) | **FAIL (5 × 10⁶ σ)** | −1% | 2.1 × 10¹³ |
| galaxies/kids-lensing-rar | PASS (2.0σ) | 93.8% | 1.47 |
| galaxies/slacs-light-vs-matter | PASS | 100% | 0.40 |
| galaxies/sparc-rotation-curves | PASS (median galaxy 1.87) | 93.7% | 4.44 |
| galaxies/sparc-rar-binned, sparc-btfr (uncounted) | PASS | 99.9%, 94.1% | 0.69, 1.13 |
| galaxies/sparc-outer-from-inner (uncounted) | TENSION (median 2.13) | 82.5% | 6.26 |
| gravity/mercury-perihelion, solar-light-deflection, cassini-shapiro-delay, gravitational-redshift | PASS | 99.7–100% | 0.02–0.81 |
| gravity/gyroscope-precession | PARTIAL (2 of 3) | 84.8% | 0.07 |
| gravity/black-hole-shadows | abstain | | |
| dynamics/solar-system-extra-acceleration | PASS | 100% | 0 |
| dynamics/preferred-frame-gravity | PARTIAL (ξ only, 1 of 5) | 27% | 0 |
| dynamics/binary pulsars, llr-nordtvedt, g-dot | abstain | | |
| lorentz/free-fall-universality, gw-polarization | PASS (free fall asserted) | | |
| lorentz/ laboratory null tests (4) | out of scope since turn 5 (PASS when the calculation was borrowed from ether-lorentz) | | |

Every galaxy score is `mond`'s, by construction.

## The Galaxy's field (added in session 3)

dynamics/saturn-external-field-quadrupole names this row under `selected_for` and it had no answer there, nor on the
two wide-binary evals (disputed, not counted). `modules/external_field.py` answers all three with the integrals of
`theories/mond` for the quasi-linear formulation of MOND, borrowed and flagged, with the interpolating function and
a₀ this row already takes from there. The row's own quasi-static equation is Bekenstein and Milgrom's, which is not
solved here; for the Sun's quadrupole the borrowed number is a lower bound in magnitude (the Bekenstein-Milgrom
quadrupole is "somewhat larger", Hees et al. 2016, p.7, as recorded in mond's module), and both cells are flagged
approximate.

**Expectation, written before the first run** (2026-12-15, fixer-2): the numbers are mond's by construction, so FAIL
on the Saturn eval (mond: 8.4σ on the last board; the row's own equation would fail by more), FAIL on
wide-binaries-banik2024 (mond: 13.8σ) and TENSION on wide-binaries-chae2023 (mond: 3.5σ).

**Result** (2026-12-15 21:12 PST, without probes, not the board): FAIL at 8.4σ (χ²/dof 70.8), FAIL at 13.8σ and
TENSION at 3.5σ, each equal to mond's cell to the digits printed, as they must be. The Saturn cell is a counted
FAIL of this row that the board did not show before.

## Known failures and gaps

- GW170817, above. It is not repairable within T1–T2: the separation of the two metrics is the theory.
- The double pulsar (Kramer et al. 2021), not scored here because the source leaves the coupling free.
- The interpolating function is not the theory's: T3 leaves F free, and the function used is the one
  fitted to rotation curves by McGaugh et al. The galaxy passes are therefore MOND's, and the theory adds
  to them only that lensing follows.
- Will notes "unexpected singular behavior", cured only by adding Einstein-æther terms, and an external
  field effect on local systems "more strongly … than was anticipated". Neither is modelled.

## References

- C. M. Will, Living Rev. Relativity 17, 4 (2014), arXiv:1403.7377, Sect. 3.3.5 (on this machine).
- M. Kramer et al., Phys. Rev. X 11, 041050 (2021), arXiv:2112.06795, Sects. I, VII B (on this machine).
- J. M. Weisberg and Y. Huang, Astrophys. J. 829, 55 (2016), arXiv:1606.02744, Sect. 4.1 (on this machine): R0, Θ0.
- J. D. Bekenstein, Phys. Rev. D 70, 083509 (2004) (not on this machine).
- S. Boran, S. Desai, E. O. Kahya and R. P. Woodard, Phys. Rev. D 97, 041501 (2018) (not on this machine; from memory).
