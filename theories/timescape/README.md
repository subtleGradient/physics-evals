# timescape

Wiltshire's timescape cosmology, from the three papers in `~/Uploads/06_arxiv-alt-cosmologies/timescape/`.
Written by Claude (context th-outsider), 2026-12-15.

## What the theory says

General relativity is not changed and no dark energy is added. The universe today is mostly voids, with
matter in walls and filaments; its average evolution (Buchert's equations) is not a Friedmann model. Clocks
in bound systems (ours) and clocks of the volume average differ in rate, by 38% today in Wiltshire's example
(gr-qc/0702082 p.37), and "cosmic acceleration is explained quantitatively ... as an apparent effect due to
quasilocal gravitational energy differences" (abstract). One number describes the late universe: the void
volume fraction today, f_v0.

## What is computed here

The dressed luminosity distance of Dam, Heinesen and Wiltshire (arXiv:1706.07236, Eqs. A3–A7), with the
f_v0 = 0.778 they fitted to the JLA supernovae. `derivations/check_printed.py` checks the implementation
against two numbers printed in that paper (p.3): the largest difference from flat ΛCDM with Ω_M = 0.365 is
0.031 mag at z = 0.372 (ours: 0.0314 at 0.372), and the two cross at z = 0.927 (ours: 0.926).

| observable | answer | status |
|---|---|---|
| supernova distance moduli (shape) | Eqs. A3–A7 | one parameter, fitted by the authors to JLA |
| time dilation of distant events | 1 + z | implied |
| BAO | **abstains** | "incorporating detailed BAO analysis into the timescape cosmology requires extraction of the BAO from galaxy clustering statistics ... matter model calibrations in the early universe must also be" redone (2412.15143 p.2) |
| H(z), absolute distances | **abstains** | no Hubble constant is printed except for the 2007 example (62.0 km/s/Mpc) |

## About the 2024 claim, and why there is no new eval for it

Seifert et al. (arXiv:2412.15143) report "very strong evidence (ln B > 5) in favour of timescape over ΛCDM"
from Pantheon+. That number cannot be posed here as a theory-agnostic eval: it is a Bayes factor between two
named models, computed from the light-curve parameters of individual supernovae with the authors' own
standardisation (the Tripp relation fitted together with the cosmology, without the bias corrections that
Pantheon+ derives from ΛCDM simulations). The repository's supernova evals use the published Pantheon+
distance moduli and covariance, which contain those corrections. The theory-agnostic version of the
comparison is therefore the existing evals: this row and `lambda-cdm` answer the same questions on the same
reduction, and the scoreboard shows both. Pantheon+ is not counted a second time.

**Last run (2026-12-15, no probes), χ²/dof on the binned supernova evals, timescape against flat ΛCDM
(`lambda-cdm`):** Pantheon+ nodes 1.88 against 1.64; DES Dovekie nodes 1.20 against 1.14; DES-SN5YR nodes 1.28
against 1.86; Union3 nodes 1.08 against 1.41. All eight are passes. Neither model is preferred across the
four compilations, with one shape parameter each (f_v0 fitted to JLA in 2017; Ω_m fitted to these data).

**The same number as published and as refitted here** (`derivations/refit_here.py`, output in
`derivations/refit_here.out`). ΛCDM's numbers on this board are refitted in this repository to the counted
evals and its cells are flagged in-sample; this row is scored with a number printed in 2017. So that the
two treatments can be compared, the pack's fitting rule was applied to this row too. The row's answers are
**not** changed: it stays as published.

| f_v0 | Pantheon+ nodes (19) | DES Dovekie nodes (19) | DES-SN5YR nodes (19) | Union3 nodes (21) |
|---|---|---|---|---|
| 0.778, as published in 2017 (out of sample for DES; the row's answer) | χ² 35.7 | 22.7 | 24.3 | 22.6 |
| 0.856, refitted here on the two counted evals (in-sample there) | 31.7 | 18.1 | 24.6 | 25.3 |
| flat ΛCDM with Ω_m refitted here (`lambda-cdm`, in-sample on the first two) | 31.1 | 21.7 | 35.4 | 29.5 |

Read across: with a number fixed before the DES supernovae existed, timescape passes every supernova eval,
which no ΛCDM cell on the board can say of itself; refitted on the same terms as ΛCDM it is level with it
on Pantheon+ and better on the three others. The refitted value, 0.856, is far from the authors' own fits
(0.778 on JLA, 0.737 ± 0.029 on Pantheon+ with their standardisation), which says that the binned, bias-corrected
distances used here and the authors' light-curve-level analysis do not see the same curve.

**What is honest to say.** On the published Pantheon+ and DES reductions timescape with the JLA value of
f_v0 can be compared with flat ΛCDM by χ², as above; that comparison uses a
reduction the timescape authors contest, and their own analysis uses a reduction the Pantheon+ authors would
contest. The repository cannot settle which reduction is right. The BAO and CMB evals, where ΛCDM is
strongest, are not answered by this row.

## Who is favoured by this row existing

Nobody in particular on the supernova evals (two one-parameter curves 0.03 mag apart). ΛCDM gains by the
abstentions: the row covers 2 of the cosmology pack's observables.
