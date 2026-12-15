# rh-ct — Melia's R_h = ct universe

**Postulates.**

1. The universe is a Friedmann–Robertson–Walker space-time, spatially flat.
2. Its gravitational radius R_h = c/H equals ct at all times (Melia's reading of Weyl's postulate and
   Birkhoff's theorem). In Friedmann language the total fluid obeys ρ + 3p = 0, whatever it is made of.

**Consequence.** a(t) ∝ t, E(z) = 1 + z, neither acceleration nor deceleration at any epoch. Line-of-sight
and transverse comoving distance (c/H0) ln(1 + z); luminosity distance (c/H0)(1 + z) ln(1 + z);
D_H = (c/H0)/(1 + z). There is no shape parameter.

**Is this the Milne model?** No, although the expansion law is the same. [`milne`](../milne/) is the
*empty* universe, which the Friedmann equation makes *open* (Ω_k = 1): its transverse distance is
(c/H0) sinh(ln(1 + z)). Here space is flat and the distance is (c/H0) ln(1 + z). The two agree to first
order in z and differ by the factor sinh(x)/x, x = ln(1 + z): 2% at z = 0.4, 8% at z = 1, 26% at z = 2.3.
Nothing but the curvature differs, so the pair of theories is a clean test of whether an eval can see
curvature at fixed expansion history. It can: on the supernova shape evals the flat version is the worse
of the two (Pantheon+ nodes χ² 133 against 75), on the BAO distances it is the better (DESI DR2 172
against 531), and both fail both.

## What is derived, postulated, fitted

| observable | status | how |
|---|---|---|
| `cosmo.distance_modulus` | derived | (1 + z_hel) ln(1 + z_cmb); the evals profile the constant |
| `cosmo.bao` | derived | D_M = ln(1 + z), D_H = 1/(1 + z), D_V from both; the evals profile the ruler |
| `cosmo.hubble_rate` | fitted | H0 (1 + z) with the one fitted number |
| `cosmo.distance_modulus_absolute` | fitted | the same distances with H0 |
| `cosmo.cmb_temperature` | derived | T_cmb (1 + z), as in any Robertson–Walker expansion that conserves photons |
| `cosmo.cmb_acoustic_scale`, `cosmo.bao_absolute` | abstains | with a ∝ t from t = 0 the comoving sound horizon ∫ c_s dt/a diverges logarithmically; the standard ruler does not exist in this model. Melia's papers treat the acoustic scale differently; that treatment is not on this machine and is not implemented |
| `cosmo.primordial_spectrum` | abstains | no statement implemented |

**The one number.** `H0_km_s_mpc = 71.6`, fitted by [derivations/fit_h0.py](derivations/fit_h0.py)
under the pack's rule (jointly to every counted cosmology eval the theory answers; the evals are single
cases without an in-eval holdout, so "dev" is all of each). Output: [derivations/fit_h0.out](derivations/fit_h0.out).
It enters only the two absolute evals; every shape answer is parameter-free.

## Scores (2026-12-15, `./pe run -t rh-ct -e 'cosmology/*'`)

| eval | verdict | closeness | χ²/dof |
|---|---|---|---|
| pantheonplus-nodes | FAIL (8.9σ) | 86% | 6.98 |
| des-dovekie-nodes | FAIL (9.5σ) | 87% | 7.61 |
| desi-dr2-bao | FAIL (11.5σ) | 91% | 14.4 |
| cosmic-chronometers | PASS | 86% | 1.06 |
| cmb-temperature | PASS | 99% | 0.56 |
| shoes-distance-ladder | PASS | 97% | 1.48 |
| planck2018-acoustic-scale, desi-dr2-bao-absolute, planck2018-primordial | abstain | | |
| (uncounted) pantheonplus, des-sn5yr, des-dovekie: PASS at χ²/dof 0.95–0.97; des-sn5yr-nodes FAIL; desi-dr1-bao FAIL; sdss-eboss-bao TENSION; union3-nodes TENSION | | | |

The unreduced supernova evals pass in absolute terms because a goodness-of-fit on 1,600 objects dilutes a
shape error of a few hundredths of a magnitude; the node versions of the same data do not.

## Known failures and caveats

- Supernova Hubble-diagram shape and BAO distance ratios, as above. The linear expansion passes the
  chronometer data (H ∝ 1 + z is close to what they show below z = 2) and the local distance ladder.
- Melia and collaborators argue that supernova data must be re-reduced with the light-curve nuisance
  parameters fitted within each model, and report that R_h = ct then competes with ΛCDM. The evals here
  use the published, ΛCDM-calibrated distances and profile only an additive constant; that objection is
  therefore not tested here. (Statement from memory; the papers are not on this machine.)
- The model has no account here of nucleosynthesis, of the CMB spectrum, or of structure growth.

## References

Neither paper is on this machine; titles and journal references are from memory and need checking.

- F. Melia, "The cosmic horizon", Mon. Not. R. Astron. Soc. 382, 1917 (2007).
- F. Melia and A. S. H. Shevchuk, "The R_h = ct universe", Mon. Not. R. Astron. Soc. 419, 2579 (2012).
