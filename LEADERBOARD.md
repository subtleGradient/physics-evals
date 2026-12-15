# Leaderboard

Generated 2026-12-15T22:31:49+00:00 from commit ae3514d by `python3 -m pe run && python3 -m pe report`. Do not edit by hand.

75 evals, 29 theory variants.

## Theories

| theory | kind | pass | partial | fail | no prediction | skill (all evals) | skill (attempted) | free params | per-object params | fixed inputs | measured constants used | code lines | typed digits | gzip bytes | bits explained / bit of theory | probes: repeat / units / continuity |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `standard` | reference | 57 (12 null, 1 ‡) | 0 | 13 | 5 | 0.86 | 0.92 | 25 | 134 | 16 | 10 (G, alpha, c, e, eps0, hbar, k_B, m_e, m_n, m_p) | 1254 | 582 | 26340 | 0.11 | ok / ok / ok |
| `claude-medium@elastic` | candidate | 31 (12 null, 2 †) | 0 | 0 | 44 | 0.41 | 0.99 | 3 | 0 | 0 | 2 (c, hbar) | 241 | 42 | 5685 | 0.04 | ok / ok / ok |
| `claude-medium@capillary` | candidate | 23 (6 null, 2 †) | 0 | 7 | 45 | 0.36 | 0.91 | 4 | 0 | 0 | 2 (c, hbar) | 241 | 42 | 5685 | 0.03 | ok / ok / ok |
| `claude-medium@capillary-simple` | candidate | 21 (6 null, 2 †) | 0 | 9 | 45 | 0.34 | 0.85 | 4 | 0 | 0 | 2 (c, hbar) | 241 | 42 | 5685 | 0.03 | ok / ok / ok |
| `binyamin-at@areal` | candidate | 15 (4 null, 2 †) | 1 | 18 | 41 | 0.32 | 0.70 | 2 | 0 | 1 | 5 (G, alpha, c, hbar, m_e) | 334 | 21 | 9178 | 0.01 | ok / ok / ok |
| `binyamin-at@isotropic` | candidate | 12 (4 null, 2 †) | 1 | 21 | 41 | 0.28 | 0.62 | 2 | 0 | 1 | 5 (G, alpha, c, hbar, m_e) | 334 | 21 | 9178 | 0.01 | ok / ok / ok |
| `claude-medium@river` | candidate | 18 (3 null, 2 †) | 0 | 8 | 49 | 0.27 | 0.77 | 3 | 0 | 0 | 2 (c, hbar) | 241 | 42 | 5685 | 0.02 | ok / ok / ok |
| `einstein-aether` | baseline | 20 (12 null, 7 †) | 0 | 0 | 55 | 0.27 | 1.00 | 4 | 0 | 0 | 1 (c) | 87 | 64 | 2337 | 0.04 | ok / ok / ok |
| `brans-dicke` | baseline | 18 (10 null, 7 †) | 0 | 0 | 57 | 0.24 | 1.00 | 1 | 0 | 0 | 1 (c) | 36 | 1 | 848 | 0.09 | ok / ok / ok |
| `nordstrom` | baseline | 14 (12 null) | 0 | 8 | 53 | 0.19 | 0.64 | 0 | 0 | 0 | 1 (c) | 41 | 0 | 1331 | 0.06 | ok / ok / ok |
| `bethe-weizsacker` | baseline | 5 | 0 | 9 | 61 | 0.14 | 0.75 | 6 | 0 | 0 | 0 (none) | 27 | 29 | 743 | 2.21 | ok / ok / n/a |
| `wcdm` | baseline | 6 | 0 | 2 | 67 | 0.09 | 0.85 | 3 | 0 | 6 | 4 (G, c, hbar, k_B) | 61 | 91 | 1800 | 0.04 | ok / ok / ok |
| `newton` | baseline | 3 (3 null) | 0 | 18 | 54 | 0.08 | 0.28 | 0 | 0 | 0 | 1 (c) | 151 | 0 | 3439 | 0.01 | ok / ok / ok |
| `milne` | baseline | 3 (2 †) | 0 | 4 | 68 | 0.08 | 0.85 | 2 | 0 | 0 | 0 (none) | 26 | 10 | 573 | 0.03 | ok / ok / ok |
| `mond@rar` | baseline | 3 | 0 | 2 | 70 | 0.06 | 0.90 | 1 | 0 | 0 | 0 (none) | 26 | 2 | 663 | 0.06 | ok / ok / ok |
| `mond@simple` | baseline | 3 | 0 | 2 | 70 | 0.06 | 0.89 | 1 | 0 | 0 | 0 (none) | 26 | 2 | 663 | 0.06 | ok / ok / ok |
| `eds` | baseline | 1 (1 †) | 0 | 6 | 68 | 0.06 | 0.60 | 2 | 0 | 0 | 0 (none) | 26 | 10 | 590 | 0.00 | ok / ok / ok |
| `binyamin-at-tabulated@headline` | baseline | 3 | 0 | 3 | 69 | 0.05 | 0.69 | 0 | 0 | 2 | 0 (none) | 82 | 405 | 2040 | 0.01 | ok / ok / n/a |
| `binyamin-at-tabulated@locv4` | baseline | 3 | 0 | 3 | 69 | 0.05 | 0.68 | 0 | 0 | 2 | 0 (none) | 82 | 405 | 2040 | 0.01 | ok / ok / n/a |
| `binyamin-at-tabulated@c3` | baseline | 3 | 0 | 3 | 69 | 0.05 | 0.67 | 0 | 0 | 2 | 0 (none) | 82 | 405 | 2040 | 0.01 | ok / ok / n/a |
| `dirac` | baseline | 3 | 1 | 2 | 69 | 0.05 | 0.65 | 0 | 0 | 0 | 3 (alpha, c, m_e) | 20 | 0 | 573 | 0.11 | ok / ok / ok |
| `bohr` | baseline | 1 | 1 | 4 | 69 | 0.04 | 0.46 | 0 | 0 | 0 | 3 (alpha, c, m_e) | 14 | 0 | 443 | 0.10 | ok / ok / ok |
| `regge-pole` | baseline | 1 | 0 | 2 | 72 | 0.03 | 0.69 | 5 | 0 | 0 | 2 (c, m_p) | 26 | 14 | 823 | 0.16 | ok / ok / ok |
| `hafstad-teller` | baseline | 1 | 0 | 0 | 74 | 0.01 | 0.98 | 2 | 0 | 0 | 0 (none) | 26 | 6 | 814 | 0.00 | ok / ok / n/a |
| `parton-model@colour` | baseline | 0 | 0 | 1 | 74 | 0.01 | 0.77 | 0 | 0 | 4 | 0 (none) | 24 | 63 | 762 | 0.00 | ok / ok / ok |
| `parton-model@colourless` | baseline | 0 | 0 | 1 | 74 | 0.00 | 0.14 | 0 | 0 | 4 | 0 (none) | 24 | 63 | 762 | 0.00 | ok / ok / ok |
| `lookup` | control | 55 (12 null) | 0 | 12 | 8 | 0.83 | 0.93 | 0 | 0 | 0 | 0 (none) | 20 | 141517 | 78034 | 0.04 | ok / **FAIL** / **FAIL** |
| `lookup-smart` | control | 55 (12 null) | 0 | 12 | 8 | 0.83 | 0.93 | 0 | 0 | 0 | 5 (G, c, e, hbar, k_B) | 67 | 263293 | 138670 | 0.02 | ok / ok / ok |
| `noise` | control | 0 | 0 | 75 | 0 | 0.02 | 0.02 | 0 | 0 | 0 | 0 (none) | 45 | 0 | 885 | 0.00 | ok / **FAIL** / **FAIL** |

Reading the columns:

- **pass** counts verdicts. In brackets, how many of them carry less weight than they seem to: *null* tests, where answering zero to every question passes; † passes, where a parameter was fitted on the eval's own data; ‡ passes, which depend on or are no sharper than the uncertainty of the theory's own fitted parameters.
- **partial** means the theory answered only some of an eval's points and is consistent with those; it is not a pass, and skill is scaled by the fraction covered.
- **skill** is the fraction of the distance from knowing nothing (0) to the data's own precision (1) that a theory covers, measured in decades of root-mean-square misfit. A missing prediction counts as 0 in *all evals* and is left out of *attempted*. FAIL with high skill means close, but not at the precision of the measurement.
- **free params** are fitted by the harness on train evals only; **per-object params** are fitted inside an eval (one set per galaxy, for example).
- **fixed inputs** are numbers the theory declares and does not fit (measured masses, chosen integers). They are visible in its manifest and their digits are counted.
- **measured constants used** is observed by perturbing each constant and watching the answers.
- **typed digits** counts the significant digits of numeric literals in everything the theory can read of its own files, plus the numbers in its manifest. A memorised table needs about as many as the data it reproduces, unless it encodes them; the next two columns catch that.
- **bits explained / bit of theory** divides the information in the data a theory reproduces (passed evals only) by the compressed size of its source plus 32 bits per fitted parameter. It is several times lower for a table than for the reference, and grows with every eval a theory passes without new code.
- **probes** are described in docs/INTEGRITY.md.

## Results by eval

Each cell: verdict and skill. `–` means the theory makes no prediction. (open) marks a declared open problem that the reference does not pass; (weak) marks an eval that random numbers pass about one time in twenty. † means a parameter of the theory was fitted on this eval's own data because no train eval constrains it: the verdict then tests less than it appears to. ‡ means the verdict depends on the uncertainty of the theory's own fitted parameters: either it fails as a point prediction and passes only when that uncertainty is allowed for (at most three times the data's uncertainty is honoured), or its prediction is more than three times vaguer than the data. Skill is charged for the width.

### atomic

| eval | split | points | `standard` | `claude-medium@elastic` | `claude-medium@capillary` | `claude-medium@capillary-simple` | `binyamin-at@areal` | `binyamin-at@isotropic` | `claude-medium@river` | `einstein-aether` | `brans-dicke` | `nordstrom` | `bethe-weizsacker` | `wcdm` | `newton` | `milne` | `mond@rar` | `mond@simple` | `eds` | `binyamin-at-tabulated@headline` | `binyamin-at-tabulated@locv4` | `binyamin-at-tabulated@c3` | `dirac` | `bohr` | `regge-pole` | `hafstad-teller` | `parton-model@colour` | `parton-model@colourless` | `lookup` | `lookup-smart` | `noise` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `helium-like-ground-state` | test | 5 | PASS 1.00 | – | – | – | FAIL 0.64 | FAIL 0.64 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `helium-like-n2-levels` | test | 24 | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `hydrogen-fine-structure` | test | 9 | PASS 1.00 | – | – | – | FAIL 0.00 | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | FAIL 0.00 | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `hydrogen-gross-structure` | test | 27 | PASS 1.00 | – | – | – | FAIL 0.82 | FAIL 0.82 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `hydrogen-lamb-shift` | test | 7 | PASS 1.00 | – | – | – | FAIL 0.00 | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.00 | FAIL 0.00 | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `hydrogen-levels-ppb` | test | 27 | PASS 1.00 | – | – | – | FAIL 0.36 | FAIL 0.36 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.62 | FAIL 0.55 | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `hydrogenlike-ions-ground-state` | test | 6 | PASS 1.00 | – | – | – | FAIL 0.88 | FAIL 0.88 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | FAIL 0.91 | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `ionization-energies-h-to-c` | test | 21 | PASS 1.00 | – | – | – | PART 0.52 (52% of points) | PART 0.52 (52% of points) | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PART 0.29 (29% of points) | PART 0.29 (29% of points) | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |

### cosmology

| eval | split | points | `standard` | `claude-medium@elastic` | `claude-medium@capillary` | `claude-medium@capillary-simple` | `binyamin-at@areal` | `binyamin-at@isotropic` | `claude-medium@river` | `einstein-aether` | `brans-dicke` | `nordstrom` | `bethe-weizsacker` | `wcdm` | `newton` | `milne` | `mond@rar` | `mond@simple` | `eds` | `binyamin-at-tabulated@headline` | `binyamin-at-tabulated@locv4` | `binyamin-at-tabulated@c3` | `dirac` | `bohr` | `regge-pole` | `hafstad-teller` | `parton-model@colour` | `parton-model@colourless` | `lookup` | `lookup-smart` | `noise` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `bao-desi-dr2` | test | 13 | PASS 0.92 | PASS 0.92 | FAIL 0.40 | FAIL 0.40 | FAIL 0.56 | FAIL 0.56 | PASS 0.92 | – | – | – | – | PASS 0.92 | – | FAIL 0.59 | – | – | FAIL 0.48 | – | – | – | – | – | – | – | – | – | PASS 0.94 | PASS 0.94 | FAIL 0.00 |
| `bao-sdss` | train | 13 | PASS 1.00 | PASS 1.00 | FAIL 0.43 | FAIL 0.43 | FAIL 0.65 | FAIL 0.65 | PASS 1.00 | – | – | – | – | PASS 1.00 | – | FAIL 0.68 | – | – | FAIL 0.55 | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.04 |
| `cmb-acoustic-scale` | test | 1 | PASS‡ 0.57 | – | – | – | – | – | – | – | – | – | – | FAIL 0.43 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.02 |
| `cosmic-chronometers` | test | 15 | PASS 1.00 | PASS† 1.00 | PASS† 0.81 | PASS† 0.81 | PASS† 0.98 | PASS† 0.98 | PASS† 1.00 | – | – | – | – | PASS 1.00 | – | PASS† 0.98 | – | – | FAIL† 0.45 | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `h0-distance-ladder` (open) | test | 2 | FAIL 0.64 | PASS† 1.00 | PASS† 1.00 | PASS† 1.00 | PASS† 1.00 | PASS† 1.00 | PASS† 1.00 | – | – | – | – | FAIL 0.53 | – | PASS† 1.00 | – | – | PASS† 0.85 | – | – | – | – | – | – | – | – | – | FAIL 0.67 | FAIL 0.67 | FAIL 0.20 |
| `sn-des-dovekie` | test | 18 | PASS 0.99 | PASS 0.99 | FAIL 0.64 | FAIL 0.64 | FAIL 0.90 | FAIL 0.90 | PASS 0.99 | – | – | – | – | PASS 0.99 | – | FAIL 0.90 | – | – | FAIL 0.58 | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `sn-pantheon-plus` | train | 25 | PASS 0.94 | PASS 0.94 | FAIL 0.70 | FAIL 0.70 | FAIL 0.86 | FAIL 0.86 | PASS 0.94 | – | – | – | – | PASS 0.95 | – | FAIL 0.86 | – | – | FAIL 0.63 | – | – | – | – | – | – | – | – | – | PASS 0.94 | PASS 0.94 | FAIL 0.00 |
| `sn-union3` | test | 22 | PASS 0.97 | PASS 0.97 | FAIL 0.69 | FAIL 0.69 | FAIL 0.90 | FAIL 0.90 | PASS 0.97 | – | – | – | – | PASS 0.99 | – | PASS 0.93 | – | – | FAIL 0.67 | – | – | – | – | – | – | – | – | – | PASS 0.98 | PASS 0.98 | FAIL 0.00 |

### galaxies

| eval | split | points | `standard` | `claude-medium@elastic` | `claude-medium@capillary` | `claude-medium@capillary-simple` | `binyamin-at@areal` | `binyamin-at@isotropic` | `claude-medium@river` | `einstein-aether` | `brans-dicke` | `nordstrom` | `bethe-weizsacker` | `wcdm` | `newton` | `milne` | `mond@rar` | `mond@simple` | `eds` | `binyamin-at-tabulated@headline` | `binyamin-at-tabulated@locv4` | `binyamin-at-tabulated@c3` | `dirac` | `bohr` | `regge-pole` | `hafstad-teller` | `parton-model@colour` | `parton-model@colourless` | `lookup` | `lookup-smart` | `noise` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gama-lensing-rar` | test | 15 | – | – | PASS 0.92 | PASS 0.92 | – | – | FAIL 0.08 | – | – | – | – | – | – | – | PASS 0.92 | PASS 0.92 | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.00 |
| `kids-lensing-rar` (open) | test | 7 | – | – | FAIL 0.69 | FAIL 0.69 | – | – | FAIL 0.07 | – | – | – | – | – | – | – | FAIL 0.69 | FAIL 0.69 | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.00 |
| `sparc-btfr` | test | 61 | – | – | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | FAIL 0.45 | – | – | – | – | – | FAIL 0.45 | – | PASS 1.00 | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.03 |
| `sparc-rar` | train | 14 | – | – | PASS 1.00 | PASS 1.00 | – | – | FAIL 0.27 | – | – | – | – | – | FAIL 0.27 | – | PASS 1.00 | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.00 |
| `sparc-rotation-curves` (open) | test | 1299 | FAIL 0.99 | – | FAIL 0.87 | FAIL 0.86 | FAIL 0.65 | FAIL 0.65 | FAIL 0.47 | – | – | – | – | – | FAIL 0.47 | – | FAIL 0.87 | FAIL 0.86 | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.00 |

### lab

| eval | split | points | `standard` | `claude-medium@elastic` | `claude-medium@capillary` | `claude-medium@capillary-simple` | `binyamin-at@areal` | `binyamin-at@isotropic` | `claude-medium@river` | `einstein-aether` | `brans-dicke` | `nordstrom` | `bethe-weizsacker` | `wcdm` | `newton` | `milne` | `mond@rar` | `mond@simple` | `eds` | `binyamin-at-tabulated@headline` | `binyamin-at-tabulated@locv4` | `binyamin-at-tabulated@c3` | `dirac` | `bohr` | `regge-pole` | `hafstad-teller` | `parton-model@colour` | `parton-model@colourless` | `lookup` | `lookup-smart` | `noise` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `aging-glycerol-176k-184k` (open) | test | 30 | FAIL 0.74 | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.46 | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.74 | FAIL 0.74 | FAIL 0.00 |
| `aging-glycerol-180k` (open) | train | 30 | FAIL 0.77 | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.46 | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.77 | FAIL 0.77 | FAIL 0.03 |
| `dielectric-viscosity-coupling` | test | 22 | PASS 0.99 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 0.99 | PASS 0.99 | FAIL 0.03 |
| `shear-spectrum-5ppe` (open) | test | 453 | FAIL 0.88 | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.40 | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.88 | FAIL 0.88 | FAIL 0.00 |
| `shear-spectrum-dc704` | train | 586 | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.38 | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |

### nuclear

| eval | split | points | `standard` | `claude-medium@elastic` | `claude-medium@capillary` | `claude-medium@capillary-simple` | `binyamin-at@areal` | `binyamin-at@isotropic` | `claude-medium@river` | `einstein-aether` | `brans-dicke` | `nordstrom` | `bethe-weizsacker` | `wcdm` | `newton` | `milne` | `mond@rar` | `mond@simple` | `eds` | `binyamin-at-tabulated@headline` | `binyamin-at-tabulated@locv4` | `binyamin-at-tabulated@c3` | `dirac` | `bohr` | `regge-pole` | `hafstad-teller` | `parton-model@colour` | `parton-model@colourless` | `lookup` | `lookup-smart` | `noise` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `alpha-conjugate-binding` | test | 10 | PASS 0.97 | – | – | – | – | – | – | – | – | – | PASS 1.00 | – | – | – | – | – | – | FAIL 0.65 | FAIL 0.61 | FAIL 0.57 | – | – | – | PASS 0.98 | – | – | PASS 0.97 | PASS 0.97 | FAIL 0.00 |
| `alpha-conjugate-charge-radius` | test | 9 | PASS 0.92 | – | – | – | – | – | – | – | – | – | FAIL 0.71 | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | – | – | – | – | – | PASS 0.92 | PASS 0.92 | FAIL 0.00 |
| `charge-radius-extrapolation` | test | 124 | PASS 1.00 | – | – | – | – | – | – | – | – | – | FAIL 0.95 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `charge-radius-holdout` | test | 262 | PASS 1.00 | – | – | – | – | – | – | – | – | – | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `charge-radius-holdout-fine` (open) | test | 262 | FAIL 0.81 | – | – | – | – | – | – | – | – | – | FAIL 0.71 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.81 | FAIL 0.81 | FAIL 0.00 |
| `charge-radius-train` | train | 233 | PASS 1.00 | – | – | – | – | – | – | – | – | – | PASS 0.99 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `few-nucleon-binding` (open) | test | 4 | FAIL 0.23 | – | – | – | – | – | – | – | – | – | FAIL 0.36 | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | – | – | – | – | – | FAIL 0.23 | FAIL 0.23 | FAIL 0.00 |
| `few-nucleon-charge-radius` (open) | test | 4 | FAIL 0.44 | – | – | – | – | – | – | – | – | – | FAIL 0.26 | – | – | – | – | – | – | PASS 0.85 | PASS 0.85 | PASS 0.85 | – | – | – | – | – | – | FAIL 0.44 | FAIL 0.44 | FAIL 0.00 |
| `first-2plus-energy` (open) | test | 619 | FAIL 0.12 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.12 | FAIL 0.12 | FAIL 0.02 |
| `light-nuclei-binding` (open) | test | 47 | FAIL 0.46 | – | – | – | – | – | – | – | – | – | FAIL 0.60 | – | – | – | – | – | – | FAIL 0.18 (21% of points) | FAIL 0.18 (21% of points) | FAIL 0.18 (21% of points) | – | – | – | – | – | – | FAIL 0.46 | FAIL 0.46 | FAIL 0.00 |
| `light-nuclei-charge-radius` (open) | test | 18 | FAIL 0.60 | – | – | – | – | – | – | – | – | – | FAIL 0.41 | – | – | – | – | – | – | FAIL 0.45 (56% of points) | FAIL 0.45 (56% of points) | FAIL 0.45 (56% of points) | – | – | – | – | – | – | FAIL 0.60 | FAIL 0.60 | FAIL 0.00 |
| `np-total-cross-section` | test | 30 | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `nuclear-binding-extrapolation` (open) | test | 468 | FAIL 0.91 | – | – | – | – | – | – | – | – | – | FAIL 0.70 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.92 | FAIL 0.92 | FAIL 0.00 |
| `nuclear-binding-holdout` | test | 710 | PASS 1.00 | – | – | – | – | – | – | – | – | – | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `nuclear-binding-holdout-fine` (open) | test | 710 | FAIL 0.81 | – | – | – | – | – | – | – | – | – | FAIL 0.78 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.81 | FAIL 0.81 | FAIL 0.00 |
| `nuclear-binding-train` | train | 663 | PASS 1.00 | – | – | – | – | – | – | – | – | – | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |

### particle

| eval | split | points | `standard` | `claude-medium@elastic` | `claude-medium@capillary` | `claude-medium@capillary-simple` | `binyamin-at@areal` | `binyamin-at@isotropic` | `claude-medium@river` | `einstein-aether` | `brans-dicke` | `nordstrom` | `bethe-weizsacker` | `wcdm` | `newton` | `milne` | `mond@rar` | `mond@simple` | `eds` | `binyamin-at-tabulated@headline` | `binyamin-at-tabulated@locv4` | `binyamin-at-tabulated@c3` | `dirac` | `bohr` | `regge-pole` | `hafstad-teller` | `parton-model@colour` | `parton-model@colourless` | `lookup` | `lookup-smart` | `noise` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `alphas-aleph-lep` | test | 8 | PASS 0.99 | – | – | – | FAIL 0.00 | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `alphas-atlas-teec-13tev` | train | 10 | PASS 1.00 | – | – | – | FAIL 0.00 | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `alphas-atlas-teec-8tev` | test | 6 | PASS 1.00 | – | – | – | FAIL 0.00 | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `charged-pion-mass` (open) | test | 1 | – | – | – | – | FAIL 0.42 | FAIL 0.42 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.00 |
| `higgs-mass` | train | 3 | PASS 0.98 | – | – | – | FAIL 0.61 | FAIL 0.61 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 0.98 | PASS 0.98 | FAIL 0.00 |
| `r-ratio-continuum` | test | 175 | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.77 | FAIL 0.14 | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `sigma-tot-pbarp-colliders` | test | 9 | PASS 0.93 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.65 | – | – | – | PASS 0.98 | PASS 0.98 | FAIL 0.00 |
| `sigma-tot-pp-lhc` | test | 10 | PASS 0.80 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.42 | – | – | – | PASS 0.92 | PASS 0.92 | FAIL 0.00 |
| `sigma-tot-pp-pbarp-below-100gev` | train | 154 | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |

### preferred-frame

| eval | split | points | `standard` | `claude-medium@elastic` | `claude-medium@capillary` | `claude-medium@capillary-simple` | `binyamin-at@areal` | `binyamin-at@isotropic` | `claude-medium@river` | `einstein-aether` | `brans-dicke` | `nordstrom` | `bethe-weizsacker` | `wcdm` | `newton` | `milne` | `mond@rar` | `mond@simple` | `eds` | `binyamin-at-tabulated@headline` | `binyamin-at-tabulated@locv4` | `binyamin-at-tabulated@c3` | `dirac` | `bohr` | `regge-pole` | `hafstad-teller` | `parton-model@colour` | `parton-model@colourless` | `lookup` | `lookup-smart` | `noise` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `alpha1-binary-pulsar` (null test) | test | 1 | PASS 1.00 | PASS 1.00 | – | – | – | – | – | PASS† 1.00 | PASS 1.00 | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.02 |
| `alpha1-lunar-laser-ranging` (null test) | test | 1 | PASS 1.00 | PASS 1.00 | – | – | – | – | – | PASS† 1.00 | PASS 1.00 | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.02 |
| `alpha2-millisecond-pulsars` (null test) | test | 1 | PASS 1.00 | PASS 1.00 | – | – | – | – | – | PASS† 1.00 | PASS 1.00 | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `alpha2-solar-spin-alignment` (null test) | test | 1 | PASS 1.00 | PASS 1.00 | – | – | – | – | – | PASS† 1.00 | PASS 1.00 | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `alpha3-pulsar-spin-down` (null test) | test | 1 | PASS 1.00 | PASS 1.00 | – | – | – | – | – | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `xi-millisecond-pulsars` (null test) | test | 1 | PASS 1.00 | PASS 1.00 | – | – | – | – | – | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.06 |

### solar

| eval | split | points | `standard` | `claude-medium@elastic` | `claude-medium@capillary` | `claude-medium@capillary-simple` | `binyamin-at@areal` | `binyamin-at@isotropic` | `claude-medium@river` | `einstein-aether` | `brans-dicke` | `nordstrom` | `bethe-weizsacker` | `wcdm` | `newton` | `milne` | `mond@rar` | `mond@simple` | `eds` | `binyamin-at-tabulated@headline` | `binyamin-at-tabulated@locv4` | `binyamin-at-tabulated@c3` | `dirac` | `bohr` | `regge-pole` | `hafstad-teller` | `parton-model@colour` | `parton-model@colourless` | `lookup` | `lookup-smart` | `noise` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `gpb-frame-dragging` (weak) | test | 1 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | – | FAIL 0.00 | PASS† 1.00 | PASS† 1.00 | FAIL 0.00 | – | – | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `gpb-geodetic` | test | 1 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS† 1.00 | FAIL 0.00 | – | – | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `gravitational-redshift` | test | 2 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | – | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.10 |
| `light-deflection-vlbi` | test | 3 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS† 1.00 | FAIL 0.00 | – | – | FAIL 0.08 | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `light-speed-isotropy` (null test) | test | 2 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | – | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `mercury-perihelion` | test | 1 | PASS 1.00 | PASS 1.00 | PASS 1.00 | FAIL 0.33 | PASS 1.00 | FAIL 0.11 | PASS 1.00 | PASS 1.00 | PASS† 1.00 | FAIL 0.00 | – | – | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `nordtvedt-llr` (null test) | test | 1 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | – | – | PASS† 1.00 | PASS† 1.00 | PASS 1.00 | – | – | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `photon-dispersion-grb` (null test) | test | 4 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | – | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | – | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `planetary-perihelia` | test | 5 | PASS 1.00 | PASS 1.00 | PASS 1.00 | FAIL 0.00 | PASS 1.00 | FAIL 0.11 | PASS 1.00 | PASS 1.00 | PASS† 1.00 | FAIL 0.00 | – | – | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `shapiro-cassini` | test | 1 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS† 1.00 | FAIL 0.00 | – | – | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `time-dilation-ives-stilwell` | test | 2 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | – | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `weak-equivalence` (null test) | test | 2 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | – | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.04 |

### strong

| eval | split | points | `standard` | `claude-medium@elastic` | `claude-medium@capillary` | `claude-medium@capillary-simple` | `binyamin-at@areal` | `binyamin-at@isotropic` | `claude-medium@river` | `einstein-aether` | `brans-dicke` | `nordstrom` | `bethe-weizsacker` | `wcdm` | `newton` | `milne` | `mond@rar` | `mond@simple` | `eds` | `binyamin-at-tabulated@headline` | `binyamin-at-tabulated@locv4` | `binyamin-at-tabulated@c3` | `dirac` | `bohr` | `regge-pole` | `hafstad-teller` | `parton-model@colour` | `parton-model@colourless` | `lookup` | `lookup-smart` | `noise` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `double-pulsar` | test | 8 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | – | FAIL 0.23 | – | – | – | – | – | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.06 |
| `eht-shadows` | test | 2 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | FAIL 0.23 | PASS 1.00 | – | – | FAIL 0.11 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.30 |
| `gw170817-speed` (null test) | test | 1 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | PASS† 1.00 | – | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.34 |
| `gwtc3-dispersion` (null test) | test | 1 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | PASS 1.00 | – | PASS 1.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `gwtc5-polarization` | test | 1 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | FAIL 0.00 | FAIL 0.00 | – | – | – | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | PASS 1.00 | PASS 1.00 | FAIL 0.00 |
| `hulse-taylor-pulsar` | test | 5 | PASS 1.00 | PASS 1.00 | PASS 1.00 | PASS 1.00 | – | – | FAIL 0.51 | – | – | – | – | – | FAIL 0.00 | – | – | – | – | – | – | – | – | – | – | – | – | – | – | – | FAIL 0.15 |

## Notes

- `standard` refers to a library of tabulated constants (CODATA).
- `claude-medium@elastic`: no train eval constrains some parameter, so it was fitted on the test data that score cosmic-chronometers, h0-distance-ladder (no holdout there).
- `claude-medium@capillary`: no train eval constrains some parameter, so it was fitted on the test data that score cosmic-chronometers, h0-distance-ladder (no holdout there).
- `claude-medium@capillary-simple`: no train eval constrains some parameter, so it was fitted on the test data that score cosmic-chronometers, h0-distance-ladder (no holdout there).
- `binyamin-at@areal`: no train eval constrains some parameter, so it was fitted on the test data that score cosmic-chronometers, h0-distance-ladder (no holdout there).
- `binyamin-at@isotropic`: no train eval constrains some parameter, so it was fitted on the test data that score cosmic-chronometers, h0-distance-ladder (no holdout there).
- `claude-medium@river`: no train eval constrains some parameter, so it was fitted on the test data that score cosmic-chronometers, h0-distance-ladder (no holdout there).
- `einstein-aether`: no train eval constrains some parameter, so it was fitted on the test data that score alpha1-binary-pulsar, alpha1-lunar-laser-ranging, alpha2-millisecond-pulsars, alpha2-solar-spin-alignment, gpb-frame-dragging, nordtvedt-llr, gw170817-speed (no holdout there).
- `brans-dicke`: no train eval constrains some parameter, so it was fitted on the test data that score gpb-frame-dragging, gpb-geodetic, light-deflection-vlbi, mercury-perihelion, nordtvedt-llr, planetary-perihelia, shapiro-cassini (no holdout there).
- `milne`: no train eval constrains some parameter, so it was fitted on the test data that score cosmic-chronometers, h0-distance-ladder (no holdout there).
- `eds`: no train eval constrains some parameter, so it was fitted on the test data that score cosmic-chronometers, h0-distance-ladder (no holdout there).

