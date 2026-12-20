# Cosmology pack — distances, expansion, and the scales that anchor them

Sixteen evals on eight observables. Eight are counted in the totals; eight are shown only, because they hold
the same objects as a counted eval in another form or another analysis. Registry of observables:
[OBSERVABLES.md](OBSERVABLES.md).

## What is asked

| question | counted eval | shown, not counted |
|---|---|---|
| How does the brightness of Type Ia supernovae fall with redshift? (constant profiled) | pantheonplus-nodes, des-dovekie-nodes | pantheonplus, des-dovekie, des-sn5yr, des-sn5yr-nodes, union3-nodes |
| How do the angular and radial sizes of the BAO ruler change with redshift? (ruler profiled) | desi-dr2-bao | desi-dr1-bao, sdss-eboss-bao |
| …and when the theory has to compute the ruler? | | desi-dr2-bao-absolute |
| How fast did the universe expand? (absolute) | cosmic-chronometers | |
| How far away are nearby supernovae, in megaparsecs? (absolute) | shoes-distance-ladder | |
| At what angle is the sound horizon seen in the CMB? | planck2018-acoustic-scale | |
| How high are the second and third acoustic peaks relative to the first? (turn 5: dark matter at recombination) | cmb-acoustic-peak-heights | |
| How hot was the CMB in the past? | cmb-temperature | |
| What is the tilt of the primordial spectrum; are there tensor modes? | planck2018-primordial | |
| Do distant clocks run slow by (1 + z)? (session 3, pk-decisive) | supernova-spectral-aging, supernova-time-dilation | |
| Is the background a black body at every frequency? (session 3, pk-decisive) | cmb-spectrum-firas | |
| How does the surface brightness of galaxies fall with redshift? (Tolman's test; session 3, pk-decisive) | | tolman-surface-brightness (the expanding side's reduction), tolman-uv-surface-brightness (the static side's own reduction, its mirror) |
| How large is the energy density of empty space (asked as a prediction); how much radiation besides light filled the early universe? | | dark-energy-density, planck2018-radiation-density |

The first paragraph counts the evals of the first two sessions. Session 3 added the two questions above (three
counted evals on two new observables, `cosmo.time_dilation` and `cmb.monopole_spectrum`; what they can and cannot
separate is in [docs/session3/pk-decisive.md](../../docs/session3/pk-decisive.md)) and, from other helpers, evals
that are shown and not counted: dark-energy-density, planck2018-radiation-density and tolman-surface-brightness.
Every eval of the pack with its year and sectors is in [../ERAS.md](../ERAS.md).

## Three decisions that shape the pack

**1. Nuisance scales are free for everyone; absolute questions are separate evals.** No theory here
predicts the luminosity of a supernova, and most do not compute a sound horizon. The supernova evals
profile one additive constant and the BAO evals one multiplicative constant (through a `loguniform` prior
and `free_offset`), so only shapes are tested and nobody needs H0. The absolute scale is then asked
separately, where it is measured: cosmic chronometers, the Cepheid distance ladder, the CMB acoustic angle,
and BAO in units of a computed ruler. A theory that states no H0 or has no early universe abstains there.

**2. Full compilations are shown; their reduction to redshift nodes is what counts.** A goodness-of-fit
verdict on 1590 supernovae whose errors were tuned to give χ²/dof ≈ 1 cannot reject a theory that is worse
than the best by Δχ² = 45: the empty universe *passes* every unreduced supernova eval. Each compilation is
therefore also reduced, linearly and with its full covariance, to distance moduli at about twenty redshift
nodes (the form in which Union3 is published, with Union3's published node rule). For a smooth theory the
node χ² equals the full χ² minus a constant, so the same Δχ² is judged on 19 degrees of freedom.
`python3 evals/cosmology/compression_check.py` shows that the reduction loses less than one unit of χ²
for any curve near the data. See [pantheonplus-nodes/README.md](pantheonplus-nodes/README.md).

**3. One fitting rule for every theory.** A theory's free cosmological numbers are fitted jointly to every
counted cosmology eval it answers, with the harness's own χ² ([fit_tools.py](fit_tools.py); scripts and
their output are in each theory's `derivations/`). So no theory fails an eval because of where its
parameters happened to be fitted: what fails, fails at the theory's best. The uncounted evals are the
out-of-sample checks, with the caveat that they share supernovae or sky with the counted ones. None of the
single-compilation evals has an in-eval holdout; cmb-temperature does (17 independent cases).

## State of play (2026-12-15)

P pass, T tension (3–5σ), F fail, – abstain; χ²/dof. Counted evals first.

| eval | counts | points | status-quo | milne | asymmetric-tensor | eds | tired-light | newton |
|---|---|---|---|---|---|---|---|---|
| [pantheonplus-nodes](pantheonplus-nodes/README.md) | yes | 20 | P 31.1/19 | F 74.9/19 | F 70.1/19 | F 726.0/19 | F 1923.3/19 | F 1787.3/19 |
| [des-dovekie-nodes](des-dovekie-nodes/README.md) | yes | 20 | P 21.7/19 | T 49.5/19 | T 45.4/19 | F 943.5/19 | F 2581.4/19 | F 2382.5/19 |
| [desi-dr2-bao](desi-dr2-bao/README.md) | yes | 13 | P 10.3/12 | F 530.7/12 | F 700.0/12 | F 1524.2/12 | F 172.2/12 | F 10697/12 |
| [cosmic-chronometers](cosmic-chronometers/README.md) | yes | 15 | P 6.3/15 | P 16.1/15 | P 15.6/15 | P 20.3/15 | – | – |
| [planck2018-acoustic-scale](planck2018-acoustic-scale/README.md) | yes | 1 | P 0.1/1 | – | – | P 2.4/1 | – | – |
| [shoes-distance-ladder](shoes-distance-ladder/README.md) | yes | 4 | T 23.8/4 | P 5.3/4 | P 5.6/4 | F 896.6/4 | F 35.6/4 | – |
| [cmb-temperature](cmb-temperature/README.md) | yes | 45 | P 25.3/45 | P 25.3/45 | – | P 25.3/45 | F 3086.6/45 | – |
| [planck2018-primordial](planck2018-primordial/README.md) | yes | 2 | P 0.0/2 | – | – | F 69.8/2 | – | – |
| [pantheonplus](pantheonplus/README.md) | no | 1590 | P 1407.1/1589 | P 1451.4/1589 | P 1449.0/1589 | F 2101.3/1589 | F 3302.2/1589 | F 3169.0/1589 |
| [des-dovekie](des-dovekie/README.md) | no | 1820 | P 1637.0/1819 | P 1664.8/1819 | P 1662.4/1819 | F 2558.8/1819 | F 4202.5/1819 | F 4009.1/1819 |
| [des-sn5yr](des-sn5yr/README.md) | no | 1829 | P 1652.4/1828 | P 1665.1/1828 | P 1668.4/1828 | F 2395.0/1828 | F 3796.6/1828 | F 3637.6/1828 |
| [des-sn5yr-nodes](des-sn5yr-nodes/README.md) | no | 20 | P 35.4/19 | T 48.2/19 | T 50.0/19 | F 778.1/19 | F 2173.5/19 | F 2008.7/19 |
| [union3-nodes](union3-nodes/README.md) | no | 22 | P 29.6/21 | P 39.3/21 | T 49.7/21 | F 295.6/21 | F 844.5/21 | F 767.8/21 |
| [desi-dr1-bao](desi-dr1-bao/README.md) | no | 12 | P 12.4/11 | F 185.4/11 | F 241.4/11 | F 521.1/11 | F 76.9/11 | F 3729.5/11 |
| [sdss-eboss-bao](sdss-eboss-bao/README.md) | no | 13 | P 10.1/12 | F 116.9/12 | F 151.9/12 | F 402.3/12 | T 35.2/12 | F 2809.5/12 |
| [desi-dr2-bao-absolute](desi-dr2-bao-absolute/README.md) | no | 13 | P 10.3/13 | – | – | F 6582.7/13 | – | – |

What the table says, in words:

- **status-quo** (flat ΛCDM; Ω_m = 0.295, H0 = 68.85 fitted, N_eff postulated, n_s fitted) passes every shape
  test, passes the absolute BAO scale with a ruler computed from the early universe, and is in **tension with
  the Cepheid distance ladder at 3.9σ even though the ladder is in its fit** (5.0σ if it is left out): the
  Hubble tension. The CMB acoustic angle and n_s are inputs of the model, not predictions, and are declared so.
- **milne** and the **asymmetric-tensor** CLE distance law are close to each other on supernovae (q0 = 0 for
  both): excluded at 5.3–5.7σ by the Pantheon+ nodes, in tension at 3.4–3.8σ with the DES nodes, worse than
  flat ΛCDM by Δχ² = 39–44 on the first and 24–28 on the second, and excluded by BAO at more than 20σ with the ruler free.
  Both fit the distance ladder; the CLE scale radius was fitted to it by its author.
- **eds** fits the CMB acoustic angle with H0 = 46.85 and nothing else.
- **tired-light** fails wherever it answers, most simply on the temperature of the CMB in the past.
- **newton** here is the Euclidean Hubble law, the zeroth-order baseline.

## Checks against the literature

Each loader, fed to a flat-ΛCDM fit, reproduces the published single-data-set result:

| data | this pack | published |
|---|---|---|
| Pantheon+ (1590 SNe) | Ω_m = 0.332 ± 0.018, χ² = 1402.9 | 0.334 ± 0.018 (Brout et al. 2022) |
| Pantheon+ with SH0ES calibrators | H0 = 73.5 ± 1.0 | 73.6 ± 1.1 (Brout et al. 2022, Table 3) |
| Union3 nodes | Ω_m = 0.356 ± 0.027, χ² = 23.96 | 0.356 (+0.028/−0.026), 24.0 (Rubin et al. 2023, Table 9) |
| DESI DR2 BAO | Ω_m = 0.297 ± 0.009, χ² = 10.26 | 0.2975 ± 0.0086, 10.2 (DESI 2025) |
| DESI DR1 BAO | Ω_m = 0.294 ± 0.015, χ² = 12.4 | 0.295 ± 0.015, 12.66 (DESI 2024) |
| sound horizon at Planck's parameters | r* = 144.43, r_drag = 147.09 Mpc | 144.43 ± 0.26, 147.09 ± 0.26 (Planck 2018, Table 2) |

## Not here, and why

- **Time dilation of supernova light curves** (the other cheap killer of tired light): the measurement
  (DES 2024, arXiv:2406.05050) is not on this machine.
- **The 32-point cosmic-chronometer compilation**: only Moresco's 15 points come with a covariance.
- **eBOSS emission-line galaxies and the Main Galaxy Sample likelihoods**: not Gaussian.
- **Growth of structure** (fσ8 from redshift-space distortions; the files are in the owner's uploads): needs
  a theory of perturbations, a different observable, and was outside the brief.
- **The CMB power spectrum itself**: no likelihood on this machine; the acoustic angle and n_s are the two
  numbers taken from it, both through the ΛCDM reduction, and both say so.

## Files

    _shared.py               loaders, the node reduction, BAO and chronometer covariances
    compression_check.py     is the node reduction lossless? (prints the tables quoted in the READMEs)
    fit_tools.py             the common fitting rule, used by theories/*/derivations/
    OBSERVABLES.md           the pack's rows of the observable registry

## Two cautions from the independent review

- **"Excluded by supernovae" is a statement about one compilation.** The CLE distance law of the
  asymmetric-tensor model and the empty (Milne) universe FAIL on the Pantheon+ nodes (5.3σ and 5.7σ)
  and are in TENSION (3.4σ to 3.8σ) on the DES and Union3 nodes. The FAIL is within ten per cent in
  errors of the 5σ line and is marked marginal.
- **Some passes could not have failed.** The CMB acoustic scale is one number, and every theory that
  fits H₀ to it passes by construction; the status quo's primordial tilt is a fitted parameter. Such
  cells are flagged `restated` and are not counted as firm passes. The asymmetric-tensor model's pass
  on the distance ladder is in-sample by its author's own fit (its R_h0 was fitted to Pantheon+ with
  the SH0ES calibration).
