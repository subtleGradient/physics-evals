# chaplygin-gas — the generalized Chaplygin gas as one dark fluid

**Postulates.**

1. General relativity on a spatially flat, homogeneous and isotropic universe.
2. Besides baryons and radiation there is one perfect fluid, with the equation of state
   **p = −A / ρ^α** (A > 0, α > −1). It stands for dark matter and dark energy together.
3. Baryons, photons and neutrinos are as in the standard model: baryons dilute as a⁻³, photons are a
   black body at the measured T_cmb, neutrinos are massless with N_eff species.

**Consequence.** Energy conservation integrates in closed form,

    ρ(a) = ρ₀ [ A_s + (1 − A_s) a^(−3(1+α)) ]^(1/(1+α)),        A_s = A / ρ₀^(1+α),

so the fluid dilutes like pressureless matter early and tends to a constant late, and

    E(z)² = Ω_r (1+z)⁴ + Ω_b (1+z)³ + (1 − Ω_b − Ω_r) [ A_s + (1 − A_s)(1+z)^(3(1+α)) ]^(1/(1+α)).

α = 0 is **exactly** the background of flat ΛCDM, with Ω_m = Ω_b + (1 − Ω_b − Ω_r)(1 − A_s); α = 1 is the
original Chaplygin gas (p = −A/ρ, the equation of state of a tensioned membrane and of Chaplygin's
aerodynamics). Every cosmology observable follows from E(z) through `sdk/python/pe_cosmology.py`; the
sound horizon is that of the photon–baryon plasma with the fluid's early, matter-like density.

## What is derived, postulated, fitted

| observable | status | how |
|---|---|---|
| `cosmo.distance_modulus`, `cosmo.bao` | fitted | E(z) with the two fitted numbers of the fluid; the evals profile the scale |
| `cosmo.hubble_rate`, `cosmo.distance_modulus_absolute` | fitted | the same with H0 |
| `cosmo.cmb_acoustic_scale` | fitted | r_s(z_*)/D_M(z_*); one of the numbers the parameters are fitted to |
| `cosmo.bao_absolute` | fitted | distances over the computed sound horizon; **out of sample** (the eval is not counted, so by the pack's rule it is not fitted) |
| `cosmo.cmb_temperature` | derived | T_cmb (1 + z): the fluid does not couple to light |
| `cosmo.primordial_spectrum` | abstains | an equation of state says nothing about initial conditions |

Everything outside cosmology: not implemented. The model is a statement about the background
expansion. In its gravity sector it is general relativity, which is not re-implemented or borrowed here.

**Numbers** (all in `theory.yaml`, read from `ctx.parameters`):

| name | value | status | from |
|---|---|---|---|
| `A_s` | 0.706 | fitted | joint fit, 0.706 ± 0.015 |
| `alpha` | −0.13 | fitted | joint fit, −0.13 ± 0.05 |
| `H0_km_s_mpc` | 68.62 | fitted | joint fit, 68.63 ± 0.44 |
| `omega_b_h2` | 0.02237 | measured | Planck 2018 (arXiv:1807.06209, Table 2); the value the evals hand out as input. Needed because baryons are not part of the fluid |
| `N_eff` | 3.046 | postulated | the Standard-Model value assumed by Planck 2018; as in `status-quo` |

The fit is [derivations/fit_cosmology.py](derivations/fit_cosmology.py), output in
[derivations/fit_cosmology.out](derivations/fit_cosmology.out). It follows the pack's rule
(`evals/cosmology/fit_tools.py`), the same data as `theories/status-quo/derivations/cosmology_fit.py`:
the free numbers are fitted jointly to every counted cosmology eval the theory answers (Pantheon+ nodes,
DES Dovekie nodes, DESI DR2 BAO shape, the Planck acoustic angle, the chronometers, the Cepheid ladder;
the CMB-temperature eval is in the sum but no fitted number enters it). The cosmology evals are single
cases without an in-eval holdout; the uncounted evals are the out-of-sample checks.

## What the data say about α

| | A_s | α | H0 | χ² of the fit |
|---|---|---|---|---|
| α fixed at 0 (flat ΛCDM, separate baryons) | 0.740 | 0 | 68.85 | 117.97 |
| α free | 0.706 ± 0.015 | **−0.13 ± 0.05** | 68.63 ± 0.44 | 112.43 |
| α fixed at 1 (original Chaplygin gas) | 0.901 | 1 | 69.60 | 328.86 |

- **The counted evals prefer a slightly negative α over ΛCDM by Δχ² = 5.5 for one extra number (2.5σ).**
  The gain comes from the supernova nodes (Pantheon+ 31.1 → 27.6, DES Dovekie 21.7 → 17.1); the BAO
  shape gets slightly worse (10.3 → 11.6). A negative α makes the dark fluid's pressure more negative
  in the past than a cosmological constant's share would be; it is this family's way of expressing the
  same late-time preference that other analyses express as evolving dark energy. 2.5σ with one added
  parameter is not a detection.
- **The preference does not survive the one out-of-sample test that ties the late universe to the early
  one.** On `cosmology/desi-dr2-bao-absolute` (uncounted, therefore not fitted) the declared values give
  χ² = 47.7 for 13 points (4.5σ, TENSION) where the α = 0 fit gives 10.4: with α = −0.13 the fluid's
  early matter-like density is lower, the sound horizon at the drag epoch 1.4% longer, and the DESI
  distances in units of it too short. If that eval is added to the fit, α moves to −0.05 and the gain over
  ΛCDM shrinks to Δχ² = 2.3 (recorded in the fit output; not used for the declared values).
- **The original Chaplygin gas (α = 1) is excluded by the background alone**, Δχ² = 216.
- α > 0, the range usually considered physical for a unified fluid (its squared sound speed, c_s² = dp/dρ = α A_s / [A_s + (1 − A_s) a^(−3(1+α))] in units of c², is then not negative), is
  disfavoured: α = +0.1 costs Δχ² = 16 against the best fit and 10.5 against ΛCDM.

## Scores (2026-12-15, `./pe run -t chaplygin-gas -e 'cosmology/*'`)

| eval | verdict | closeness | χ²/dof |
|---|---|---|---|
| pantheonplus-nodes | PASS (1.7σ) | 96% | 1.45 |
| des-dovekie-nodes | PASS (0.5σ) | 98% | 0.90 |
| desi-dr2-bao | PASS (0.7σ) | 97% | 0.97 |
| planck2018-acoustic-scale | PASS | 100% | 0.01 (fitted to it) |
| cosmic-chronometers | PASS | 99% | 0.43 |
| cmb-temperature | PASS | 99% | 0.56 |
| shoes-distance-ladder | TENSION (4.1σ) | 71% | 6.25 |
| planck2018-primordial | abstain | | |
| (uncounted) desi-dr2-bao-absolute | TENSION (4.5σ) | 91% | 3.67 |
| (uncounted) pantheonplus, des-sn5yr, des-dovekie, des-sn5yr-nodes, union3-nodes, desi-dr1-bao, sdss-eboss-bao | PASS | 95–100% | 0.78–1.49 |

## Known failures and caveats

- The distance-ladder tension is the same as ΛCDM's (the model has the same early universe).
- Out-of-sample tension on the absolute BAO scale, above.
- **Only the background is implemented.** The fluid's perturbations are the model's known weak point:
  for α ≠ 0 its sound speed is not zero, and the matter power spectrum then shows oscillations or
  exponential blow-up unless |α| is tiny (Sandvik, Tegmark, Zaldarriaga & Waga 2004, from memory: |α| ≲ 10⁻⁵;
  the paper is not on this machine and no eval here asks for the power spectrum). An eval on the growth
  of structure or on the shape of the galaxy power spectrum would decide what these background evals cannot.
- z_* and z_drag are taken from the ΛCDM analysis of Planck, as the evals supply them.
- With α < 0 the fluid's squared sound speed is negative; as a fluid model that is unstable. The fit is
  reported as what the background data say, not as a viable fluid.

## References

None of these is on this machine; they are cited from memory and need checking.

- S. Chaplygin, Sci. Mem. Moscow Univ. Math. Phys. 21, 1 (1904) (the gas law p = −A/ρ in aerodynamics).
- A. Kamenshchik, U. Moschella and V. Pasquier, Phys. Lett. B 511, 265 (2001).
- M. C. Bento, O. Bertolami and A. A. Sen, Phys. Rev. D 66, 043507 (2002) (the generalized gas).
- H. B. Sandvik, M. Tegmark, M. Zaldarriaga and I. Waga, Phys. Rev. D 69, 123524 (2004) (perturbations).
