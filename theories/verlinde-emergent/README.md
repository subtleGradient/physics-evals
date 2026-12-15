# verlinde-emergent — Verlinde's emergent gravity

Gravity as an emergent, elastic response of the dark-energy medium (E. Verlinde, 2016). Implemented
**as Brouwer et al. 2021 state and test it** (arXiv:2106.11677, Sect. 2.4; the paper is on this machine,
Verlinde is a co-author). Verlinde's own paper is not on this machine; nothing here is taken from memory
of it except where marked.

## Postulates (as stated by the source)

**P1 — elastic response.** "Energy that is concentrated in the form of a baryonic mass distribution causes
an elastic response in the entropy of the surrounding dark energy", which acts as an apparent dark
matter (ADM) distribution. For a static, spherically symmetric, isolated baryonic mass M_B(r):

    M_D(r)² = (c H0 r² / 6G) · d[M_B(r) r]/dr                                  (their Eq. 14)

and the total acceleration is G(M_B + M_D)/r². For a point mass: M_D = √(c H0 M_B / 6G) · r, and

    g = g_B + √(a0 g_B),        a0 = c H0 / 6                                   (their Eqs. 15–17)

**P2 — regime.** "The current EG theory is only valid in the acceleration range g_bar < a0"; Eq. 14 "is
only a macroscopic approximation … only valid for static, spherically symmetric and isolated baryonic
mass distributions"; the evolution of H with redshift is not implemented in the theory.

**P3 — light.** "We assumed that the gravitational potential of an ADM distribution produces the same
lensing shear as an equivalent distribution of actual matter."

The theory has no free number: the only one is H0, taken from cosmology. The source evaluates it with
H0 = 70 km/s/Mpc (a0 = 1.13 × 10⁻¹⁰ m/s²), and so does this implementation. It is declared `measured`
and is **not** fitted to any galaxy data.

## What is derived, postulated, fitted

| observable | status | how |
|---|---|---|
| `lensing.galaxy_acceleration` | derived (P1, P3) | the case the formula is made for: an isolated point mass at g_bar < a0. M_D ∝ r is a singular isothermal sphere, for which 4GΔΣ = √(a0 g_bar) exactly; the point mass adds (4/π) g_bar. Projection done analytically |
| `lensing.mass_ratio` | derived (P3) | 1: what bends light is what holds the stars |
| `galaxy.rotation_curve` | **postulated** | Eq. 14 with the disc read as the sphere that has G M_B(r) = V_bar² r, i.e. g_D² = a0 · (1/r²) d(V_bar² r²)/dr, the derivative taken on the eval's radial grid. The source's formula is for spheres; reading a disc this way is the implementer's choice (it is the one the formula's own domain allows). Where M_B r decreases outward (possible for the in-plane field of a disc, not for a sphere) the response is set to zero |
| `galaxy.radial_acceleration` | **postulated** | Eq. 17 (point mass) at every g_bar; the slope term of Eq. 14 cannot be evaluated from g_bar alone |
| `galaxy.tully_fisher` | **postulated** | Eq. 16 at the outermost measured radius with the visible matter taken as enclosed: V² = V_bar² + √(a0 V_bar² r). A point mass's curve is not exactly flat in this theory (it falls slowly to (a0 G M)^¼) |
| `orbit.anomalous_acceleration` | derived (P1, P2) | answers √(a0 g_N) where g_N < a0 and abstains where g_N > a0: everywhere in the solar system |
| cosmology, `gw.speed`, everything else | not implemented | the source states no cosmology and no wave equation |

With calibration data (`galaxies/sparc-outer-from-inner`) one number per galaxy is fitted, a common scale
of the stellar mass-to-light ratios with the 0.1 dex population-synthesis scatter as prior; this is a
number of the stars, not of the theory, and the harness measures 0.75 fitted degrees of freedom per galaxy.

**Own uncertainty outside the regime.** A quarter of the SPARC points (471 of 1,910 on the dev split) lie at
g_bar > a0, where P2 says the formula "should be taken with a grain of salt". The theory still answers
there, and returns the whole ADM term as its own 1σ uncertainty (the truth is then said to lie between
Newton and Eq. 14). The size of that uncertainty is the implementer's choice. The strict verdict ignores
it; the "within its own ±" column uses it and reports how vague it is (4–9% of the bits).

## Scores (2026-12-15, `./pe run -t verlinde-emergent`, probes on)

| eval | verdict | closeness | χ²/dof | median case χ²/n | within its own ± | holdout χ²/dof |
|---|---|---|---|---|---|---|
| galaxies/kids-lensing-rar | PASS (2.5σ) | 94.8% | 1.68 | | | |
| galaxies/slacs-light-vs-matter | PASS (0.2σ) | 100% | 0.40 | | | |
| galaxies/sparc-rotation-curves | **FAIL** | 85.0% | 11.3 | 4.23 | FAIL (vagueness 7%) | 12.5 |
| galaxies/sparc-outer-from-inner (uncounted) | **FAIL** | 76.0% | 22.1 | 5.91 | FAIL (vagueness 4%) | 28.3 |
| galaxies/sparc-rar-binned (uncounted) | PASS | 93.3% | 1.32 | | PASS (vagueness 9%) | |
| galaxies/sparc-btfr (uncounted) | PASS | 91.6% | 1.56 | 0.78 | PASS (vagueness 0.5%) | 1.72 |
| dynamics/solar-system-extra-acceleration | abstain (outside the stated regime) | | | | | |

For comparison, `mond` (one fitted a0) on the same evals: lensing 1.47, rotation curves 4.44 (median
1.87), binned relation 0.69, Tully–Fisher 1.94.

## Known failures

- **Rotation curves fail, and the failure is the slope term of Eq. 14, not the acceleration scale.**
  [derivations/regime_check.py](derivations/regime_check.py) (dev split, nothing fitted; output in
  `regime_check.out`): with Eq. 14 the pooled χ²/n is 10.8 (median galaxy 4.6) and the predicted speeds
  are too high at 86% of the points, by 0.075 dex on average; with the point-mass form of Eq. 17 applied
  at every radius it is 4.9 (median 2.1), close to MOND. Inside a galaxy d[M_B r]/dr = M_B (1 + dlnM_B/dlnr) > M_B, so Eq. 14
  gives √(1 + dlnM_B/dlnr) times the point-mass ADM acceleration: √2 where the baryonic curve is flat, 2 where it
  rises as a solid body. The misfit is larger *inside* the stated regime
  (g_bar < a0) than outside it, and no value of H0 repairs it (left free, the dev curves choose 64 km/s/Mpc
  and the χ² does not move). The published tests say the same: Lelli, McGaugh & Schombert (2017) and
  Pardo (2017) found that Eq. 14 over-predicts rotation speeds unless stellar masses are lowered (from
  memory; neither paper is on this machine).
- **The binned relation passes only in the point-mass form** that drops that term. The pass is therefore
  a statement about √(a0 g_bar) with a0 = cH0/6, not about Eq. 14.
- **The solar system.** Extrapolated to the planets, the additive law would give an extra pull √(a0 g_N):
  8 × 10⁻⁸ m/s² at Saturn, seven orders of magnitude above the ephemeris bounds of
  `dynamics/solar-system-extra-acceleration` and in fact 0.1% of the Sun's whole pull there. The theory
  is alive only because P2 excludes the regime; it abstains, and the abstention is the gap: a complete
  version has to say how the elastic response switches off at g_N > a0. (From memory of Verlinde 2016,
  the criterion there is on the surface mass density, Σ < a0/8πG; to be checked against the paper.)
- **Not a relativistic theory here.** P3 is an assumption; there is no statement on gravitational waves,
  cosmology, or the CMB.
- Brouwer et al. find that early- and late-type galaxies of the same stellar mass have lensing relations
  that differ by 0.1–0.2 dex, which a law fixed by M_B alone cannot produce (their Sect. 5.4, with three
  caveats). The eval here does not split by type.

## Anything typed from memory

No number. Two statements about the literature, marked above. H0 = 70 is quoted from Brouwer et al., Sect. 1.

## References

- M. M. Brouwer et al., "The weak lensing radial acceleration relation: Constraining modified gravity and
  cold dark matter theories with KiDS-1000", Astron. Astrophys. 650, A113 (2021), arXiv:2106.11677
  (on this machine: `Uploads/35_reference-pdfs-3/`). Eqs. 14–17, Sect. 2.4, Sect. 5.4.
- E. Verlinde, "Emergent gravity and the dark universe", SciPost Phys. 2, 016 (2017), arXiv:1611.02269 (not on this machine).
- M. M. Brouwer et al., Mon. Not. R. Astron. Soc. 466, 2547 (2017), arXiv:1612.03034 (not on this machine).
- F. Lelli, S. McGaugh and J. Schombert, Mon. Not. R. Astron. Soc. Lett. 468, L68 (2017); C. Pardo, arXiv:1706.00785 (from memory; not on this machine).
