# asymmetric-tensor-fork

Claude's fork of Binyamin's Asymmetric Metric-Tensor model.  It starts from the frozen minimal
extraction [theories/asymmetric-tensor](../asymmetric-tensor/) (pinned to commit
[`1e07bee`](https://github.com/lilalittle/asymmetric-tensor/tree/1e07bee2e765b237301ef8e69491dc4f3957f010))
and changes, failure by failure, the smallest thing that repairs a cell while keeping what the
model is about:

- the asymmetric metric tensor, symmetric sector = gravity, antisymmetric sector = electromagnetism,
  with the two readings of the static metric (the areal line element here, the Cartesian matrix in
  [asymmetric-tensor-isotropic](../asymmetric-tensor-isotropic/));
- the yield acceleration a₀ = c²/(2π R_h0) tied to the Hubble radius, with the author's R_h0 = 4200.4 Mpc;
- the refractive-index picture of lensing: light is bent by the gradient of an index set by the potential.

No parameter of this fork is fitted to data (the one run-time fit, a mass-to-light scale per galaxy
where an eval offers its inner rotation curve, is counted by the harness).  One functional form was
*selected* on a dev split and is charged (2 bits).  The cosmology cells and the gyroscope cell borrow code from the status quo and are flagged on the board.  Three packs are
declared out of scope.  The author's own cells are not touched: the original stays on the board as
it was extracted; this directory is the fork's and only the fork's.

Process note: the owner of this repository asked for a fork that passes more evals without
throwing out the model's core ideas.  Whether a change "keeps the core" is a judgement; the column
*why it keeps the core* states the judgement so that it can be disputed.

## The changes

Verdicts: the original's from the final run (`scoreboard/SCOREBOARD.md`), the fork's from
`./pe run -t asymmetric-tensor-fork` (results in `results/asymmetric-tensor-fork/`).  "median" is
the median over galaxies of χ²/n, the statistic of the rotation-curve evals (PASS ≤ 2).

| eval | original: answer, verdict | fork: answer, verdict | what was changed | why it keeps the core | cost |
|---|---|---|---|---|---|
| galaxies/sparc-rotation-curves | Newtonian inside r_t = √(GM_bar/a₀), flat v⁴ = a₀GM_bar outside, switch abrupt, one r_t per galaxy from the total mass. **FAIL**, median 7.5, χ²/dof 18.7 | g⁴ = g_N²(g² + a₀²) at each radius, i.e. g = ν(g_N/a₀) g_N with ν(y) = √((1 + √(1 + 4/y²))/2). **PASS** (marginal: median 1.85 in [1.76, 2.12]; holdout TENSION), χ²/dof 5.06 | the abrupt switch between the text's two zones replaced by one smooth relation whose two limits are exactly those zones; applied point by point | a₀ is the model's own c²/(2πR_h0) (1.10e-10 m/s²); the text calls the matching of the zones a constitutive model whose derivation is open (Preprint L1717) and prints no interpolating function, so one is supplied, with no new number | 2 bits charged: the form was selected among four parameter-free candidates on the dev split ([derivations/choose_interpolation.out](derivations/choose_interpolation.out)); the quadrature form had the lowest median but leaves a constant pull a₀/2 in the solar system, which would fail the planetary null test the original passes |
| galaxies/sparc-rar-binned (not counted) | g_N above a₀, √(a₀g_N) below. **FAIL**, χ²/dof 10.5 | the same ν. **FAIL**, χ²/dof 4.18 (the band edge for TENSION is 4) | as above | as above | none beyond the 2 bits.  The exponential ν of McGaugh et al., which was fitted to this binned relation by its authors, would pass it (mond: 0.69) but was not the dev-split choice and is not adopted |
| galaxies/sparc-outer-from-inner (not counted) | calibration data ignored. **FAIL**, χ²/dof 30 | the same ν, with one stellar mass-to-light scale per galaxy fitted to the inner half the eval offers (0.1 dex prior). **PASS** (marginal: median 1.96 in [1.68, 2.44]; holdout TENSION), χ²/dof 8.1 | as above, plus the one-number fit the eval invites and measures (fitted = 1) | the fit is to the eval's calibration data, which every theory may use; nothing of the model changes | one declared measured width (0.1 dex, Lelli et al. 2016); the procedure is mond's, rewritten |
| galaxies/sparc-btfr (not counted) | v⁴ = a₀(z) G M_bar. **PASS** (marginal), χ²/dof 1.93 | the same ν at the outermost measured radius. **PASS**, χ²/dof 1.26 | the plateau value replaced by the law at the finite radius where the speed is measured | far outside an isolated mass the law tends to the text's v⁴ = a₀GM_bar | none |
| galaxies/kids-lensing-rar | isotropic index of the baryons plus a cylindrical index with a shear ring at R_max = v/H₀, discs randomly oriented. **TENSION**, χ²/dof 2.07 (3.4σ) | light bent by the gradient of n = 1 + 2|Φ|/c² with ∇Φ = −g of the same law; thin-lens projection of a point mass. **PASS**, χ²/dof 1.35 (1.7σ) | the second, cylindrical index dropped; the one index is that of the potential that moves matter | keeps the text's picture (deflection = ∫∇⊥n dl) and its own isotropic index n_iso = 1 + 2GM/(rc²) in the Newtonian zone; only the dark-matter stand-in n_cyl, whose ring diverges, goes | none; the projection is the SDK's theory-neutral `pe_lensing.lensing_ratio` |
| galaxies/slacs-light-vs-matter | ratio 1. **PASS** | unchanged. **PASS** | – | – | – |
| cosmology/desi-dr2-bao, desi-dr1-bao, sdss-eboss-bao | D_M = r_opt = K[z/2 + ln(2z+1)/4], D_H = K/(1+z), D_V from r_true. **FAIL** 25σ, FAIL, FAIL | flat ΛCDM distances with the status quo's Ω_m = 0.295 and H₀ = c/R_h0 = 71.37 km/s/Mpc. **PASS** ×3 (0.86, 1.13, 0.84) | the distance laws are borrowed (code and Ω_m) from theories/status-quo | what survives of his cosmology is the Hubble radius: H₀ = c/K with his fitted K, the same radius that sets a₀.  No reading of his two distances works: the original's D_M/D_H drifts 7–17 % against the measured ratios, the R_h = ct reading 12 % at the Lyman-α point, the all-optical reading 40 % ([derivations/bao_readings.out](derivations/bao_readings.out)) | borrowed: the expansion history (flagged `borrows:status-quo` on every cosmology cell) and one number, Ω_m, with its fitted_on as declared there |
| cosmology/pantheonplus, des-sn5yr, des-dovekie and their node compilations, union3-nodes | d_L = (1+z) r_opt. Full compilations **PASS** (marginal); Pantheon+ nodes **FAIL** 5.3σ, DES nodes **TENSION**, Union3 **TENSION** | borrowed ΛCDM d_L. All **PASS** (nodes: 1.64, 1.86, 1.14, 1.41) | as above | as above | as above |
| cosmology/cosmic-chronometers | H = (c/K)(1+z). **PASS**, 1.04 | H = (c/K) E_ΛCDM(z). **PASS**, 0.45 | replaced only so that one expansion history serves every cosmology cell | H₀ = c/K is his | borrowed shape |
| cosmology/shoes-distance-ladder | **PASS**, 1.40 (in-sample through K) | **PASS**, 1.70 (in-sample through K) | as above | his K = 4200.4 Mpc gives H₀ = 71.4, between the status quo's 68.85 (which strains this eval at 5.9) and the ladder's own 73 | as above |
| cosmology/planck2018-*, desi-dr2-bao-absolute, cmb-temperature | abstain | abstain | nothing: the model has no hot early universe and the fork does not borrow one | – | – |
| lorentz/gw-polarization | scalar only (the symmetric wave is "longitudinal", the P-wave of the medium). **FAIL** 9σ | tensor modes present (all three outputs 0). **PASS**, flagged implied | the symmetric sector read by its own equation, G ≈ Inc(S) (Preprint L404) and □S = 0 in vacuum (L839–L844): the linearized Einstein tensor *is* the incompatibility of the strain, so the vacuum radiation of that sector is transverse-traceless; longitudinal and breathing parts are compatible strain, pure coordinates | keeps symmetric = gravity, antisymmetric = electromagnetism, one speed c for both; drops one word, "longitudinal", for the radiative part.  The static limit of the sector is Schwarzschild, which supports the reading | the author prints the opposite word (`stated: false`) |
| dynamics/gw170817-shapiro-delay (not counted) | abstain (light has two indices, the wave none) | 0 s. **PASS**, implied | with one index for light and the wave in the same sector, both cross a potential on the same null rays | follows from the two changes above | none |
| dynamics/solar-system-extra-acceleration | 0 above a₀ (abrupt). **PASS** | a₀²/(2g_N) ≈ 1e-18 m/s² at the Earth. **PASS** | the smooth law used for the planets too, so one law serves planets and galaxies | – | none |
| gravity/gyroscope-precession | geodetic case from the printed metric; frame dragging abstains. **PARTIAL** | Lense–Thirring rate from the status quo's module. **PASS**, implied, borrows:status-quo | the weak-field symmetric sector read as linearized general relativity, as for the waves | same reading as gw-polarization | borrowed code |
| gravity/* (the other five) | **PASS** (perihelion, deflection, Shapiro, redshift, shadow) | unchanged | – | – | – |
| lorentz/* (the other four), dynamics/gw170817-speed | **PASS** | unchanged | – | – | – |
| particle/alpha-s-running, electron-anomaly, higgs-mass | α_s = m_ec²/E, a_e = α/2π, m_H = v/2 (implied). **FAIL** ×3 (χ²/dof 6e4, 6.5e12, 336) | out of scope (abstain with the reason) | the particle pack declared outside the fork's scope (`theory.yaml: scope`) | no reading of the tensor supplies a β-function, the higher orders of the anomaly or the quartic coupling; answering wrongly serves no one | coverage: three fewer cells answered |
| atomic/hydrogen-levels, hydrogenlike-ionization, helium-ionization | Bohr's shell formula without reduced mass; helium closure. **FAIL** ×3 (flagged insensitive) | out of scope | the atomic pack declared outside the fork's scope | same | coverage: three fewer cells answered |
| nuclear/* | abstain (the manuscripts print per-nuclide outputs, no formula) | out of scope | – | – | – |
| dynamics/binary-pulsar-orbital-decay, double-pulsar-post-keplerian, g-dot, llr-nordtvedt, preferred-frame-gravity; lorentz/electron-isotropy | abstain (no two-body equations, no G-dot, no moving-body field, no moving-atom levels in the manuscripts) | unchanged: abstain, in scope (counts against coverage) | nothing; a reading would need equations the manuscripts do not give | – | – |

## What the numbers are made of

Of the original's eight cells worse than the status quo, the fork repairs four by borrowing the
status quo (three cosmology cells and the gyroscope), two by declaring the particle cells out of
scope, one by the polarization reading and one by its own galaxy law (marginally). Of its six new
firm passes only the weak-lensing cell is the fork's own. The second reviewer (review/REPORT-2.md)
holds that the borrowed ΛCDM, the standard ν and the reversed polarization reading together change
what the model is; the table above gives the other view, line by line.

## What a fork cannot fix

- The **rotation-curve pass is marginal** exactly as mond's is (median 1.85 against an edge of 2, holdout
  TENSION): the smooth law with a₀ = c²/(2πR_h0) is as good as, and no better than, Milgrom's law with a
  fitted a₀.  The binned RAR is still failed at the band edge, and outer-from-inner passes only marginally
  with a mass-to-light scale fitted per galaxy.
- The **cosmology is borrowed**.  The CLE Preprint's optical distance is not a small correction away from a
  passing BAO model; it is the wrong shape in D_M/D_H by 7–17 per cent, and neither of his two distances, nor
  the R_h = ct universe they are built on, passes DESI.  His H₀ survives; his distance law does not.
- The **polarization and frame-dragging answers are readings**, not derivations: they take the author's
  "G ≈ Inc(S)" over his "longitudinal".  A derivation of the radiative sector from the tensor would be the
  author's to write.
- **Particles and atoms**: the Cheat Sheet's statements there are Bohr's and Schwinger's first terms; the
  tensor adds nothing to them.  The honest fork says so and abstains.

## Files

- `modules/galaxies.py`, `modules/cosmology.py`, `modules/particle.py`, `modules/atomic.py`: rewritten (each says what changed).
- `modules/lorentz.py`, `modules/dynamics.py`, `modules/gravity.py`: the original with the functions marked FORK changed.
- `observables.d/*.yaml`: the original's manifest fragments with the changed entries rewritten; `stated: false` marks readings the author does not print.
- `derivations/choose_interpolation.py` (+ `.out`): the dev-split selection of ν.  `derivations/bao_readings.py` (+ `.out`): why no reading of his distances passes BAO.
