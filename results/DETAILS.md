# Results in detail

Generated 2026-12-15T22:31:49+00:00. One section per eval. D is the root-mean-square pull (1 = as good as the data), including the theory's own predictive width where parameters fitted elsewhere are uncertain. † a parameter was fitted on this eval's own data. ‡ fails as a point prediction, passes within the uncertainty of its fitted parameters. The last column is chi-squared minus the reference theory's.

## atomic/helium-like-ground-state

Two-electron atoms He I ... C V: ground-level ionization energy.  Given the charge, mass and charge radius of the nuclei 4He, 7Li, 9Be, 11B and 12C, what energy removes one electron from the 1s^2 ground level of the two-electron atom or ion, leaving the one-electron ion in its ground level? Helium to one part in 10^6, the ions to one part in 10^4.

5 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 1.23e+06; zero-prediction D = 4.47e+05.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0.079802 | 5 | 1 |  | 0.126 | 1.00 | direct |  | +0 |
| `binyamin-at@areal` | FAIL | 55347 | 5 | 0 |  | 105 | 0.64 | direct |  | +5.535e+04 |
| `binyamin-at@isotropic` | FAIL | 55347 | 5 | 0 |  | 105 | 0.64 | direct |  | +5.535e+04 |
| `lookup` | PASS | 0.079802 | 5 | 1 |  | 0.126 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0.079802 | 5 | 1 |  | 0.126 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 6.0944e+13 | 5 | 0 |  | 3.49e+06 | 0.00 | direct |  | +6.094e+13 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## atomic/helium-like-n2-levels

Two-electron atoms He I ... B IV: the 1s2s and 1s2p levels to 1e-3.  Given the charge and mass of the nuclei 4He, 7Li, 9Be and 11B, what energy removes the outer electron from each of the six levels 1s2s 3S1, 1s2s 1S0, 1s2p 3P0,1,2 and 1s2p 1P1 of the two-electron atom or ion, to one part in 10^3?

24 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 1.75e+05; zero-prediction D = 1e+03.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0.357 | 24 | 1 |  | 0.122 | 1.00 | direct |  | +0 |
| `lookup` | PASS | 0.357 | 24 | 1 |  | 0.122 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0.357 | 24 | 1 |  | 0.122 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 3.3702e+08 | 24 | 0 |  | 3.75e+03 | 0.00 | direct |  | +3.37e+08 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## atomic/hydrogen-fine-structure

Hydrogen: fine-structure intervals to 1e-2.  By how much does the level (n, l, j = l + 1/2) of atomic hydrogen lie above the level (n, l, j = l - 1/2), to one per cent?

9 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 4.01e+11; zero-prediction D = 100.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0.086757 | 9 | 1 |  | 0.0982 | 1.00 | direct |  | +0 |
| `binyamin-at@areal` | FAIL | 90000 | 9 | 0 |  | 100 | 0.00 | direct |  | +9e+04 |
| `binyamin-at@isotropic` | FAIL | 90000 | 9 | 0 |  | 100 | 0.00 | direct |  | +9e+04 |
| `dirac` | PASS | 0.40419 | 9 | 1 |  | 0.212 | 1.00 | direct |  | +0.3174 |
| `bohr` | FAIL | 90000 | 9 | 0 |  | 100 | 0.00 | direct |  | +9e+04 |
| `lookup` | PASS | 0.086757 | 9 | 1 |  | 0.0982 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0.086757 | 9 | 1 |  | 0.0982 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 3.3068e+22 | 9 | 0 |  | 6.06e+10 | 0.00 | direct |  | +3.307e+22 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## atomic/hydrogen-gross-structure

Hydrogen: level energies to 1e-4.  Given the charge and mass of the proton, what are the energies of the measured levels (n = 2 ... 12) of atomic hydrogen above the 1s ground level, to one part in 10^4?

27 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 1.05e+06; zero-prediction D = 1e+04.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 7.2537e-10 | 27 | 1 |  | 5.18e-06 | 1.00 | direct |  | +0 |
| `binyamin-at@areal` | FAIL | 768.63 | 27 | 1.53e-144 |  | 5.34 | 0.82 | direct |  | +768.6 |
| `binyamin-at@isotropic` | FAIL | 768.63 | 27 | 1.53e-144 |  | 5.34 | 0.82 | direct |  | +768.6 |
| `dirac` | PASS | 0.019444 | 27 | 1 |  | 0.0268 | 1.00 | direct |  | +0.01944 |
| `bohr` | PASS | 0.33191 | 27 | 1 |  | 0.111 | 1.00 | direct |  | +0.3319 |
| `lookup` | PASS | 7.2537e-10 | 27 | 1 |  | 5.18e-06 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 7.2537e-10 | 27 | 1 |  | 5.18e-06 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.0555e+13 | 27 | 0 |  | 6.25e+05 | 0.00 | direct |  | +1.055e+13 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## atomic/hydrogen-lamb-shift

Hydrogen: Lamb shifts to 1e-2.  By how much does the level (n, l, j) of atomic hydrogen lie above the level (n, l + 1, j) with the same n and j, which the Dirac equation leaves degenerate with it (2s1/2 - 2p1/2 and its analogues), to one per cent?

7 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 2.55e+11; zero-prediction D = 65.6.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 3.13 | 7 | 0.873 |  | 0.669 | 1.00 | direct |  | +0 |
| `binyamin-at@areal` | FAIL | 30146 | 7 | 0 |  | 65.6 | 0.00 | direct |  | +3.014e+04 |
| `binyamin-at@isotropic` | FAIL | 30146 | 7 | 0 |  | 65.6 | 0.00 | direct |  | +3.014e+04 |
| `dirac` | FAIL | 30146 | 7 | 0 |  | 65.6 | 0.00 | direct |  | +3.014e+04 |
| `bohr` | FAIL | 30146 | 7 | 0 |  | 65.6 | 0.00 | direct |  | +3.014e+04 |
| `lookup` | PASS | 3.13 | 7 | 0.873 |  | 0.669 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 3.13 | 7 | 0.873 |  | 0.669 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.3447e+25 | 7 | 0 |  | 1.39e+12 | 0.00 | direct |  | +1.345e+25 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## atomic/hydrogen-levels-ppb

Hydrogen: level energies to 1e-9.  Given the charge, mass and charge radius of the proton, what are the energies of the measured levels (n = 2 ... 12) of atomic hydrogen above the 1s ground level, to one part in 10^9?

27 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 1.05e+11; zero-prediction D = 1e+09.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 7.2537 | 27 | 1 |  | 0.518 | 1.00 | direct |  | +0 |
| `binyamin-at@areal` | FAIL | 7.6863e+12 | 27 | 0 |  | 5.34e+05 | 0.36 | direct |  | +7.686e+12 |
| `binyamin-at@isotropic` | FAIL | 7.6863e+12 | 27 | 0 |  | 5.34e+05 | 0.36 | direct |  | +7.686e+12 |
| `dirac` | FAIL | 1.9444e+08 | 27 | 0 |  | 2.68e+03 | 0.62 | direct |  | +1.944e+08 |
| `bohr` | FAIL | 3.3191e+09 | 27 | 0 |  | 1.11e+04 | 0.55 | direct |  | +3.319e+09 |
| `lookup` | PASS | 7.2537 | 27 | 1 |  | 0.518 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 7.2537 | 27 | 1 |  | 0.518 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.0555e+23 | 27 | 0 |  | 6.25e+10 | 0.00 | direct |  | +1.055e+23 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## atomic/hydrogenlike-ions-ground-state

One-electron ions H I ... C VI: ground-level ionization energy to 1e-4.  Given the charge, mass and charge radius of the nuclei 1H, 4He, 7Li, 9Be, 11B and 12C, what energy removes the single electron of the one-electron ion from its ground level, to one part in 10^4?

6 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 2.93e+04; zero-prediction D = 1e+04.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 3.244e-05 | 6 | 1 |  | 0.00233 | 1.00 | direct |  | +0 |
| `binyamin-at@areal` | FAIL | 51.81 | 6 | 2.04e-09 |  | 2.94 | 0.88 | direct |  | +51.81 |
| `binyamin-at@isotropic` | FAIL | 51.81 | 6 | 2.04e-09 |  | 2.94 | 0.88 | direct |  | +51.81 |
| `dirac` | PASS | 0.48432 | 6 | 0.998 |  | 0.284 | 1.00 | direct |  | +0.4843 |
| `bohr` | FAIL | 32.026 | 6 | 1.61e-05 |  | 2.31 | 0.91 | direct |  | +32.03 |
| `lookup` | PASS | 3.244e-05 | 6 | 1 |  | 0.00233 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 3.244e-05 | 6 | 1 |  | 0.00233 | 1.00 | direct |  | +8.252e-15 |
| `noise` | FAIL | 7.6778e+10 | 6 | 0 |  | 1.13e+05 | 0.00 | direct |  | +7.678e+10 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## atomic/ionization-energies-h-to-c

Ionization energies of all atoms and ions from H to C, to 5 per cent.  For each of the 21 atoms and ions with nuclear charge 1 ... 6 and 1 ... Z electrons, what is the least energy that removes one electron from the ground level, to five per cent?

21 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 711; zero-prediction D = 20.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 11.638 | 21 | 0.949 |  | 0.744 | 1.00 | direct |  | +0 |
| `binyamin-at@areal` | PART (52% of points) | 0.0004517 | 11 | 1 |  | 0.00641 | 0.52 | adapter:atomic.ionization_from_one_and_two_electron_levels |  |  |
| `binyamin-at@isotropic` | PART (52% of points) | 0.0004517 | 11 | 1 |  | 0.00641 | 0.52 | adapter:atomic.ionization_from_one_and_two_electron_levels |  |  |
| `dirac` | PART (29% of points) | 1.9373e-06 | 6 | 1 |  | 0.000568 | 0.29 | adapter:atomic.ionization_from_one_electron_levels |  |  |
| `bohr` | PART (29% of points) | 0.0001281 | 6 | 1 |  | 0.00462 | 0.29 | adapter:atomic.ionization_from_one_electron_levels |  |  |
| `lookup` | PASS | 11.638 | 21 | 0.949 |  | 0.744 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 11.638 | 21 | 0.949 |  | 0.744 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 9.123e+06 | 21 | 0 |  | 659 | 0.00 | direct |  | +9.123e+06 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## cosmology/bao-desi-dr2

DESI DR2 BAO (13 distance ratios, 7 tracers, 0.295 <= z <= 2.33).  At the effective redshifts of the seven DESI DR2 tracer samples, what are the sizes of the baryon acoustic feature across and along the line of sight, expressed as D_M/r_d and D_H/r_d (D_V/r_d for the lowest-redshift sample)? Parameters are frozen from the train evals.

13 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 126; zero-prediction D = 100.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 23.224 | 13 | 0.0391 |  | 1.47 | 0.92 | adapter:cosmology.bao |  | +0 |
| `claude-medium@elastic` | PASS | 23.172 | 13 | 0.0397 |  | 1.47 | 0.92 | adapter:cosmology.bao |  | -0.05244 |
| `claude-medium@capillary` | FAIL | 3371.3 | 13 | 0 |  | 16.1 | 0.40 | adapter:cosmology.bao |  | +3348 |
| `claude-medium@capillary-simple` | FAIL | 3371.3 | 13 | 0 |  | 16.1 | 0.40 | adapter:cosmology.bao |  | +3348 |
| `binyamin-at@areal` | FAIL | 776.21 | 13 | 1.72e-157 |  | 7.73 | 0.56 | direct |  | +753 |
| `binyamin-at@isotropic` | FAIL | 776.21 | 13 | 1.72e-157 |  | 7.73 | 0.56 | direct |  | +753 |
| `claude-medium@river` | PASS | 23.172 | 13 | 0.0397 |  | 1.47 | 0.92 | adapter:cosmology.bao |  | -0.05244 |
| `wcdm` | PASS | 20.294 | 13 | 0.0881 |  | 1.43 | 0.92 | adapter:cosmology.bao |  | -2.93 |
| `milne` | FAIL | 580.87 | 13 | 9.14e-116 |  | 6.68 | 0.59 | adapter:cosmology.bao |  | +557.6 |
| `eds` | FAIL | 1536 | 13 | 0 |  | 10.9 | 0.48 | adapter:cosmology.bao |  | +1513 |
| `lookup` | PASS | 23.224 | 13 | 0.0391 |  | 1.34 | 0.94 | direct |  | +0 |
| `lookup-smart` | PASS | 23.224 | 13 | 0.0391 |  | 1.34 | 0.94 | direct |  | +0 |
| `noise` | FAIL | 3.0846e+05 | 13 | 0 |  | 154 | 0.00 | direct |  | +3.084e+05 |

No prediction: `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `newton`, `mond@rar`, `mond@simple`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## cosmology/bao-sdss

SDSS BAO: MGS + BOSS DR12 + eBOSS DR16 (13 distance ratios, 0.15 <= z <= 2.33).  At the effective redshifts of six SDSS tracer samples, what are the sizes of the baryon acoustic feature across and along the line of sight, expressed as D_M/r_d, D_H/r_d (or their average D_V/r_d)?

13 points; split: train; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 86.4; zero-prediction D = 44.9.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 11.613 | 13 | 0.393 |  | 0.945 | 1.00 | adapter:cosmology.bao | cosmo_Omega_m, cosmo_H0 | +0 |
| `claude-medium@elastic` | PASS | 11.586 | 13 | 0.396 |  | 0.944 | 1.00 | adapter:cosmology.bao | Omega_m, H0_rd_over_c | -0.02713 |
| `claude-medium@capillary` | FAIL | 990.31 | 13 | 2.33e-205 |  | 8.73 | 0.43 | adapter:cosmology.bao | Omega_b, H0_rd_over_c | +978.7 |
| `claude-medium@capillary-simple` | FAIL | 990.31 | 13 | 2.33e-205 |  | 8.73 | 0.43 | adapter:cosmology.bao | Omega_b, H0_rd_over_c | +978.7 |
| `binyamin-at@areal` | FAIL | 190.28 | 13 | 3.29e-34 |  | 3.83 | 0.65 | direct | cle_K_over_rd | +178.7 |
| `binyamin-at@isotropic` | FAIL | 190.28 | 13 | 3.29e-34 |  | 3.83 | 0.65 | direct | cle_K_over_rd | +178.7 |
| `claude-medium@river` | PASS | 11.586 | 13 | 0.396 |  | 0.944 | 1.00 | adapter:cosmology.bao | Omega_m, H0_rd_over_c | -0.02713 |
| `wcdm` | PASS | 8.5513 | 13 | 0.575 |  | 0.811 | 1.00 | adapter:cosmology.bao | cosmo_Omega_m, cosmo_H0, cosmo_w | -3.062 |
| `milne` | FAIL | 144.06 | 13 | 9.06e-25 |  | 3.33 | 0.68 | adapter:cosmology.bao | cosmo_H0_rd_over_c | +132.4 |
| `eds` | FAIL | 392.28 | 13 | 1.63e-76 |  | 5.49 | 0.55 | adapter:cosmology.bao | cosmo_H0_rd_over_c | +380.7 |
| `lookup` | PASS | 11.613 | 13 | 0.56 |  | 0.945 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 11.613 | 13 | 0.56 |  | 0.945 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 18787 | 13 | 0 |  | 38 | 0.04 | direct |  | +1.878e+04 |

No prediction: `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `newton`, `mond@rar`, `mond@simple`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## cosmology/cmb-acoustic-scale

CMB acoustic angular scale theta_* (Planck 2018, 0.03%).  What angle does the sound horizon at photon decoupling subtend on the sky today? Parameters are frozen from the supernova and BAO train evals (their uncertainty is propagated by the harness), so this asks whether a theory fitted to the universe at z < 2.5 predicts the acoustic scale at z = 1090.

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 2.96e+03; zero-prediction D = 3.47e+03.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS‡ | 0.87484 | 1 | 0.35 | 0.35 | 31.4 | 0.57 | direct |  | +0 |
| `wcdm` | FAIL | 5690 | 1 | 0 |  | 91.6 | 0.43 | direct |  | +5689 |
| `lookup` | PASS | 0.87484 | 1 | 0.35 |  | 0.935 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0.87484 | 1 | 0.35 |  | 0.935 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 6.2672e+06 | 1 | 0 |  | 2.5e+03 | 0.02 | direct |  | +6.267e+06 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## cosmology/cosmic-chronometers

Cosmic chronometers: H(z) at 15 redshifts (0.18 <= z <= 1.97) with systematic covariance.  How fast does redshift change with the age of the universe, H(z) = -(1+z)^-1 dz/dt, at 15 redshifts where it has been measured from the differential ages of passively evolving galaxies? Absolute units: this is the only eval here that tests the Hubble constant itself. Parameters are frozen from the train evals.

15 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 96.8; zero-prediction D = 4.53.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 6.1981 | 15 | 0.976 |  | 0.654 | 1.00 | adapter:cosmology.hubble_rate |  | +0 |
| `claude-medium@elastic` | PASS† | 7.8799 | 15 | 0.895 |  | 0.729 | 1.00 | adapter:cosmology.hubble_rate | H0 (no holdout) | +1.682 |
| `claude-medium@capillary` | PASS† | 26.611 | 15 | 0.0216 |  | 1.33 | 0.81 | adapter:cosmology.hubble_rate | H0 (no holdout) | +20.41 |
| `claude-medium@capillary-simple` | PASS† | 26.611 | 15 | 0.0216 |  | 1.33 | 0.81 | adapter:cosmology.hubble_rate | H0 (no holdout) | +20.41 |
| `binyamin-at@areal` | PASS† | 16.142 | 15 | 0.305 |  | 1.04 | 0.98 | direct | cle_K (no holdout) | +9.944 |
| `binyamin-at@isotropic` | PASS† | 16.142 | 15 | 0.305 |  | 1.04 | 0.98 | direct | cle_K (no holdout) | +9.944 |
| `claude-medium@river` | PASS† | 7.8799 | 15 | 0.895 |  | 0.729 | 1.00 | adapter:cosmology.hubble_rate | H0 (no holdout) | +1.682 |
| `wcdm` | PASS | 6.8911 | 15 | 0.961 |  | 0.7 | 1.00 | adapter:cosmology.hubble_rate |  | +0.693 |
| `milne` | PASS† | 16.071 | 15 | 0.309 |  | 1.04 | 0.98 | adapter:cosmology.hubble_rate | cosmo_H0 (no holdout) | +9.873 |
| `eds` | FAIL† | 78.127 | 15 | 6.29e-11 |  | 2.28 | 0.45 | adapter:cosmology.hubble_rate | cosmo_H0 (no holdout) | +71.93 |
| `lookup` | PASS | 6.1981 | 15 | 0.976 |  | 0.643 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 6.1981 | 15 | 0.976 |  | 0.643 | 1.00 | direct |  | +8.882e-16 |
| `noise` | FAIL | 1.405e+05 | 15 | 0 |  | 96.8 | 0.00 | direct |  | +1.405e+05 |

No prediction: `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `newton`, `mond@rar`, `mond@simple`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## cosmology/h0-distance-ladder

Local distance ladder (SH0ES): Cepheid-calibrated SNe Ia against the Hubble flow at 0.023 < z < 0.15.  Type Ia supernovae in 37 nearby galaxies with Cepheid distances fix the absolute magnitude of the standard candle; 277 supernovae in the Hubble flow then give distances in metres at known redshifts. Is the theory's Hubble constant, with its own distance-redshift shape, consistent with them? One number is tested. For a theory whose H0 is already fixed by the train evals this is the Hubble tension.

2 points; split: test; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 75.5; zero-prediction D = None.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | FAIL | 35.186 | 2 | 4.57e-06 |  | 4.65 | 0.64 | adapter:cosmology.distance_modulus; direct |  |  |
| `claude-medium@elastic` | PASS† | 0.12007 | 2 | 0.729 |  | 0.264 | 1.00 | adapter:cosmology.distance_modulus; direct | H0 (no holdout) |  |
| `claude-medium@capillary` | PASS† | 0.038402 | 2 | 0.845 |  | 0.139 | 1.00 | adapter:cosmology.distance_modulus; direct | H0 (no holdout) |  |
| `claude-medium@capillary-simple` | PASS† | 0.038402 | 2 | 0.845 |  | 0.139 | 1.00 | adapter:cosmology.distance_modulus; direct | H0 (no holdout) |  |
| `binyamin-at@areal` | PASS† | 0.69791 | 2 | 0.403 |  | 0.591 | 1.00 | direct | cle_K (no holdout) |  |
| `binyamin-at@isotropic` | PASS† | 0.69791 | 2 | 0.403 |  | 0.591 | 1.00 | direct | cle_K (no holdout) |  |
| `claude-medium@river` | PASS† | 0.12007 | 2 | 0.729 |  | 0.264 | 1.00 | adapter:cosmology.distance_modulus; direct | H0 (no holdout) |  |
| `wcdm` | FAIL | 77.99 | 2 | 1.04e-18 |  | 7.5 | 0.53 | adapter:cosmology.distance_modulus; direct |  |  |
| `milne` | PASS† | 0.69174 | 2 | 0.406 |  | 0.588 | 1.00 | adapter:cosmology.distance_modulus; direct | cosmo_H0 (no holdout) |  |
| `eds` | PASS† | 7.0972 | 2 | 0.00772 |  | 1.88 | 0.85 | adapter:cosmology.distance_modulus; direct | cosmo_H0 (no holdout) |  |
| `lookup` | FAIL | 35.186 | 2 | 3e-09 |  | 4.19 | 0.67 | direct |  |  |
| `lookup-smart` | FAIL | 35.186 | 2 | 3e-09 |  | 4.19 | 0.67 | direct |  |  |
| `noise` | FAIL | 1990.5 | 2 | 0 |  | 31.5 | 0.20 | direct |  |  |

No prediction: `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `newton`, `mond@rar`, `mond@simple`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## cosmology/sn-des-dovekie

DES-SN5YR supernova Hubble diagram, Dovekie recalibration (1820 SNe Ia, 0.025 < z < 1.14).  Given the redshifts of 1820 photometrically classified Type Ia supernovae (Dark Energy Survey 5-year sample plus low-redshift anchors), how does their standardised brightness vary with redshift? Only the shape is asked (one free additive constant). Parameters are frozen from the train evals.

18 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 125; zero-prediction D = 116.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 16.268 | 18 | 0.505 |  | 1.02 | 0.99 | adapter:cosmology.distance_modulus |  | +0 |
| `claude-medium@elastic` | PASS | 16.254 | 18 | 0.506 |  | 1.02 | 0.99 | adapter:cosmology.distance_modulus |  | -0.01401 |
| `claude-medium@capillary` | FAIL | 541.69 | 18 | 3.05e-104 |  | 5.49 | 0.64 | adapter:cosmology.distance_modulus |  | +525.4 |
| `claude-medium@capillary-simple` | FAIL | 541.69 | 18 | 3.05e-104 |  | 5.49 | 0.64 | adapter:cosmology.distance_modulus |  | +525.4 |
| `binyamin-at@areal` | FAIL | 45.414 | 18 | 0.000211 |  | 1.59 | 0.90 | direct |  | +29.15 |
| `binyamin-at@isotropic` | FAIL | 45.414 | 18 | 0.000211 |  | 1.59 | 0.90 | direct |  | +29.15 |
| `claude-medium@river` | PASS | 16.254 | 18 | 0.506 |  | 1.02 | 0.99 | adapter:cosmology.distance_modulus |  | -0.01401 |
| `wcdm` | PASS | 13.945 | 18 | 0.671 |  | 1.05 | 0.99 | adapter:cosmology.distance_modulus |  | -2.323 |
| `milne` | FAIL | 48.538 | 18 | 7.1e-05 |  | 1.64 | 0.90 | adapter:cosmology.distance_modulus |  | +32.27 |
| `eds` | FAIL | 941.95 | 18 | 2.32e-189 |  | 7.23 | 0.58 | adapter:cosmology.distance_modulus |  | +925.7 |
| `lookup` | PASS | 16.268 | 18 | 0.505 |  | 0.951 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 16.268 | 18 | 0.505 |  | 0.951 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 2.6153e+05 | 18 | 0 |  | 121 | 0.00 | direct |  | +2.615e+05 |

No prediction: `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `newton`, `mond@rar`, `mond@simple`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## cosmology/sn-pantheon-plus

Pantheon+ supernova Hubble diagram (1590 SNe Ia, 0.01 < z < 2.26).  Given the redshifts of 1590 Type Ia supernova light curves, how does their standardised apparent magnitude vary with redshift? Only the shape is asked: one additive constant (absolute magnitude plus Hubble constant) is free for every theory.

25 points; split: train; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 106; zero-prediction D = 98.9.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 42.502 | 25 | 0.00543 |  | 1.3 | 0.94 | adapter:cosmology.distance_modulus | cosmo_Omega_m, cosmo_H0 | +0 |
| `claude-medium@elastic` | PASS | 42.49 | 25 | 0.00545 |  | 1.3 | 0.94 | adapter:cosmology.distance_modulus | Omega_m, H0_rd_over_c | -0.01159 |
| `claude-medium@capillary` | FAIL | 406.5 | 25 | 1.87e-72 |  | 4.03 | 0.70 | adapter:cosmology.distance_modulus | Omega_b, H0_rd_over_c | +364 |
| `claude-medium@capillary-simple` | FAIL | 406.5 | 25 | 1.87e-72 |  | 4.03 | 0.70 | adapter:cosmology.distance_modulus | Omega_b, H0_rd_over_c | +364 |
| `binyamin-at@areal` | FAIL | 86.481 | 25 | 5.47e-09 |  | 1.86 | 0.86 | direct |  | +43.98 |
| `binyamin-at@isotropic` | FAIL | 86.481 | 25 | 5.47e-09 |  | 1.86 | 0.86 | direct |  | +43.98 |
| `claude-medium@river` | PASS | 42.49 | 25 | 0.00545 |  | 1.3 | 0.94 | adapter:cosmology.distance_modulus | Omega_m, H0_rd_over_c | -0.01159 |
| `wcdm` | PASS | 41.083 | 25 | 0.00548 |  | 1.28 | 0.95 | adapter:cosmology.distance_modulus | cosmo_Omega_m, cosmo_H0, cosmo_w | -1.418 |
| `milne` | FAIL | 89.95 | 25 | 1.47e-09 |  | 1.9 | 0.86 | adapter:cosmology.distance_modulus |  | +47.45 |
| `eds` | FAIL | 739.57 | 25 | 1.16e-140 |  | 5.44 | 0.63 | adapter:cosmology.distance_modulus |  | +697.1 |
| `lookup` | PASS | 42.502 | 25 | 0.0113 |  | 1.3 | 0.94 | direct |  | +0 |
| `lookup-smart` | PASS | 42.502 | 25 | 0.0113 |  | 1.3 | 0.94 | direct |  | +0 |
| `noise` | FAIL | 2.7836e+05 | 25 | 0 |  | 106 | 0.00 | direct |  | +2.783e+05 |

No prediction: `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `newton`, `mond@rar`, `mond@simple`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## cosmology/sn-union3

Union3 supernova compilation: 22 distance-modulus nodes (0.05 <= z <= 2.26).  How does the distance modulus of Type Ia supernovae vary with redshift at the 22 nodes to which the Union3 compilation (2087 SNe, UNITY1.5 hierarchical model) was compressed by its authors? Only the shape is asked (one free additive constant). Parameters are frozen from the train evals.

22 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 261; zero-prediction D = 52.6.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 26.657 | 22 | 0.183 |  | 1.11 | 0.97 | adapter:cosmology.distance_modulus |  | +0 |
| `claude-medium@elastic` | PASS | 26.645 | 22 | 0.183 |  | 1.11 | 0.97 | adapter:cosmology.distance_modulus |  | -0.0119 |
| `claude-medium@capillary` | FAIL | 249.75 | 22 | 4.61e-41 |  | 3.37 | 0.69 | adapter:cosmology.distance_modulus |  | +223.1 |
| `claude-medium@capillary-simple` | FAIL | 249.75 | 22 | 4.61e-41 |  | 3.37 | 0.69 | adapter:cosmology.distance_modulus |  | +223.1 |
| `binyamin-at@areal` | FAIL | 49.705 | 22 | 0.000401 |  | 1.5 | 0.90 | direct |  | +23.05 |
| `binyamin-at@isotropic` | FAIL | 49.705 | 22 | 0.000401 |  | 1.5 | 0.90 | direct |  | +23.05 |
| `claude-medium@river` | PASS | 26.645 | 22 | 0.183 |  | 1.11 | 0.97 | adapter:cosmology.distance_modulus |  | -0.0119 |
| `wcdm` | PASS | 23.596 | 22 | 0.313 |  | 1.05 | 0.99 | adapter:cosmology.distance_modulus |  | -3.061 |
| `milne` | PASS | 39.345 | 22 | 0.00892 |  | 1.34 | 0.93 | adapter:cosmology.distance_modulus |  | +12.69 |
| `eds` | FAIL | 295.52 | 22 | 2.59e-50 |  | 3.67 | 0.67 | adapter:cosmology.distance_modulus |  | +268.9 |
| `lookup` | PASS | 26.657 | 22 | 0.183 |  | 1.1 | 0.98 | direct |  | +0 |
| `lookup-smart` | PASS | 26.657 | 22 | 0.183 |  | 1.1 | 0.98 | direct |  | +0 |
| `noise` | FAIL | 1.4563e+06 | 22 | 0 |  | 257 | 0.00 | direct |  | +1.456e+06 |

No prediction: `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `newton`, `mond@rar`, `mond@simple`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## galaxies/gama-lensing-rar

Weak-lensing radial acceleration relation, GAMA isolated galaxies.  Around isolated galaxies, what apparent acceleration 4 G DeltaSigma does weak lensing measure at projected radii where the Newtonian acceleration of the galaxy's stars and cold gas is g_bar? Fifteen bins from g_bar = 1.4e-15 to 3.9e-12 m/s^2 (radii of about 30 kpc to 3 Mpc), with lenses selected as isolated using spectroscopic redshifts.

15 points; split: test; reference: mond@rar; passes at p >= 0.001; noise D (median over seeds) = 178; zero-prediction D = 2.64.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `claude-medium@capillary` | PASS | 17.463 | 15 | 0.292 |  | 1.08 | 0.92 | adapter:galaxies.lensing_acceleration_relation |  | +0 |
| `claude-medium@capillary-simple` | PASS | 17.52 | 15 | 0.289 |  | 1.08 | 0.92 | adapter:galaxies.lensing_acceleration_relation |  | +0.05692 |
| `claude-medium@river` | FAIL | 90.139 | 15 | 9.34e-13 |  | 2.45 | 0.08 | adapter:galaxies.lensing_acceleration_relation |  | +72.68 |
| `mond@rar` | PASS | 17.463 | 15 | 0.292 |  | 1.08 | 0.92 | adapter:galaxies.lensing_acceleration_relation |  | +0 |
| `mond@simple` | PASS | 17.52 | 15 | 0.289 |  | 1.08 | 0.92 | adapter:galaxies.lensing_acceleration_relation |  | +0.05692 |
| `noise` | FAIL | 1.0227e+07 | 15 | 0 |  | 826 | 0.00 | direct |  | +1.023e+07 |

No prediction: `standard`, `claude-medium@elastic`, `binyamin-at@areal`, `binyamin-at@isotropic`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`, `lookup`, `lookup-smart`.

## galaxies/kids-lensing-rar

Weak-lensing radial acceleration relation, KiDS-1000 isolated galaxies.  Around isolated galaxies, what apparent acceleration 4 G DeltaSigma does weak lensing measure at projected radii where the Newtonian acceleration of the galaxy's stars and cold gas is g_bar? Seven bins from g_bar = 1.3e-13 to 3.9e-12 m/s^2 (radii of about 30 to 300 kpc), one to three decades below the reach of rotation curves; about 260 000 lens galaxies.

7 points; split: test; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 10.1; zero-prediction D = 11.2.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `claude-medium@capillary` | FAIL | 29.402 | 7 | 0.000122 |  | 2.05 | 0.69 | adapter:galaxies.lensing_acceleration_relation |  |  |
| `claude-medium@capillary-simple` | FAIL | 29.677 | 7 | 0.000109 |  | 2.06 | 0.69 | adapter:galaxies.lensing_acceleration_relation |  |  |
| `claude-medium@river` | FAIL | 514.7 | 7 | 5.55e-107 |  | 8.57 | 0.07 | adapter:galaxies.lensing_acceleration_relation |  |  |
| `mond@rar` | FAIL | 29.402 | 7 | 0.000122 |  | 2.05 | 0.69 | adapter:galaxies.lensing_acceleration_relation |  |  |
| `mond@simple` | FAIL | 29.677 | 7 | 0.000109 |  | 2.06 | 0.69 | adapter:galaxies.lensing_acceleration_relation |  |  |
| `noise` | FAIL | 1141.1 | 7 | 3.86e-242 |  | 12.8 | 0.00 | direct |  |  |

No prediction: `standard`, `claude-medium@elastic`, `binyamin-at@areal`, `binyamin-at@isotropic`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`, `lookup`, `lookup-smart`.

## galaxies/sparc-btfr

Baryonic Tully-Fisher relation of SPARC galaxies (test half).  What is the circular velocity at the outermost measured radius of a nearby disc galaxy of given baryonic mass, where measured rotation curves are flat? One point per galaxy: the flat velocity against the baryonic mass (and the Newtonian baryonic acceleration at that radius), for the SPARC galaxies not used by sparc-rar.

61 points; split: test; reference: mond@rar; passes at p >= 0.001; noise D (median over seeds) = 16.9; zero-prediction D = None.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `claude-medium@capillary` | PASS | 57.151 | 61 | 0.616 |  | 0.98 | 1.00 | adapter:galaxies.outer_circular_velocity |  | +0 |
| `claude-medium@capillary-simple` | PASS | 56.491 | 61 | 0.64 |  | 0.974 | 1.00 | adapter:galaxies.outer_circular_velocity |  | -0.66 |
| `binyamin-at@areal` | PASS | 55.506 | 61 | 0.674 |  | 0.954 | 1.00 | direct |  | -1.645 |
| `binyamin-at@isotropic` | PASS | 55.506 | 61 | 0.674 |  | 0.954 | 1.00 | direct |  | -1.645 |
| `claude-medium@river` | FAIL | 1383.3 | 61 | 5.47e-249 |  | 4.76 | 0.45 | adapter:galaxies.outer_circular_velocity |  | +1326 |
| `newton` | FAIL | 1383.3 | 61 | 5.47e-249 |  | 4.76 | 0.45 | direct |  | +1326 |
| `mond@rar` | PASS | 57.151 | 61 | 0.616 |  | 0.98 | 1.00 | adapter:galaxies.outer_circular_velocity |  | +0 |
| `mond@simple` | PASS | 56.491 | 61 | 0.64 |  | 0.974 | 1.00 | adapter:galaxies.outer_circular_velocity |  | -0.66 |
| `noise` | FAIL | 14373 | 61 | 0 |  | 15.3 | 0.03 | direct |  | +1.432e+04 |

No prediction: `standard`, `claude-medium@elastic`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `milne`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`, `lookup`, `lookup-smart`.

## galaxies/sparc-rar

Radial acceleration relation of SPARC disc galaxies (train half, binned).  In nearby rotating disc galaxies, what is the centripetal acceleration v^2/r at places where the Newtonian acceleration of the observed stars and gas is g_bar? Fourteen bins between g_bar = 2e-12 and 1.2e-9 m/s^2, from 1356 rotation-curve points in 78 galaxies (every second SPARC galaxy; the other half is kept for the test evals).

14 points; split: train; reference: mond@rar; passes at p >= 0.001; noise D (median over seeds) = 23.1; zero-prediction D = None.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `claude-medium@capillary` | PASS | 13.613 | 14 | 0.402 |  | 0.986 | 1.00 | direct | a0 | +0 |
| `claude-medium@capillary-simple` | PASS | 12.463 | 14 | 0.49 |  | 0.944 | 1.00 | direct | a0 | -1.149 |
| `claude-medium@river` | FAIL | 1329.3 | 14 | 2.67e-275 |  | 9.74 | 0.27 | direct |  | +1316 |
| `newton` | FAIL | 1329.3 | 14 | 2.67e-275 |  | 9.74 | 0.27 | direct |  | +1316 |
| `mond@rar` | PASS | 13.613 | 14 | 0.402 |  | 0.986 | 1.00 | direct | a0 | +0 |
| `mond@simple` | PASS | 12.463 | 14 | 0.49 |  | 0.944 | 1.00 | direct | a0 | -1.149 |
| `noise` | FAIL | 12406 | 14 | 0 |  | 29.8 | 0.00 | direct |  | +1.239e+04 |

No prediction: `standard`, `claude-medium@elastic`, `binyamin-at@areal`, `binyamin-at@isotropic`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `milne`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`, `lookup`, `lookup-smart`.

## galaxies/sparc-rotation-curves

SPARC rotation curves, point by point (test half).  Given the Newtonian accelerations of the observed gas, stellar disc and bulge of a nearby disc galaxy at each measured radius, what is the circular velocity there? 1299 points in 67 galaxies (the SPARC galaxies not used by sparc-rar), with distance, inclination, stellar mass-to-light ratios and gas calibration of each galaxy profiled within their stated uncertainties, and a 3 per cent velocity error floor (the level at which a smooth, theory-free curve through each galaxy's points is consistent with them).

1299 points; split: test; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 37.8; zero-prediction D = 23.1.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | FAIL | 1379.6 | 1299 | 1.27e-05 |  | 1.03 | 0.99 | direct |  +134 per-object |  |
| `claude-medium@capillary` | FAIL | 2859 | 1299 | 7.74e-119 |  | 1.48 | 0.87 | adapter:galaxies.rotation_curve |  |  |
| `claude-medium@capillary-simple` | FAIL | 3138.5 | 1299 | 2.68e-153 |  | 1.55 | 0.86 | adapter:galaxies.rotation_curve |  |  |
| `binyamin-at@areal` | FAIL | 11663 | 1299 | 0 |  | 3 | 0.65 | direct |  |  |
| `binyamin-at@isotropic` | FAIL | 11663 | 1299 | 0 |  | 3 | 0.65 | direct |  |  |
| `claude-medium@river` | FAIL | 35557 | 1299 | 0 |  | 5.23 | 0.47 | adapter:galaxies.rotation_curve |  |  |
| `newton` | FAIL | 35557 | 1299 | 0 |  | 5.23 | 0.47 | direct |  |  |
| `mond@rar` | FAIL | 2859 | 1299 | 7.74e-119 |  | 1.48 | 0.87 | adapter:galaxies.rotation_curve |  |  |
| `mond@simple` | FAIL | 3138.5 | 1299 | 2.68e-153 |  | 1.55 | 0.86 | adapter:galaxies.rotation_curve |  |  |
| `noise` | FAIL | 1.6908e+06 | 1299 | 0 |  | 36.1 | 0.00 | direct |  |  |

No prediction: `claude-medium@elastic`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `milne`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`, `lookup`, `lookup-smart`.

## lab/aging-glycerol-176k-184k

Aging of glycerol after 4 K and 8 K jumps to 176 K and 184 K (test).  Same question as aging-glycerol-180k at two other temperatures and for larger steps: given the relaxation after a 4 K jump to 176 K (to 184 K), when does the 8 K jump to the same temperature cross the same levels? Every theory parameter is frozen at its value fitted at 180 K.

30 points; split: test; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 1.01e+03; zero-prediction D = None.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | FAIL | 1058.9 | 30 | 1.81e-203 |  | 5.94 | 0.74 | direct |  |  |
| `newton` | FAIL | 52672 | 30 | 0 |  | 41.9 | 0.46 | direct |  |  |
| `lookup` | FAIL | 1058.9 | 30 | 1.81e-203 |  | 5.94 | 0.74 | direct |  |  |
| `lookup-smart` | FAIL | 1058.9 | 30 | 1.81e-203 |  | 5.94 | 0.74 | direct |  |  |
| `noise` | FAIL | 3.0779e+07 | 30 | 0 |  | 1.01e+03 | 0.00 | direct |  |  |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## lab/aging-glycerol-180k

Aging of glycerol after temperature jumps to 180 K (train).  Glycerol just below its glass transition is stepped to 180 K from 178 K, from 176 K and from 184 K, and its dielectric loss is followed to equilibrium. Given the relaxation curve of the 2 K jump, when do the two 4 K jumps (one up, one down) cross the same levels? Theories may fit a declared material constant here; it is frozen for aging-glycerol-176k-184k.

30 points; split: train; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 466; zero-prediction D = None.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | FAIL | 494.98 | 30 | 3.09e-86 |  | 4.06 | 0.77 | direct | aging_X_const |  |
| `newton` | FAIL | 23245 | 30 | 0 |  | 27.8 | 0.46 | direct |  |  |
| `lookup` | FAIL | 494.98 | 30 | 1.29e-85 |  | 4.06 | 0.77 | direct |  |  |
| `lookup-smart` | FAIL | 494.98 | 30 | 1.29e-85 |  | 4.06 | 0.77 | direct |  |  |
| `noise` | FAIL | 4.2334e+06 | 30 | 0 |  | 376 | 0.03 | direct |  |  |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## lab/dielectric-viscosity-coupling

Dielectric loss peak against viscosity in two supercooled liquids.  The dielectric loss peak of a molecular liquid sits at a known frequency at one temperature, where its shear viscosity is also known. When the liquid is cooled or heated and its viscosity changes by up to eight decades, where does the dielectric loss peak go? (DC704 at 214-230 K and 5PPE at 245-280 K.)

22 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 136; zero-prediction D = None.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 23.136 | 22 | 0.282 |  | 1.03 | 0.99 | direct |  | +0 |
| `lookup` | PASS | 23.136 | 22 | 0.282 |  | 1.03 | 0.99 | direct |  | +0 |
| `lookup-smart` | PASS | 23.136 | 22 | 0.282 |  | 1.03 | 0.99 | direct |  | -3.553e-15 |
| `noise` | FAIL | 3.0283e+05 | 22 | 0 |  | 117 | 0.03 | direct |  | +3.028e+05 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## lab/shear-spectrum-5ppe

Shear-modulus spectrum of a supercooled liquid (5PPE, test).  Same question as shear-spectrum-dc704, for a chemically different liquid (5-polyphenyl-4-ether, 245-260 K), with every theory parameter frozen at the value fitted on DC704. It asks whether the shape of the structural relaxation is a property of viscous liquids in general.

453 points; split: test; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 117; zero-prediction D = None.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | FAIL | 1392.8 | 453 | 6.43e-54 |  | 1.75 | 0.88 | direct |  |  |
| `newton` | FAIL | 1.4107e+05 | 453 | 0 |  | 17.6 | 0.40 | direct |  |  |
| `lookup` | FAIL | 1392.8 | 453 | 3.32e-96 |  | 1.75 | 0.88 | direct |  |  |
| `lookup-smart` | FAIL | 1392.8 | 453 | 3.32e-96 |  | 1.75 | 0.88 | direct |  |  |
| `noise` | FAIL | 6.3098e+06 | 453 | 0 |  | 118 | 0.00 | direct |  |  |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## lab/shear-spectrum-dc704

Shear-modulus spectrum of a supercooled liquid (DC704, train).  A molecular liquid close to its glass transition has a measured steady shear viscosity and a measured loss-peak frequency. What are its storage and loss shear moduli across seven decades of frequency? (Tetramethyl-tetraphenyl- trisiloxane, 210-226 K; theories may fit declared shape parameters here and are tested on another liquid in shear-spectrum-5ppe.)

586 points; split: train; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 117; zero-prediction D = None.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 244.28 | 586 | 1 |  | 0.646 | 1.00 | direct | shear_alpha_q, shear_alpha_exponent | +0 |
| `newton` | FAIL | 2.0721e+05 | 586 | 0 |  | 18.8 | 0.38 | direct |  | +2.07e+05 |
| `lookup` | PASS | 244.28 | 586 | 1 |  | 0.646 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 244.28 | 586 | 1 |  | 0.646 | 1.00 | direct |  | +8.527e-14 |
| `noise` | FAIL | 8.0784e+06 | 586 | 0 |  | 117 | 0.00 | direct |  | +8.078e+06 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/alpha-conjugate-binding

Binding energies of the alpha-conjugate nuclei 4He to 40Ca.  What are the total binding energies of the nuclei with N = Z = 2k, from 4He to 40Ca, to 3 MeV? Parameters may be fitted on 4He, 8Be, 12C and 16O; the score is on 20Ne to 40Ca.

10 points; split: test; reference: hafstad-teller; passes at p >= 0.001; noise D (median over seeds) = 278; zero-prediction D = 69.5.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 7.5243 | 6 | 0.275 |  | 1.13 | 0.97 | direct |  | +0.4089 |
| `bethe-weizsacker` | PASS | 0.94768 | 6 | 0.988 |  | 0.412 | 1.00 | direct |  | -6.168 |
| `binyamin-at-tabulated@headline` | FAIL | 120.79 | 6 | 1.11e-23 |  | 4.49 | 0.65 | direct |  | +113.7 |
| `binyamin-at-tabulated@locv4` | FAIL | 165.14 | 6 | 4.82e-33 |  | 5.25 | 0.61 | direct |  | +158 |
| `binyamin-at-tabulated@c3` | FAIL | 228.99 | 6 | 1.26e-46 |  | 6.18 | 0.57 | direct |  | +221.9 |
| `hafstad-teller` | PASS | 7.1155 | 6 | 0.31 |  | 1.09 | 0.98 | direct | B_alpha, bond_energy | +0 |
| `lookup` | PASS | 7.5243 | 6 | 0.275 |  | 1.12 | 0.97 | direct |  | +0.4089 |
| `lookup-smart` | PASS | 7.5243 | 6 | 0.275 |  | 1.12 | 0.97 | direct |  | +0.4089 |
| `noise` | FAIL | 34814 | 6 | 0 |  | 76.2 | 0.00 | direct |  | +3.481e+04 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `dirac`, `bohr`, `regge-pole`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/alpha-conjugate-charge-radius

Charge radii of the alpha-conjugate nuclei 4He to 40Ca.  What are the rms charge radii of the nuclei with N = Z = 2k from 4He to 40Ca (8Be, which is unbound, has none), to 0.1 fm?

9 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 193; zero-prediction D = 29.5.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 15.285 | 9 | 0.0834 |  | 1.32 | 0.92 | direct |  | +0 |
| `bethe-weizsacker` | FAIL | 62.143 | 9 | 7.53e-10 |  | 2.63 | 0.71 | direct |  | +46.86 |
| `binyamin-at-tabulated@headline` | PASS | 6.1197 | 9 | 0.728 |  | 0.825 | 1.00 | direct |  | -9.165 |
| `binyamin-at-tabulated@locv4` | PASS | 6.2 | 9 | 0.72 |  | 0.83 | 1.00 | direct |  | -9.085 |
| `binyamin-at-tabulated@c3` | PASS | 6.2 | 9 | 0.72 |  | 0.83 | 1.00 | direct |  | -9.085 |
| `lookup` | PASS | 15.285 | 9 | 0.0834 |  | 1.3 | 0.92 | direct |  | +0 |
| `lookup-smart` | PASS | 15.285 | 9 | 0.0834 |  | 1.3 | 0.92 | direct |  | +1.776e-15 |
| `noise` | FAIL | 1.2592e+05 | 9 | 0 |  | 118 | 0.00 | direct |  | +1.259e+05 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/charge-radius-extrapolation

Nuclear charge radii: extrapolation from A < 150 to A >= 200.  With parameters frozen on nuclides lighter than A = 150, what are the rms charge radii of the measured nuclides with A >= 200, to 0.1 fm?

124 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 235; zero-prediction D = 54.3.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 23.847 | 124 | 1 |  | 0.455 | 1.00 | direct |  | +0 |
| `bethe-weizsacker` | FAIL | 182.49 | 124 | 0.000496 |  | 1.22 | 0.95 | direct |  | +158.6 |
| `lookup` | PASS | 23.847 | 124 | 1 |  | 0.439 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 23.847 | 124 | 1 |  | 0.439 | 1.00 | direct |  | -4.619e-14 |
| `noise` | FAIL | 5.1918e+06 | 124 | 0 |  | 205 | 0.00 | direct |  | +5.192e+06 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/charge-radius-holdout

Nuclear charge radii, A < 150: held-out half, 0.1 fm.  With parameters frozen on the training half, what are the rms charge radii of the other half of the nuclides with Z, N >= 8 and A < 150, to 0.1 fm (two to three per cent)?

262 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 248; zero-prediction D = 43.3.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 87.554 | 262 | 1 |  | 0.584 | 1.00 | direct |  | +0 |
| `bethe-weizsacker` | PASS | 267.75 | 262 | 0.39 |  | 1.01 | 1.00 | direct |  | +180.2 |
| `lookup` | PASS | 87.554 | 262 | 1 |  | 0.578 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 87.554 | 262 | 1 |  | 0.578 | 1.00 | direct |  | -2.842e-14 |
| `noise` | FAIL | 1.5934e+07 | 262 | 0 |  | 247 | 0.00 | direct |  | +1.593e+07 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/charge-radius-holdout-fine

Nuclear charge radii, A < 150: held-out half, 0.02 fm.  The same held-out nuclides as charge-radius-holdout, asked to 0.02 fm: the level at which shell effects, deformation and odd-even staggering show.

262 points; split: test; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 1.19e+03; zero-prediction D = 204.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | FAIL | 1905.8 | 262 | 1.09e-188 |  | 2.73 | 0.81 | direct |  |  |
| `bethe-weizsacker` | FAIL | 5751.5 | 262 | 0 |  | 4.7 | 0.71 | direct |  |  |
| `lookup` | FAIL | 1905.8 | 262 | 4.8e-247 |  | 2.7 | 0.81 | direct |  |  |
| `lookup-smart` | FAIL | 1905.8 | 262 | 4.8e-247 |  | 2.7 | 0.81 | direct |  |  |
| `noise` | FAIL | 3.6864e+08 | 262 | 0 |  | 1.19e+03 | 0.00 | direct |  |  |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/charge-radius-train

Nuclear charge radii, A < 150: training half.  Given only the proton and neutron numbers, what is the rms charge radius of each nuclide with Z, N >= 8 and A < 150? This half of the nuclides (chosen by a hash) is the one theories may fit their declared parameters on; uncertainty floor 0.1 fm.

233 points; split: train; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 262; zero-prediction D = 43.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 75.883 | 233 | 1 |  | 0.571 | 1.00 | direct | nuc_r0, nuc_diffuseness, nuc_a_volume, nuc_a_surface, nuc_a_symmetry, nuc_a_pairing, nuc_shell_1, nuc_shell_2 | +0 |
| `bethe-weizsacker` | PASS | 247.71 | 233 | 0.228 |  | 1.03 | 0.99 | direct | r0 | +171.8 |
| `lookup` | PASS | 75.883 | 233 | 1 |  | 0.571 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 75.883 | 233 | 1 |  | 0.571 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.7457e+07 | 233 | 0 |  | 274 | 0.00 | direct |  | +1.746e+07 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/few-nucleon-binding

Binding energies of the few-nucleon systems 2H, 3H, 3He, 4He.  What are the binding energies of the deuteron, triton, helion and alpha particle, to 0.5 MeV?

4 points; split: test; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 183; zero-prediction D = 30.6.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | FAIL | 768.63 | 4 | 2.07e-119 |  | 13.9 | 0.23 | direct |  |  |
| `bethe-weizsacker` | FAIL | 303.45 | 4 | 2.68e-38 |  | 8.8 | 0.36 | direct |  |  |
| `binyamin-at-tabulated@headline` | PASS | 1.0971 | 4 | 0.895 |  | 0.524 | 1.00 | direct |  |  |
| `binyamin-at-tabulated@locv4` | PASS | 1.0971 | 4 | 0.895 |  | 0.524 | 1.00 | direct |  |  |
| `binyamin-at-tabulated@c3` | PASS | 1.0971 | 4 | 0.895 |  | 0.524 | 1.00 | direct |  |  |
| `lookup` | FAIL | 768.63 | 4 | 4.78e-165 |  | 13.9 | 0.23 | direct |  |  |
| `lookup-smart` | FAIL | 768.63 | 4 | 4.78e-165 |  | 13.9 | 0.23 | direct |  |  |
| `noise` | FAIL | 53127 | 4 | 0 |  | 115 | 0.00 | direct |  |  |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/few-nucleon-charge-radius

Charge radii of the few-nucleon systems 2H, 3H, 3He, 4He.  What are the rms charge radii of the deuteron, triton, helion and alpha particle, to 0.02 fm?

4 points; split: test; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 491; zero-prediction D = 83.3.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | FAIL | 562.86 | 4 | 1.16e-113 |  | 12 | 0.44 | direct |  |  |
| `bethe-weizsacker` | FAIL | 2811.4 | 4 | 0 |  | 26.5 | 0.26 | direct |  |  |
| `binyamin-at-tabulated@headline` | PASS | 15.735 | 4 | 0.0034 |  | 1.98 | 0.85 | direct |  |  |
| `binyamin-at-tabulated@locv4` | PASS | 15.735 | 4 | 0.0034 |  | 1.98 | 0.85 | direct |  |  |
| `binyamin-at-tabulated@c3` | PASS | 15.735 | 4 | 0.0034 |  | 1.98 | 0.85 | direct |  |  |
| `lookup` | FAIL | 562.86 | 4 | 1.69e-120 |  | 11.9 | 0.44 | direct |  |  |
| `lookup-smart` | FAIL | 562.86 | 4 | 1.69e-120 |  | 11.9 | 0.44 | direct |  |  |
| `noise` | FAIL | 3.1435e+05 | 4 | 0 |  | 280 | 0.00 | direct |  |  |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/first-2plus-energy

Energy of the first 2+ state of even-even nuclei.  Given only the proton and neutron numbers, what is the excitation energy of the first 2+ state of each even-even nuclide with Z, N >= 8, to 0.1 dex (a factor 1.26)? Parameters may be fitted on one half of the nuclides (chosen by a hash); the score is on the other half.

619 points; split: test; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 10.7; zero-prediction D = None.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | FAIL | 20329 | 316 | 0 |  | 8.02 | 0.12 | direct |  |  |
| `lookup` | FAIL | 20329 | 316 | 0 |  | 8.02 | 0.12 | direct |  |  |
| `lookup-smart` | FAIL | 20329 | 316 | 0 |  | 8.02 | 0.12 | direct |  |  |
| `noise` | FAIL | 33837 | 316 | 0 |  | 10.3 | 0.02 | direct |  |  |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/light-nuclei-binding

Binding energies of the light nuclei 6He to 23N (A >= 5, Z <= 7).  What are the total binding energies of the particle-stable nuclides with five or more nucleons and at most seven protons (6He to 23N), to 0.5 MeV? A theory may answer for some of them only.

47 points; split: test; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 2.6e+03; zero-prediction D = 179.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | FAIL | 12878 | 47 | 0 |  | 16.6 | 0.46 | direct |  |  |
| `bethe-weizsacker` | FAIL | 2822.9 | 47 | 8.19e-285 |  | 7.8 | 0.60 | direct |  |  |
| `binyamin-at-tabulated@headline` | FAIL (21% of points) | 47.719 | 10 | 6.98e-07 |  | 2.18 | 0.18 | direct |  |  |
| `binyamin-at-tabulated@locv4` | FAIL (21% of points) | 47.719 | 10 | 6.98e-07 |  | 2.18 | 0.18 | direct |  |  |
| `binyamin-at-tabulated@c3` | FAIL (21% of points) | 47.719 | 10 | 6.98e-07 |  | 2.18 | 0.18 | direct |  |  |
| `lookup` | FAIL | 12878 | 47 | 0 |  | 16.6 | 0.46 | direct |  |  |
| `lookup-smart` | FAIL | 12878 | 47 | 0 |  | 16.6 | 0.46 | direct |  |  |
| `noise` | FAIL | 4.9974e+08 | 47 | 0 |  | 3.26e+03 | 0.00 | direct |  |  |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/light-nuclei-charge-radius

Charge radii of the light nuclei 6He to 15N (A >= 5, Z <= 7).  What are the rms charge radii of the particle-stable nuclides with five or more nucleons and at most seven protons for which a radius has been measured (6He to 15N), to 0.02 fm? A theory may answer for some of them only.

18 points; split: test; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 884; zero-prediction D = 89.2.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | FAIL | 667.43 | 18 | 8.29e-119 |  | 6.16 | 0.60 | direct |  |  |
| `bethe-weizsacker` | FAIL | 3479.5 | 18 | 0 |  | 13.9 | 0.41 | direct |  |  |
| `binyamin-at-tabulated@headline` | FAIL (56% of points) | 59.322 | 10 | 4.87e-09 |  | 2.44 | 0.45 | direct |  |  |
| `binyamin-at-tabulated@locv4` | FAIL (56% of points) | 59.322 | 10 | 4.87e-09 |  | 2.44 | 0.45 | direct |  |  |
| `binyamin-at-tabulated@c3` | FAIL (56% of points) | 59.322 | 10 | 4.87e-09 |  | 2.44 | 0.45 | direct |  |  |
| `lookup` | FAIL | 667.43 | 18 | 4.59e-130 |  | 6.09 | 0.60 | direct |  |  |
| `lookup-smart` | FAIL | 667.43 | 18 | 4.59e-130 |  | 6.09 | 0.60 | direct |  |  |
| `noise` | FAIL | 1.3317e+07 | 18 | 0 |  | 860 | 0.00 | direct |  |  |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/np-total-cross-section

Neutron-proton total cross section, 1 to 30 MeV.  What is the total cross section for neutrons of laboratory kinetic energy 11 to 30 MeV on free protons, to one per cent? Parameters may be fitted on 1 to 10 MeV. The values are those of the Nijmegen partial-wave analysis of the world neutron-proton scattering data (PWA93), not raw measurements.

30 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 3.86e+03; zero-prediction D = 99.2.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 5.0529 | 20 | 1 |  | 0.503 | 1.00 | direct | np_a_triplet, np_r_triplet, np_a_singlet, np_r_singlet | +0 |
| `lookup` | PASS | 5.0529 | 20 | 1 |  | 0.503 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 5.0529 | 20 | 1 |  | 0.503 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 5.7974e+08 | 20 | 0 |  | 5.38e+03 | 0.00 | direct |  | +5.797e+08 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/nuclear-binding-extrapolation

Nuclear binding energies: extrapolation from A < 150 to A >= 200.  With parameters frozen on nuclides lighter than A = 150, what are the total binding energies of the measured nuclides with A >= 200, to 3 MeV (0.2 per cent)?

468 points; split: test; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 562; zero-prediction D = 575.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | FAIL | 1248.4 | 468 | 2.72e-72 |  | 1.74 | 0.91 | direct |  |  |
| `bethe-weizsacker` | FAIL | 21538 | 468 | 0 |  | 6.8 | 0.70 | direct |  |  |
| `lookup` | FAIL | 1248.4 | 468 | 2.72e-72 |  | 1.63 | 0.92 | direct |  |  |
| `lookup-smart` | FAIL | 1248.4 | 468 | 2.72e-72 |  | 1.63 | 0.92 | direct |  |  |
| `noise` | FAIL | 1.4708e+08 | 468 | 0 |  | 561 | 0.00 | direct |  |  |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/nuclear-binding-holdout

Nuclear binding energies, A < 150: held-out half, 3 MeV.  With parameters frozen on the training half, what are the total binding energies of the other half of the nuclides with Z, N >= 8 and A < 150, to 3 MeV (the accuracy of a liquid-drop description)?

710 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 425; zero-prediction D = 275.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 350.1 | 710 | 1 |  | 0.709 | 1.00 | direct |  | +0 |
| `bethe-weizsacker` | PASS | 496.06 | 710 | 1 |  | 0.84 | 1.00 | direct |  | +146 |
| `lookup` | PASS | 350.1 | 710 | 1 |  | 0.702 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 350.1 | 710 | 1 |  | 0.702 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.3709e+08 | 710 | 0 |  | 439 | 0.00 | direct |  | +1.371e+08 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/nuclear-binding-holdout-fine

Nuclear binding energies, A < 150: held-out half, 0.5 MeV.  The same held-out nuclides as nuclear-binding-holdout, asked to 0.5 MeV: the accuracy of the best global mass models, where shell structure, deformation and pairing must all be right.

710 points; split: test; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 2.53e+03; zero-prediction D = 1.64e+03.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | FAIL | 11627 | 710 | 0 |  | 4.09 | 0.81 | direct |  |  |
| `bethe-weizsacker` | FAIL | 17438 | 710 | 0 |  | 4.98 | 0.78 | direct |  |  |
| `lookup` | FAIL | 11627 | 710 | 0 |  | 4.05 | 0.81 | direct |  |  |
| `lookup-smart` | FAIL | 11627 | 710 | 0 |  | 4.05 | 0.81 | direct |  |  |
| `noise` | FAIL | 4.8516e+09 | 710 | 0 |  | 2.61e+03 | 0.00 | direct |  |  |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## nuclear/nuclear-binding-train

Nuclear binding energies, A < 150: training half.  Given only the proton and neutron numbers, what is the total binding energy of each nuclide with Z, N >= 8 and A < 150? This half of the nuclides (chosen by a hash) is the one theories may fit their declared parameters on; uncertainty floor 3 MeV.

663 points; split: train; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 410; zero-prediction D = 275.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 310.48 | 663 | 1 |  | 0.684 | 1.00 | direct | nuc_r0, nuc_diffuseness, nuc_a_volume, nuc_a_surface, nuc_a_symmetry, nuc_a_pairing, nuc_shell_1, nuc_shell_2 | +0 |
| `bethe-weizsacker` | PASS | 521.5 | 663 | 1 |  | 0.887 | 1.00 | direct | a_volume, a_surface, a_coulomb, a_symmetry, a_pairing | +211 |
| `lookup` | PASS | 310.48 | 663 | 1 |  | 0.684 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 310.48 | 663 | 1 |  | 0.684 | 1.00 | direct |  | -1.705e-13 |
| `noise` | FAIL | 1.2605e+08 | 663 | 0 |  | 436 | 0.00 | direct |  | +1.26e+08 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## particle/alphas-aleph-lep

Strong coupling at 91-206 GeV (ALEPH event shapes).  How strong is the strong interaction at 91 to 206 GeV? Eight values of alpha_s from hadronic event shapes in e+e- annihilation at LEP: a different process, an order of magnitude below the LHC scales where the coupling normalisation is trained.

8 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 629; zero-prediction D = 10.5.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 5.8935 | 8 | 0.659 |  | 1.01 | 0.99 | direct |  | +0 |
| `binyamin-at@areal` | FAIL | 874.96 | 8 | 1.42e-183 |  | 10.5 | 0.00 | direct |  | +869.1 |
| `binyamin-at@isotropic` | FAIL | 874.96 | 8 | 1.42e-183 |  | 10.5 | 0.00 | direct |  | +869.1 |
| `lookup` | PASS | 5.8935 | 8 | 0.659 |  | 0.858 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 5.8935 | 8 | 0.659 |  | 0.858 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 4.2925e+06 | 8 | 0 |  | 733 | 0.00 | direct |  | +4.293e+06 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## particle/alphas-atlas-teec-13tev

Strong coupling at 0.65-2.1 TeV (ATLAS TEEC, 13 TeV).  How strong is the strong interaction at momentum transfers between 0.65 and 2.1 TeV? Ten values of alpha_s(Q) extracted from transverse energy-energy correlations in multijet events. Train: a theory with a free coupling normalisation fixes it here.

10 points; split: train; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 2.02e+03; zero-prediction D = 16.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 7.4811 | 10 | 0.587 |  | 0.865 | 1.00 | direct | alpha_s_MZ | +0 |
| `binyamin-at@areal` | FAIL | 2553.6 | 10 | 0 |  | 16 | 0.00 | direct |  | +2546 |
| `binyamin-at@isotropic` | FAIL | 2553.6 | 10 | 0 |  | 16 | 0.00 | direct |  | +2546 |
| `lookup` | PASS | 7.4811 | 10 | 0.679 |  | 0.865 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 7.4811 | 10 | 0.679 |  | 0.865 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.2874e+08 | 10 | 0 |  | 3.59e+03 | 0.00 | direct |  | +1.287e+08 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## particle/alphas-atlas-teec-8tev

Strong coupling at 0.41-0.81 TeV (ATLAS TEEC, 8 TeV).  How strong is the strong interaction at momentum transfers between 0.41 and 0.81 TeV? Six values of alpha_s(Q) from transverse energy-energy correlations at 8 TeV, an analysis independent of the 13 TeV one (different data, next-to-leading-order theory).

6 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 1.61e+03; zero-prediction D = 9.08.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 1.2533 | 6 | 0.974 |  | 0.6 | 1.00 | direct |  | +0 |
| `binyamin-at@areal` | FAIL | 494.63 | 6 | 1.21e-103 |  | 9.08 | 0.00 | direct |  | +493.4 |
| `binyamin-at@isotropic` | FAIL | 494.63 | 6 | 1.21e-103 |  | 9.08 | 0.00 | direct |  | +493.4 |
| `lookup` | PASS | 1.2533 | 6 | 0.974 |  | 0.457 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 1.2533 | 6 | 0.974 |  | 0.457 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 6.1684e+07 | 6 | 0 |  | 3.21e+03 | 0.00 | direct |  | +6.168e+07 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## particle/charged-pion-mass

Mass of the charged pion.  What is the rest mass of the charged pion, the lightest hadron, in terms of measured constants? One number, known to 1.3 parts per million.

1 points; split: test; reference: none (open problem); passes at p >= 0.001; noise D (median over seeds) = 7.66e+05; zero-prediction D = 7.67e+05.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `binyamin-at@areal` | FAIL | 6.9582e+06 | 1 | 0 |  | 2.64e+03 | 0.42 | direct |  |  |
| `binyamin-at@isotropic` | FAIL | 6.9582e+06 | 1 | 0 |  | 2.64e+03 | 0.42 | direct |  |  |
| `noise` | FAIL | 4.4403e+15 | 1 | 0 |  | 6.66e+07 | 0.00 | direct |  |  |

No prediction: `standard`, `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`, `lookup`, `lookup-smart`.

## particle/higgs-mass

Mass of the Higgs boson.  What is the mass of the scalar boson discovered at the LHC in 2012, given the Fermi constant? Three independent measurements (ATLAS Run 2, CMS Run 2, the ATLAS+CMS Run 1 combination). Train: in the Standard Model this mass is a free parameter, so the reference theory fits it here and the eval then only checks that the three measurements agree; a theory that predicts the mass is tested outright.

3 points; split: train; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 1.59e+03; zero-prediction D = 854.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 3.6823 | 3 | 0.159 |  | 1.11 | 0.98 | direct | m_H | +0 |
| `binyamin-at@areal` | FAIL | 612.86 | 3 | 1.64e-132 |  | 14.3 | 0.61 | direct |  | +609.2 |
| `binyamin-at@isotropic` | FAIL | 612.86 | 3 | 1.64e-132 |  | 14.3 | 0.61 | direct |  | +609.2 |
| `lookup` | PASS | 3.6823 | 3 | 0.298 |  | 1.11 | 0.98 | direct |  | +0 |
| `lookup-smart` | PASS | 3.6823 | 3 | 0.298 |  | 1.11 | 0.98 | direct |  | +0 |
| `noise` | FAIL | 8.7956e+06 | 3 | 0 |  | 1.71e+03 | 0.00 | direct |  | +8.796e+06 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## particle/r-ratio-continuum

e+e- annihilation into hadrons between the resonances (R ratio).  How large is the inclusive cross-section for e+ e- -> hadrons, in units of the point-like muon-pair cross-section, at 175 energies in three windows away from resonances: 2-3 GeV, 5-9.3 GeV and 12-65 GeV? The level of each plateau counts the charged constituents that can be pair-produced; the rise above 40 GeV is the onset of Z exchange.

175 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 139; zero-prediction D = 12.9.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 130.13 | 175 | 0.995 |  | 0.864 | 1.00 | direct |  | +0 |
| `parton-model@colour` | FAIL | 577.51 | 175 | 1.7e-44 |  | 1.82 | 0.77 | direct |  | +447.4 |
| `parton-model@colourless` | FAIL | 14538 | 175 | 0 |  | 9.11 | 0.14 | direct |  | +1.441e+04 |
| `lookup` | PASS | 130.13 | 175 | 0.995 |  | 0.862 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 130.13 | 175 | 0.995 |  | 0.862 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 3.1713e+06 | 175 | 0 |  | 135 | 0.00 | direct |  | +3.171e+06 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`.

## particle/sigma-tot-pbarp-colliders

pbar p total cross-section at the SppS and the Tevatron.  How large is the antiproton-proton total cross-section at 0.54, 0.9 and 1.8 TeV? Nine collider measurements, a factor 9 to 29 in energy above the data on which parameters may be fitted.

9 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 94.8; zero-prediction D = 35.2.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 10.621 | 9 | 0.303 |  | 1.27 | 0.93 | direct |  | +0 |
| `regge-pole` | FAIL | 109.11 | 9 | 1.51e-09 |  | 3.5 | 0.65 | direct |  | +98.49 |
| `lookup` | PASS | 10.621 | 9 | 0.303 |  | 1.09 | 0.98 | direct |  | +0 |
| `lookup-smart` | PASS | 10.621 | 9 | 0.303 |  | 1.09 | 0.98 | direct |  | +0 |
| `noise` | FAIL | 65713 | 9 | 0 |  | 85.4 | 0.00 | direct |  | +6.57e+04 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## particle/sigma-tot-pp-lhc

p p total cross-section at the LHC.  How large is the proton-proton total cross-section at 2.76, 7, 8 and 13 TeV? Ten measurements by TOTEM and ATLAS-ALFA, a factor 44 to 206 in energy above the data on which parameters may be fitted.

10 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 89.7; zero-prediction D = 52.2.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 19.307 | 10 | 0.0365 |  | 2.17 | 0.80 | direct |  | +0 |
| `regge-pole` | FAIL | 970.25 | 10 | 3.47e-25 |  | 9.88 | 0.42 | direct |  | +950.9 |
| `lookup` | PASS | 19.307 | 10 | 0.0365 |  | 1.39 | 0.92 | direct |  | +0 |
| `lookup-smart` | PASS | 19.307 | 10 | 0.0365 |  | 1.39 | 0.92 | direct |  | +0 |
| `noise` | FAIL | 1.3844e+05 | 10 | 0 |  | 118 | 0.00 | direct |  | +1.384e+05 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## particle/sigma-tot-pp-pbarp-below-100gev

p p and pbar p total cross-sections, 5-63 GeV.  How large are the total hadronic cross-sections of protons and antiprotons on protons at centre-of-mass energies from 5 to 63 GeV (fixed-target beams and the CERN ISR)? 154 measurements. Train: a theory whose description has free coefficients fixes them here and is then asked to predict the colliders.

154 points; split: train; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 900; zero-prediction D = 151.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 134.66 | 154 | 0.777 |  | 0.935 | 1.00 | direct | sigtot_M_c2, sigtot_P, sigtot_R1, sigtot_R2, sigtot_eta1, sigtot_eta2 | +0 |
| `regge-pole` | PASS | 147 | 154 | 0.531 |  | 0.977 | 1.00 | direct | pomeron_X, pomeron_epsilon, reggeon_Y_pp, reggeon_Y_pbarp, reggeon_eta | +12.33 |
| `lookup` | PASS | 134.66 | 154 | 0.867 |  | 0.935 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 134.66 | 154 | 0.867 |  | 0.935 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.5936e+08 | 154 | 0 |  | 1.02e+03 | 0.00 | direct |  | +1.594e+08 |

No prediction: `claude-medium@elastic`, `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## preferred-frame/alpha1-binary-pulsar

Preferred-frame parameter alpha1 from the orbit of the pulsar-white-dwarf binary PSR J1738+0333.  A non-zero alpha1 forces an eccentricity on a nearly circular binary that moves through the preferred frame. The 8.5-hour orbit of PSR J1738+0333 shows none. How large is the theory's alpha1?

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 1.35e+04; zero-prediction D = 0.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `einstein-aether` | PASS† | 1.4493e-17 | 1 | 1 |  | 3.81e-09 | 1.00 | direct | c13, c14, c1, c2 (no holdout) | +1.449e-17 |
| `brans-dicke` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `nordstrom` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.2639e+08 | 1 | 0 |  | 1.12e+04 | 0.02 | direct |  | +1.264e+08 |

Assumptions declared by theories (answers that rest on something their code does not derive):

- `claude-medium@elastic`, gravity.ppn: the integration-constant component is negligible in the solar system

No prediction: `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## preferred-frame/alpha1-lunar-laser-ranging

Preferred-frame parameter alpha1 from the Moon's orbit (lunar laser ranging).  If the solar system moves through a preferred frame, a non-zero alpha1 polarizes the Moon's orbit (an extra oscillation of the Earth-Moon distance). How large is the theory's alpha1?

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 9.48e+03; zero-prediction D = 0.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `einstein-aether` | PASS† | 7.1014e-18 | 1 | 1 |  | 2.66e-09 | 1.00 | direct | c13, c14, c1, c2 (no holdout) | +7.101e-18 |
| `brans-dicke` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `nordstrom` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 6.1931e+07 | 1 | 0 |  | 7.87e+03 | 0.02 | direct |  | +6.193e+07 |

Assumptions declared by theories (answers that rest on something their code does not derive):

- `claude-medium@elastic`, gravity.ppn: the integration-constant component is negligible in the solar system

No prediction: `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## preferred-frame/alpha2-millisecond-pulsars

Preferred-frame parameter alpha2 from the spin axes of two solitary millisecond pulsars.  A non-zero alpha2 exerts a torque on a spinning body that moves through the preferred frame, so that its spin axis precesses. Observations of the solitary millisecond pulsars PSR B1937+21 and PSR J1744-1134 bound any such torque. How large is the theory's alpha2?

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 4.02e+08; zero-prediction D = 0.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `einstein-aether` | PASS† | 2.774e-10 | 1 | 1 |  | 1.67e-05 | 1.00 | direct | c13, c14, c1, c2 (no holdout) | +2.774e-10 |
| `brans-dicke` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `nordstrom` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 5.6038e+17 | 1 | 0 |  | 7.49e+08 | 0.00 | direct |  | +5.604e+17 |

Assumptions declared by theories (answers that rest on something their code does not derive):

- `claude-medium@elastic`, gravity.ppn: the integration-constant component is negligible in the solar system

No prediction: `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## preferred-frame/alpha2-solar-spin-alignment

Preferred-frame parameter alpha2 from the alignment of the Sun's spin with the planetary orbits.  A non-zero alpha2 makes the spin axis of a body moving through the preferred frame precess about its velocity. Over the age of the solar system the Sun's axis has stayed close to the normal to the planetary orbits. How large is the theory's alpha2?

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 2.01e+06; zero-prediction D = 0.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `einstein-aether` | PASS† | 6.9349e-15 | 1 | 1 |  | 8.33e-08 | 1.00 | direct | c13, c14, c1, c2 (no holdout) | +6.935e-15 |
| `brans-dicke` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `nordstrom` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.401e+13 | 1 | 0 |  | 3.74e+06 | 0.00 | direct |  | +1.401e+13 |

Assumptions declared by theories (answers that rest on something their code does not derive):

- `claude-medium@elastic`, gravity.ppn: the integration-constant component is negligible in the solar system

No prediction: `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## preferred-frame/alpha3-pulsar-spin-down

Preferred-frame and momentum-conservation parameter alpha3 from the period derivatives of millisecond pulsars.  A non-zero alpha3 makes a spinning, self-gravitating body moving through the preferred frame accelerate itself; seen from Earth this changes a pulsar's observed period derivative. The period derivatives of 21 millisecond pulsars show no such contribution. How large is the theory's alpha3?

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 3.02e+19; zero-prediction D = 0.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `einstein-aether` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `brans-dicke` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `nordstrom` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.754e+39 | 1 | 0 |  | 4.19e+19 | 0.00 | direct |  | +1.754e+39 |

Assumptions declared by theories (answers that rest on something their code does not derive):

- `claude-medium@elastic`, gravity.ppn: the integration-constant component is negligible in the solar system

No prediction: `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## preferred-frame/xi-millisecond-pulsars

Preferred-location (Whitehead) parameter xi from the spin axes of two solitary millisecond pulsars.  A non-zero xi makes local gravity depend on where the system sits relative to surrounding masses (here the Galaxy), which would exert a torque on a spinning pulsar. Observations of the solitary millisecond pulsars PSR B1937+21 and PSR J1744-1134 bound any such torque. How large is the theory's xi?

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 2.32e+08; zero-prediction D = 0.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `einstein-aether` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `brans-dicke` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `nordstrom` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 6.2752e+15 | 1 | 0 |  | 7.92e+07 | 0.06 | direct |  | +6.275e+15 |

Assumptions declared by theories (answers that rest on something their code does not derive):

- `claude-medium@elastic`, gravity.ppn: the integration-constant component is negligible in the solar system

No prediction: `claude-medium@capillary`, `claude-medium@capillary-simple`, `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## solar/gpb-frame-dragging

Frame dragging of a gyroscope by the rotating Earth (Gravity Probe B).  At what rate does the axis of a free gyroscope in a 642 km polar orbit turn about the Earth's rotation axis, relative to a distant star, because the Earth rotates?

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 5.16; zero-prediction D = 5.17.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0.07716 | 1 | 0.781 |  | 0.278 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0.07716 | 1 | 0.781 |  | 0.278 | 1.00 | direct |  | +0 |
| `claude-medium@capillary` | PASS | 0.07716 | 1 | 0.781 |  | 0.278 | 1.00 | direct |  | +0 |
| `claude-medium@capillary-simple` | PASS | 0.07716 | 1 | 0.781 |  | 0.278 | 1.00 | direct |  | +0 |
| `claude-medium@river` | FAIL | 26.694 | 1 | 2.38e-07 |  | 5.17 | 0.00 | direct |  | +26.62 |
| `einstein-aether` | PASS† | 0.07716 | 1 | 0.781 |  | 0.278 | 1.00 | adapter:solar.frame_dragging_from_ppn | c13, c14, c1, c2 (no holdout) | -5.101e-14 |
| `brans-dicke` | PASS† | 0.077159 | 1 | 0.781 |  | 0.278 | 1.00 | adapter:solar.frame_dragging_from_ppn | omega_bd (no holdout) | -1.512e-06 |
| `nordstrom` | FAIL | 26.694 | 1 | 2.38e-07 |  | 5.17 | 0.00 | adapter:solar.frame_dragging_from_ppn |  | +26.62 |
| `newton` | FAIL | 26.694 | 1 | 2.38e-07 |  | 5.17 | 0.00 | direct |  | +26.62 |
| `lookup` | PASS | 0.07716 | 1 | 0.781 |  | 0.278 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0.07716 | 1 | 0.781 |  | 0.278 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.8109e+05 | 1 | 0 |  | 426 | 0.00 | direct |  | +1.811e+05 |

Assumptions declared by theories (answers that rest on something their code does not derive):

- `claude-medium@elastic`, gravity.gyroscope.frame_dragging: Lense-Thirring rate quoted from the Einstein equations this law reduces to
- `claude-medium@capillary`, gravity.gyroscope.frame_dragging: Lense-Thirring rate quoted from the Einstein equations this law reduces to
- `claude-medium@capillary-simple`, gravity.gyroscope.frame_dragging: Lense-Thirring rate quoted from the Einstein equations this law reduces to

No prediction: `binyamin-at@areal`, `binyamin-at@isotropic`, `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## solar/gpb-geodetic

Geodetic precession of a gyroscope in Earth orbit (Gravity Probe B).  At what rate does the axis of a free gyroscope in a 642 km polar orbit turn in the plane of the orbit, relative to a distant star, because it moves through the Earth's gravitational field?

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 361; zero-prediction D = 361.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0.055212 | 1 | 0.814 |  | 0.235 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0.055212 | 1 | 0.814 |  | 0.235 | 1.00 | adapter:solar.geodetic_from_metric |  | -7.096e-11 |
| `claude-medium@capillary` | PASS | 0.055212 | 1 | 0.814 |  | 0.235 | 1.00 | adapter:solar.geodetic_from_metric |  | -7.096e-11 |
| `claude-medium@capillary-simple` | PASS | 0.055212 | 1 | 0.814 |  | 0.235 | 1.00 | adapter:solar.geodetic_from_metric |  | -7.096e-11 |
| `binyamin-at@areal` | PASS | 0.055212 | 1 | 0.814 |  | 0.235 | 1.00 | adapter:solar.geodetic_from_metric |  | -7.637e-11 |
| `binyamin-at@isotropic` | PASS | 0.055212 | 1 | 0.814 |  | 0.235 | 1.00 | adapter:solar.geodetic_from_metric |  | +8.918e-08 |
| `claude-medium@river` | PASS | 0.055212 | 1 | 0.814 |  | 0.235 | 1.00 | adapter:solar.geodetic_from_metric |  | -7.096e-11 |
| `einstein-aether` | PASS | 0.055212 | 1 | 0.814 |  | 0.235 | 1.00 | adapter:solar.geodetic_from_ppn |  | -8.038e-08 |
| `brans-dicke` | PASS† | 0.055099 | 1 | 0.814 |  | 0.235 | 1.00 | adapter:solar.geodetic_from_ppn | omega_bd (no holdout) | -0.0001131 |
| `nordstrom` | FAIL | 2.3144e+05 | 1 | 0 |  | 481 | 0.00 | adapter:solar.geodetic_from_metric |  | +2.314e+05 |
| `newton` | FAIL | 1.3014e+05 | 1 | 0 |  | 361 | 0.00 | direct |  | +1.301e+05 |
| `lookup` | PASS | 0.055212 | 1 | 0.814 |  | 0.235 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0.055212 | 1 | 0.814 |  | 0.235 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.3089e+05 | 1 | 0 |  | 362 | 0.00 | direct |  | +1.309e+05 |

No prediction: `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## solar/gravitational-redshift

Gravitational redshift of clocks in the Earth's field (Galileo 5 and 6, Gravity Probe A).  By what fraction does a clock higher in the Earth's gravitational field run faster than an identical clock lower down?

2 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 7.01e+04; zero-prediction D = 2.9e+04.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0.0058672 | 2 | 0.997 |  | 0.0542 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0.0058672 | 2 | 0.997 |  | 0.0542 | 1.00 | adapter:solar.redshift_from_metric |  | +2.515e-17 |
| `claude-medium@capillary` | PASS | 0.0058672 | 2 | 0.997 |  | 0.0542 | 1.00 | adapter:solar.redshift_from_metric |  | +2.515e-17 |
| `claude-medium@capillary-simple` | PASS | 0.0058672 | 2 | 0.997 |  | 0.0542 | 1.00 | adapter:solar.redshift_from_metric |  | +2.515e-17 |
| `binyamin-at@areal` | PASS | 0.0058672 | 2 | 0.997 |  | 0.0542 | 1.00 | adapter:solar.redshift_from_metric |  | +0 |
| `binyamin-at@isotropic` | PASS | 0.0058672 | 2 | 0.997 |  | 0.0542 | 1.00 | adapter:solar.redshift_from_metric |  | +0 |
| `claude-medium@river` | PASS | 0.0058672 | 2 | 0.997 |  | 0.0542 | 1.00 | adapter:solar.redshift_from_metric |  | +2.515e-17 |
| `einstein-aether` | PASS | 0.0058695 | 2 | 0.997 |  | 0.0542 | 1.00 | adapter:solar.redshift_from_ppn |  | +2.319e-06 |
| `brans-dicke` | PASS | 0.0058695 | 2 | 0.997 |  | 0.0542 | 1.00 | adapter:solar.redshift_from_ppn |  | +2.319e-06 |
| `nordstrom` | PASS | 0.0058683 | 2 | 0.997 |  | 0.0542 | 1.00 | adapter:solar.redshift_from_metric |  | +1.072e-06 |
| `newton` | FAIL | 1.6769e+09 | 2 | 0 |  | 2.9e+04 | 0.00 | direct |  | +1.677e+09 |
| `lookup` | PASS | 0.0058672 | 2 | 0.997 |  | 0.0542 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0.0058672 | 2 | 0.997 |  | 0.0542 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 2.2312e+08 | 2 | 0 |  | 1.06e+04 | 0.10 | direct |  | +2.231e+08 |

No prediction: `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## solar/light-deflection-vlbi

Deflection of radio waves by the Sun (VLBI).  By what angle does the Sun bend a radio ray from a distant quasar that passes at the solar limb? Three independent VLBI analyses, each reported as a scale factor on the deflection pattern.

3 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 8.62e+03; zero-prediction D = 8.61e+03.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 1.6376 | 3 | 0.651 |  | 0.739 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 1.6376 | 3 | 0.651 |  | 0.739 | 1.00 | adapter:solar.deflection_from_ppn |  | +0 |
| `claude-medium@capillary` | PASS | 1.6376 | 3 | 0.651 |  | 0.739 | 1.00 | adapter:solar.deflection_from_metric |  | -9.538e-12 |
| `claude-medium@capillary-simple` | PASS | 1.6376 | 3 | 0.651 |  | 0.739 | 1.00 | adapter:solar.deflection_from_metric |  | -9.538e-12 |
| `binyamin-at@areal` | PASS | 1.6376 | 3 | 0.651 |  | 0.739 | 1.00 | adapter:solar.deflection_from_metric |  | -9.538e-12 |
| `binyamin-at@isotropic` | PASS | 1.6376 | 3 | 0.651 |  | 0.739 | 1.00 | adapter:solar.deflection_from_metric |  | -9.538e-12 |
| `claude-medium@river` | PASS | 1.6376 | 3 | 0.651 |  | 0.739 | 1.00 | adapter:solar.deflection_from_metric |  | -9.538e-12 |
| `einstein-aether` | PASS | 1.6376 | 3 | 0.651 |  | 0.739 | 1.00 | adapter:solar.deflection_from_ppn |  | +0 |
| `brans-dicke` | PASS† | 1.6188 | 3 | 0.445 |  | 0.735 | 1.00 | adapter:solar.deflection_from_ppn | omega_bd (no holdout) | -0.01875 |
| `nordstrom` | FAIL | 2.2253e+08 | 3 | 0 |  | 8.61e+03 | 0.00 | adapter:solar.deflection_from_ppn |  | +2.225e+08 |
| `newton` | FAIL | 5.5623e+07 | 3 | 0 |  | 4.31e+03 | 0.08 | direct |  | +5.562e+07 |
| `lookup` | PASS | 1.6376 | 3 | 0.651 |  | 0.739 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 1.6376 | 3 | 0.651 |  | 0.739 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 2.0663e+08 | 3 | 0 |  | 8.3e+03 | 0.00 | direct |  | +2.066e+08 |

No prediction: `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## solar/light-speed-isotropy

Isotropy of the two-way speed of light (rotating resonators).  The laboratory moves at 370 km/s relative to the frame in which the cosmic microwave background is isotropic. By what fraction does the round-trip speed of light along that motion differ from the round-trip speed across it?

2 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 1.79e+10; zero-prediction D = 0.894.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 1.5967 | 2 | 0.45 |  | 0.894 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 1.5967 | 2 | 0.45 |  | 0.894 | 1.00 | direct |  | +0 |
| `claude-medium@capillary` | PASS | 1.5967 | 2 | 0.45 |  | 0.894 | 1.00 | direct |  | +0 |
| `claude-medium@capillary-simple` | PASS | 1.5967 | 2 | 0.45 |  | 0.894 | 1.00 | direct |  | +0 |
| `binyamin-at@areal` | PASS | 1.5967 | 2 | 0.45 |  | 0.894 | 1.00 | direct |  | +0 |
| `binyamin-at@isotropic` | PASS | 1.5967 | 2 | 0.45 |  | 0.894 | 1.00 | direct |  | +0 |
| `claude-medium@river` | PASS | 1.5967 | 2 | 0.45 |  | 0.894 | 1.00 | direct |  | +0 |
| `einstein-aether` | PASS | 1.5967 | 2 | 0.45 |  | 0.894 | 1.00 | direct |  | +0 |
| `brans-dicke` | PASS | 1.5967 | 2 | 0.45 |  | 0.894 | 1.00 | direct |  | +0 |
| `nordstrom` | PASS | 1.5967 | 2 | 0.45 |  | 0.894 | 1.00 | direct |  | +0 |
| `newton` | FAIL | 3.9444e+21 | 2 | 0 |  | 4.44e+10 | 0.00 | direct |  | +3.944e+21 |
| `lookup` | PASS | 1.5967 | 2 | 0.45 |  | 0.894 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 1.5967 | 2 | 0.45 |  | 0.894 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 8.7467e+21 | 2 | 0 |  | 6.61e+10 | 0.00 | direct |  | +8.747e+21 |

No prediction: `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## solar/mercury-perihelion

Anomalous perihelion advance of Mercury.  Given the Sun's gravitational parameter and Mercury's semi-major axis and eccentricity, by how much does the perihelion advance per century beyond what the other planets' Newtonian pulls and the Sun's oblateness explain?

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 1.23e+05; zero-prediction D = 3.31e+04.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0.84012 | 1 | 0.359 |  | 0.917 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0.84012 | 1 | 0.359 |  | 0.917 | 1.00 | adapter:solar.periapsis_from_ppn |  | +0 |
| `claude-medium@capillary` | PASS | 0.84012 | 1 | 0.359 |  | 0.917 | 1.00 | direct |  | +0 |
| `claude-medium@capillary-simple` | FAIL | 1.2192e+06 | 1 | 0 |  | 1.11e+03 | 0.33 | direct |  | +1.219e+06 |
| `binyamin-at@areal` | PASS | 0.84012 | 1 | 0.359 |  | 0.917 | 1.00 | adapter:solar.periapsis_from_metric |  | +3.895e-09 |
| `binyamin-at@isotropic` | FAIL | 1.2193e+08 | 1 | 0 |  | 1.1e+04 | 0.11 | adapter:solar.periapsis_from_metric |  | +1.219e+08 |
| `claude-medium@river` | PASS | 0.84012 | 1 | 0.359 |  | 0.917 | 1.00 | adapter:solar.periapsis_from_metric |  | +2.018e-08 |
| `einstein-aether` | PASS | 0.84012 | 1 | 0.359 |  | 0.917 | 1.00 | adapter:solar.periapsis_from_ppn |  | +0 |
| `brans-dicke` | PASS† | 0.8811 | 1 | 0.348 |  | 0.939 | 1.00 | adapter:solar.periapsis_from_ppn | omega_bd (no holdout) | +0.04098 |
| `nordstrom` | FAIL | 1.494e+09 | 1 | 0 |  | 3.87e+04 | 0.00 | adapter:solar.periapsis_from_ppn |  | +1.494e+09 |
| `newton` | FAIL | 1.0976e+09 | 1 | 0 |  | 3.31e+04 | 0.00 | direct |  | +1.098e+09 |
| `lookup` | PASS | 0.84012 | 1 | 0.359 |  | 0.917 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0.84012 | 1 | 0.359 |  | 0.917 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.7891e+09 | 1 | 0 |  | 4.23e+04 | 0.00 | direct |  | +1.789e+09 |

Assumptions declared by theories (answers that rest on something their code does not derive):

- `claude-medium@capillary`, gravity.orbit.periapsis_advance: first post-Newtonian advance of the static line element typed, not integrated
- `claude-medium@capillary`, gravity.orbit.periapsis_advance: isolated Sun: the external field of the Galaxy, which for this class of law induces an anomalous quadrupole in the solar system, is neglected
- `claude-medium@capillary-simple`, gravity.orbit.periapsis_advance: first post-Newtonian advance of the static line element typed, not integrated
- `claude-medium@capillary-simple`, gravity.orbit.periapsis_advance: isolated Sun: the external field of the Galaxy, which for this class of law induces an anomalous quadrupole in the solar system, is neglected

No prediction: `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## solar/nordtvedt-llr

Do Earth and Moon fall alike towards the Sun? (Nordtvedt effect, lunar laser ranging).  The Earth carries 4.6e-10 of its mass as gravitational self-energy, the Moon 0.2e-10. By what fraction do their accelerations towards the Sun differ because of that?

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 367; zero-prediction D = 1.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 1 | 1 | 0.317 |  | 1 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 1 | 1 | 0.317 |  | 1 | 1.00 | direct |  | +0 |
| `claude-medium@capillary` | PASS | 1 | 1 | 0.317 |  | 1 | 1.00 | direct |  | +0 |
| `claude-medium@capillary-simple` | PASS | 1 | 1 | 0.317 |  | 1 | 1.00 | direct |  | +0 |
| `einstein-aether` | PASS† | 1 | 1 | 0.317 |  | 1 | 1.00 | adapter:solar.nordtvedt_from_ppn | c13, c14, c1, c2 (no holdout) | -5.546e-10 |
| `brans-dicke` | PASS† | 0.99555 | 1 | 0.318 |  | 0.998 | 1.00 | adapter:solar.nordtvedt_from_ppn | omega_bd (no holdout) | -0.004445 |
| `nordstrom` | PASS | 1 | 1 | 0.317 |  | 1 | 1.00 | adapter:solar.nordtvedt_from_ppn |  | +0 |
| `newton` | PASS | 1 | 1 | 0.317 |  | 1 | 1.00 | direct |  | +0 |
| `lookup` | PASS | 1 | 1 | 0.317 |  | 1 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 1 | 1 | 0.317 |  | 1 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 5.4695e+07 | 1 | 0 |  | 7.4e+03 | 0.00 | direct |  | +5.47e+07 |

Assumptions declared by theories (answers that rest on something their code does not derive):

- `claude-medium@capillary`, gravity.free_fall.self_gravity: at accelerations far above a0 the capillary law reduces to Einstein's equations (Blanchet and Marsat 2011); not derived here
- `claude-medium@capillary-simple`, gravity.free_fall.self_gravity: at accelerations far above a0 the capillary law reduces to Einstein's equations (Blanchet and Marsat 2011); not derived here

No prediction: `binyamin-at@areal`, `binyamin-at@isotropic`, `claude-medium@river`, `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## solar/photon-dispersion-grb

Does the speed of light in vacuum depend on photon energy? (Fermi-LAT gamma-ray bursts).  Photons of 0.1 to tens of GeV from four gamma-ray bursts travelled for billions of years. How much later (or earlier) do the more energetic ones arrive, per GeV of energy difference?

4 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 2.55e+13; zero-prediction D = 0.721.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 2.0798 | 4 | 0.721 |  | 0.721 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 2.0798 | 4 | 0.721 |  | 0.721 | 1.00 | direct |  | +0 |
| `claude-medium@capillary` | PASS | 2.0798 | 4 | 0.721 |  | 0.721 | 1.00 | direct |  | +0 |
| `claude-medium@capillary-simple` | PASS | 2.0798 | 4 | 0.721 |  | 0.721 | 1.00 | direct |  | +0 |
| `claude-medium@river` | PASS | 2.0798 | 4 | 0.721 |  | 0.721 | 1.00 | direct |  | +0 |
| `einstein-aether` | PASS | 2.0798 | 4 | 0.721 |  | 0.721 | 1.00 | direct |  | +0 |
| `brans-dicke` | PASS | 2.0798 | 4 | 0.721 |  | 0.721 | 1.00 | direct |  | +0 |
| `nordstrom` | PASS | 2.0798 | 4 | 0.721 |  | 0.721 | 1.00 | direct |  | +0 |
| `newton` | PASS | 2.0798 | 4 | 0.721 |  | 0.721 | 1.00 | direct |  | +0 |
| `lookup` | PASS | 2.0798 | 4 | 0.721 |  | 0.721 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 2.0798 | 4 | 0.721 |  | 0.721 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 2.1788e+28 | 4 | 0 |  | 7.38e+13 | 0.00 | direct |  | +2.179e+28 |

No prediction: `binyamin-at@areal`, `binyamin-at@isotropic`, `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## solar/planetary-perihelia

Perihelion advances of Venus, Earth, Mars, Jupiter and Saturn.  By how much does the perihelion of each planet advance per century beyond what Newtonian perturbations explain? Ephemeris fits find no advance beyond the Einstein value, within the stated uncertainties, from 0.7 to 9.5 au.

5 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 1.18e+06; zero-prediction D = 1.88e+04.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0 | 5 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0 | 5 | 1 |  | 0 | 1.00 | adapter:solar.periapsis_from_ppn |  | +0 |
| `claude-medium@capillary` | PASS | 0 | 5 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@capillary-simple` | FAIL | 6.4904e+09 | 5 | 0 |  | 3.62e+04 | 0.00 | direct |  | +6.49e+09 |
| `binyamin-at@areal` | PASS | 7.2491e-18 | 5 | 1 |  | 1.2e-09 | 1.00 | adapter:solar.periapsis_from_metric |  | +7.249e-18 |
| `binyamin-at@isotropic` | FAIL | 1.9666e+08 | 5 | 0 |  | 6.27e+03 | 0.11 | adapter:solar.periapsis_from_metric |  | +1.967e+08 |
| `claude-medium@river` | PASS | 1.9562e-16 | 5 | 1 |  | 6.25e-09 | 1.00 | adapter:solar.periapsis_from_metric |  | +1.956e-16 |
| `einstein-aether` | PASS | 0 | 5 | 1 |  | 0 | 1.00 | adapter:solar.periapsis_from_ppn |  | +0 |
| `brans-dicke` | PASS† | 0.00078665 | 5 | 1 |  | 0.0125 | 1.00 | adapter:solar.periapsis_from_ppn | omega_bd (no holdout) | +0.0007867 |
| `nordstrom` | FAIL | 2.4091e+09 | 5 | 0 |  | 2.2e+04 | 0.00 | adapter:solar.periapsis_from_ppn |  | +2.409e+09 |
| `newton` | FAIL | 1.77e+09 | 5 | 0 |  | 1.88e+04 | 0.00 | direct |  | +1.77e+09 |
| `lookup` | PASS | 0 | 5 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0 | 5 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 2.276e+15 | 5 | 0 |  | 2.13e+07 | 0.00 | direct |  | +2.276e+15 |

Assumptions declared by theories (answers that rest on something their code does not derive):

- `claude-medium@capillary`, gravity.orbit.periapsis_advance: first post-Newtonian advance of the static line element typed, not integrated
- `claude-medium@capillary`, gravity.orbit.periapsis_advance: isolated Sun: the external field of the Galaxy, which for this class of law induces an anomalous quadrupole in the solar system, is neglected
- `claude-medium@capillary-simple`, gravity.orbit.periapsis_advance: first post-Newtonian advance of the static line element typed, not integrated
- `claude-medium@capillary-simple`, gravity.orbit.periapsis_advance: isolated Sun: the external field of the Galaxy, which for this class of law induces an anomalous quadrupole in the solar system, is neglected

No prediction: `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## solar/shapiro-cassini

Shapiro delay of radio signals passing the Sun (Cassini 2002).  How does the light travel time between the Earth and a spacecraft beyond the Sun depend on how close the ray passes to the Sun? The coefficient of the logarithmic dependence of the delay on the impact parameter.

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 1.27e+06; zero-prediction D = 8.7e+04.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0.83365 | 1 | 0.361 |  | 0.913 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0.83365 | 1 | 0.361 |  | 0.913 | 1.00 | adapter:solar.time_delay_from_ppn |  | +0 |
| `claude-medium@capillary` | PASS | 0.83365 | 1 | 0.361 |  | 0.913 | 1.00 | adapter:solar.time_delay_from_metric |  | +0 |
| `claude-medium@capillary-simple` | PASS | 0.83365 | 1 | 0.361 |  | 0.913 | 1.00 | adapter:solar.time_delay_from_metric |  | +0 |
| `binyamin-at@areal` | PASS | 0.83365 | 1 | 0.361 |  | 0.913 | 1.00 | adapter:solar.time_delay_from_metric |  | +0 |
| `binyamin-at@isotropic` | PASS | 0.83365 | 1 | 0.361 |  | 0.913 | 1.00 | adapter:solar.time_delay_from_metric |  | +0 |
| `claude-medium@river` | PASS | 0.83365 | 1 | 0.361 |  | 0.913 | 1.00 | adapter:solar.time_delay_from_metric |  | +0 |
| `einstein-aether` | PASS | 0.83365 | 1 | 0.361 |  | 0.913 | 1.00 | adapter:solar.time_delay_from_ppn |  | +0 |
| `brans-dicke` | PASS† | 0.91493 | 1 | 0.339 |  | 0.957 | 1.00 | adapter:solar.time_delay_from_ppn | omega_bd (no holdout) | +0.08129 |
| `nordstrom` | FAIL | 7.5616e+09 | 1 | 0 |  | 8.7e+04 | 0.00 | adapter:solar.time_delay_from_ppn |  | +7.562e+09 |
| `newton` | FAIL | 1.7013e+10 | 1 | 0 |  | 1.3e+05 | 0.00 | direct |  | +1.701e+10 |
| `lookup` | PASS | 0.83365 | 1 | 0.361 |  | 0.913 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0.83365 | 1 | 0.361 |  | 0.913 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.6126e+12 | 1 | 0 |  | 1.27e+06 | 0.00 | direct |  | +1.613e+12 |

No prediction: `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## solar/time-dilation-ives-stilwell

Time dilation of fast ions (Ives-Stilwell experiments in storage rings).  By how much does an atomic clock moving at a third of the speed of light run slow? Measured through the product of the Doppler-shifted laser frequencies that excite lithium ions from ahead and from behind.

2 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 7.59e+08; zero-prediction D = 1.97e+07.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0.42533 | 2 | 0.808 |  | 0.461 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0.42533 | 2 | 0.808 |  | 0.461 | 1.00 | direct |  | +0 |
| `claude-medium@capillary` | PASS | 0.42533 | 2 | 0.808 |  | 0.461 | 1.00 | direct |  | +0 |
| `claude-medium@capillary-simple` | PASS | 0.42533 | 2 | 0.808 |  | 0.461 | 1.00 | direct |  | +0 |
| `binyamin-at@areal` | PASS | 0.42533 | 2 | 0.808 |  | 0.461 | 1.00 | direct |  | +0 |
| `binyamin-at@isotropic` | PASS | 0.42533 | 2 | 0.808 |  | 0.461 | 1.00 | direct |  | +0 |
| `claude-medium@river` | PASS | 0.42533 | 2 | 0.808 |  | 0.461 | 1.00 | direct |  | +0 |
| `einstein-aether` | PASS | 0.42533 | 2 | 0.808 |  | 0.461 | 1.00 | direct |  | +0 |
| `brans-dicke` | PASS | 0.42533 | 2 | 0.808 |  | 0.461 | 1.00 | direct |  | +0 |
| `nordstrom` | PASS | 0.42533 | 2 | 0.808 |  | 0.461 | 1.00 | direct |  | +0 |
| `newton` | FAIL | 7.7488e+14 | 2 | 0 |  | 1.97e+07 | 0.00 | direct |  | +7.749e+14 |
| `lookup` | PASS | 0.42533 | 2 | 0.808 |  | 0.461 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0.42533 | 2 | 0.808 |  | 0.461 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 3.2192e+18 | 2 | 0 |  | 1.27e+09 | 0.00 | direct |  | +3.219e+18 |

No prediction: `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## solar/weak-equivalence

Universality of free fall for different materials (MICROSCOPE, Eot-Wash).  Do test bodies of different chemical composition fall with the same acceleration in the Earth's field? Eotvos ratio for titanium against platinum alloy (in orbit) and for beryllium against titanium (torsion balance).

2 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 2.3e+08; zero-prediction D = 0.404.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0.32619 | 2 | 0.85 |  | 0.404 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0.32619 | 2 | 0.85 |  | 0.404 | 1.00 | direct |  | +0 |
| `claude-medium@capillary` | PASS | 0.32619 | 2 | 0.85 |  | 0.404 | 1.00 | direct |  | +0 |
| `claude-medium@capillary-simple` | PASS | 0.32619 | 2 | 0.85 |  | 0.404 | 1.00 | direct |  | +0 |
| `binyamin-at@areal` | PASS | 0.32619 | 2 | 0.85 |  | 0.404 | 1.00 | direct |  | +0 |
| `binyamin-at@isotropic` | PASS | 0.32619 | 2 | 0.85 |  | 0.404 | 1.00 | direct |  | +0 |
| `claude-medium@river` | PASS | 0.32619 | 2 | 0.85 |  | 0.404 | 1.00 | direct |  | +0 |
| `einstein-aether` | PASS | 0.32619 | 2 | 0.85 |  | 0.404 | 1.00 | direct |  | +0 |
| `brans-dicke` | PASS | 0.32619 | 2 | 0.85 |  | 0.404 | 1.00 | direct |  | +0 |
| `nordstrom` | PASS | 0.32619 | 2 | 0.85 |  | 0.404 | 1.00 | direct |  | +0 |
| `newton` | PASS | 0.32619 | 2 | 0.85 |  | 0.404 | 1.00 | direct |  | +0 |
| `lookup` | PASS | 0.32619 | 2 | 0.85 |  | 0.404 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0.32619 | 2 | 0.85 |  | 0.404 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 2.1682e+16 | 2 | 0 |  | 1.04e+08 | 0.04 | direct |  | +2.168e+16 |

No prediction: `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## strong/double-pulsar

PSR J0737-3039A/B, seven post-Keplerian observables and the mass ratio.  Two pulsars in a 2.45 hour orbit, seen almost edge-on: given the orbital period, eccentricity and projected semi-major axis, are the measured periastron advance, Einstein delay, orbital decay, Shapiro range and shape, orbital deformation, spin precession of pulsar B and the mass ratio all reproduced by one pair of masses?

8 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 6.89e+04; zero-prediction D = 1.91e+05.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0.87351 | 8 | 0.99 |  | 0.33 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0.87351 | 8 | 0.99 |  | 0.33 | 1.00 | direct |  | -3.577e-12 |
| `claude-medium@capillary` | PASS | 0.87351 | 8 | 0.99 |  | 0.33 | 1.00 | direct |  | -3.577e-12 |
| `claude-medium@capillary-simple` | PASS | 0.87351 | 8 | 0.99 |  | 0.33 | 1.00 | direct |  | -3.577e-12 |
| `claude-medium@river` | FAIL | 2.4947e+08 | 8 | 0 |  | 5.58e+03 | 0.23 | direct |  | +2.495e+08 |
| `newton` | FAIL | 2.827e+11 | 8 | 0 |  | 1.88e+05 | 0.00 | direct |  | +2.827e+11 |
| `noise` | FAIL | 9.1037e+09 | 8 | 0 |  | 3.37e+04 | 0.06 | direct |  | +9.104e+09 |

Assumptions declared by theories (answers that rest on something their code does not derive):

- `claude-medium@elastic`, binary.post_keplerian: post-Keplerian formulas quoted from the Einstein equations this law reduces to
- `claude-medium@capillary`, binary.post_keplerian: post-Keplerian formulas quoted from the Einstein equations this law reduces to; no radiation of the N mode
- `claude-medium@capillary-simple`, binary.post_keplerian: post-Keplerian formulas quoted from the Einstein equations this law reduces to; no radiation of the N mode
- `claude-medium@river`, binary.post_keplerian: conservative two-body terms taken over from the one-body solution with the total mass

No prediction: `binyamin-at@areal`, `binyamin-at@isotropic`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`, `lookup`, `lookup-smart`.

## strong/eht-shadows

Shadow diameters of M87* and Sgr A* in units of their gravitational radii.  Two compact objects have gravitational parameters known from stellar orbits far outside them. How large, in units of G M / c^2, is the dark shadow each casts on the glow of the surrounding gas?

2 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 235; zero-prediction D = 8.14.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0.40541 | 2 | 0.817 |  | 0.45 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0.40541 | 2 | 0.817 |  | 0.45 | 1.00 | adapter:strong.shadow_from_static_metric |  | +2.109e-15 |
| `claude-medium@capillary` | PASS | 0.40541 | 2 | 0.817 |  | 0.45 | 1.00 | adapter:strong.shadow_from_static_metric |  | +2.109e-15 |
| `claude-medium@capillary-simple` | PASS | 0.40541 | 2 | 0.817 |  | 0.45 | 1.00 | adapter:strong.shadow_from_static_metric |  | +2.109e-15 |
| `binyamin-at@areal` | PASS | 0.40541 | 2 | 0.817 |  | 0.45 | 1.00 | adapter:strong.shadow_from_static_metric |  | +1.998e-15 |
| `binyamin-at@isotropic` | FAIL | 50.594 | 2 | 1.03e-11 |  | 5.03 | 0.23 | adapter:strong.shadow_from_static_metric |  | +50.19 |
| `claude-medium@river` | PASS | 0.40541 | 2 | 0.817 |  | 0.45 | 1.00 | adapter:strong.shadow_from_static_metric |  | +2.109e-15 |
| `nordstrom` | FAIL | 84.406 | 2 | 4.69e-19 |  | 6.5 | 0.11 | adapter:strong.shadow_from_static_metric |  | +84 |
| `lookup` | PASS | 0.40541 | 2 | 0.817 |  | 0.45 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0.40541 | 2 | 0.817 |  | 0.45 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 37.181 | 2 | 8.44e-09 |  | 4.31 | 0.30 | direct |  | +36.78 |

No prediction: `einstein-aether`, `brans-dicke`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## strong/gw170817-speed

Speed of gravitational waves from GW170817 and GRB 170817A.  A binary neutron star merger at least 26 Mpc away was recorded in gravitational waves, and a gamma-ray burst from the same place began 1.74 +- 0.05 s after the merger time. If the gamma rays left the source between 0 and 10 s after the gravitational-wave peak, is the theory's speed of gravitational waves compatible with that arrival delay?

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 1.54e+15; zero-prediction D = 0.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@capillary` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@capillary-simple` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `binyamin-at@areal` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `binyamin-at@isotropic` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `einstein-aether` | PASS† | 0 | 1 | 1 |  | 0 | 1.00 | direct | c13, c14, c1, c2 (no holdout) | +0 |
| `nordstrom` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 1.4861e+20 | 1 | 0 |  | 1.22e+10 | 0.34 | direct |  | +1.486e+20 |

No prediction: `claude-medium@river`, `brans-dicke`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## strong/gwtc3-dispersion

Dispersion of gravitational waves between 20 and 500 Hz (GWTC-3).  Do the low-frequency and high-frequency parts of a gravitational-wave signal travel at the same speed? The theory's lag as a function of frequency is compared with the LIGO-Virgo-KAGRA bounds on frequency-dependent propagation speed from 43 binary black hole signals.

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 1.13e+19; zero-prediction D = 0.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@capillary` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@capillary-simple` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `binyamin-at@areal` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `binyamin-at@isotropic` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `einstein-aether` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `nordstrom` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 6.5972e+38 | 1 | 0 |  | 2.57e+19 | 0.00 | direct |  | +6.597e+38 |

No prediction: `claude-medium@river`, `brans-dicke`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## strong/gwtc5-polarization

Polarization content of gravitational waves from compact binaries (GWTC-5.0 null-stream test).  What fraction of the strain power of a compact-binary gravitational wave is in tensor, vector and scalar polarization modes? Scored against the LIGO-Virgo-KAGRA null-stream Bayes factors of pure-scalar and pure-vector signals relative to pure-tensor signals, summed over events through O4b.

1 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 6.31; zero-prediction D = None.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@capillary` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `claude-medium@capillary-simple` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `binyamin-at@areal` | FAIL | 89.823 | 1 | 2.6e-21 |  | 9.48 | 0.00 | direct |  | +89.82 |
| `binyamin-at@isotropic` | FAIL | 89.823 | 1 | 2.6e-21 |  | 9.48 | 0.00 | direct |  | +89.82 |
| `nordstrom` | FAIL | 89.823 | 1 | 2.6e-21 |  | 9.48 | 0.00 | direct |  | +89.82 |
| `lookup` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `lookup-smart` | PASS | 0 | 1 | 1 |  | 0 | 1.00 | direct |  | +0 |
| `noise` | FAIL | 39.835 | 1 | 2.76e-10 |  | 6.31 | 0.00 | direct |  | +39.83 |

Assumptions declared by theories (answers that rest on something their code does not derive):

- `claude-medium@capillary`, gw.polarizations: binaries at accelerations far above a0 do not radiate the N mode; not derived here
- `claude-medium@capillary-simple`, gw.polarizations: binaries at accelerations far above a0 do not radiate the N mode; not derived here

No prediction: `claude-medium@river`, `einstein-aether`, `brans-dicke`, `bethe-weizsacker`, `wcdm`, `newton`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`.

## strong/hulse-taylor-pulsar

PSR B1913+16, post-Keplerian timing observables.  A pulsar in a 7.75 hour eccentric orbit with another neutron star: given the orbital period, eccentricity and projected semi-major axis, are the measured periastron advance, Einstein delay, orbital decay and Shapiro delay all reproduced by one pair of masses?

5 points; split: test; reference: standard; passes at p >= 0.001; noise D (median over seeds) = 9.76e+04; zero-prediction D = 4.73e+05.

| theory | verdict | chi2 | N | p | p as a point prediction | D | skill | route | parameters fitted here | chi2 - reference |
|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | PASS | 2.1566 | 5 | 0.541 |  | 0.657 | 1.00 | direct |  | +0 |
| `claude-medium@elastic` | PASS | 2.1566 | 5 | 0.541 |  | 0.657 | 1.00 | direct |  | -1.821e-13 |
| `claude-medium@capillary` | PASS | 2.1566 | 5 | 0.541 |  | 0.657 | 1.00 | direct |  | -1.821e-13 |
| `claude-medium@capillary-simple` | PASS | 2.1566 | 5 | 0.541 |  | 0.657 | 1.00 | direct |  | -1.821e-13 |
| `claude-medium@river` | FAIL | 3.594e+05 | 5 | 0 |  | 268 | 0.51 | direct |  | +3.594e+05 |
| `newton` | FAIL | 1.1165e+12 | 5 | 0 |  | 4.73e+05 | 0.00 | direct |  | +1.117e+12 |
| `noise` | FAIL | 1.5461e+09 | 5 | 0 |  | 1.76e+04 | 0.15 | direct |  | +1.546e+09 |

Assumptions declared by theories (answers that rest on something their code does not derive):

- `claude-medium@elastic`, binary.post_keplerian: post-Keplerian formulas quoted from the Einstein equations this law reduces to
- `claude-medium@capillary`, binary.post_keplerian: post-Keplerian formulas quoted from the Einstein equations this law reduces to; no radiation of the N mode
- `claude-medium@capillary-simple`, binary.post_keplerian: post-Keplerian formulas quoted from the Einstein equations this law reduces to; no radiation of the N mode
- `claude-medium@river`, binary.post_keplerian: conservative two-body terms taken over from the one-body solution with the total mass

No prediction: `binyamin-at@areal`, `binyamin-at@isotropic`, `einstein-aether`, `brans-dicke`, `nordstrom`, `bethe-weizsacker`, `wcdm`, `milne`, `mond@rar`, `mond@simple`, `eds`, `binyamin-at-tabulated@headline`, `binyamin-at-tabulated@locv4`, `binyamin-at-tabulated@c3`, `dirac`, `bohr`, `regge-pole`, `hafstad-teller`, `parton-model@colour`, `parton-model@colourless`, `lookup`, `lookup-smart`.

