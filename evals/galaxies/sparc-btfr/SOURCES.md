# sparc-btfr: sources and choices

## Files

All under `~/Uploads/16_datasets-cosmology-galaxies/cosmology/sparc/`:

| file | columns used |
|---|---|
| `BTFR_Lelli2019.mrt` (data file of Lelli, McGaugh, Schombert, Desmond & Katz 2019, MNRAS 484, 3267) | log(Mb), e_log(Mb), Vf, e_Vf |
| `Rotmod_LTG.zip` (Lelli, McGaugh & Schombert 2016) | last row of each galaxy: Rad, Vgas, Vdisk, Vbul |
| `SPARC_Lelli2016c.mrt`, `Bulges.mrt` | L[3.6], MHI, L_bulge (stellar mass fraction); row order (the split) |

## How `data/btfr.txt` is made

`python3 evals/galaxies/sparc-btfr/extract.py` copies numbers without converting them.  Of the 153 galaxies
in the 2019 table, 123 have a flat velocity (Vf > 0); the 61 of them at odd (0-based) rows of SPARC
Table 1 are used (the even rows are the train half of sparc-rar).

`eval.py` converts: M_bar = 10^log(Mb) M_sun; r = Rad of the outermost rotation-curve point;
g_bar = (Vgas|Vgas| + 0.5 Vdisk^2 + 0.7 Vbul^2) / Rad at that point; z = 0.  The observable is log10 Vf.

## What is asked

`galaxy.outer_circular_velocity(M_bar, r, g_bar, z)`.  The published Vf is an average over the flat
outer part of the curve; the question is asked at the outermost radius.  g_bar is supplied because
at these radii the Newtonian acceleration of a disc is larger than G M_bar / r^2 (median ratio 1.18 in
this sample): a theory that needs the local acceleration gets the measured one, a theory that
predicts an asymptotic velocity from the mass alone uses M_bar.

## Uncertainties

- e_Vf as published, converted to dex.
- e_log(Mb) as published (mean 0.17 dex), carried to log V with the slope of the relation in these
  61 galaxies, d log V / d log M = 0.273 (orthogonal-distance straight-line fit with both published
  errors, done in `eval.py` at load; no theory enters).  The table header says only "mean error on
  log(Mb)"; the paper, which is not in Uploads, describes what it contains (as I recall: distance,
  photometry and a mass-to-light scatter).
- A fully correlated term for the common normalisation of the stellar mass scale: 0.1 dex (SPARC
  paper Sect. 5.1: population-synthesis models give 0.4 to 0.6 at 3.6 micron) times each galaxy's
  stellar mass fraction times the slope; at most 0.026 dex in log V.
- No intrinsic scatter is added.

Median total error per galaxy: 0.058 dex in log V.  The best theories reach chi2 per point of about
0.9, so the published errors are, if anything, generous.

## Judgment calls

- The baryonic masses assume M/L = 0.5 at 3.6 micron (note 1 of the table), gas = 1.33 MHI.
- Using the outermost point for r and g_bar, while Vf averages several outer points, is exact only if
  the curve is flat there, which is the selection criterion for having a Vf at all.
- These galaxies are also in sparc-rotation-curves (their outermost points).  The two evals are not
  independent; this one isolates the flat part and the mass scaling, with the published error budget.
- Distances are the SPARC ones (partly Hubble flow with H0 = 73 km/s/Mpc); M_bar scales as D^2.

## The preregistered prediction PR-001 (Binyamin's zero point)

The earlier audit of the asymmetric-tensor repository froze this rule before SPARC was on the machine
(`~/Uploads/02_asymmetric-tensor-repo/asymmetric-tensor/empirical/prereg/registry.jsonl`, entry
`"id": "PR-001"`, claim CO-024):

> statement: "Baryonic Tully-Fisher relation with slope exactly 4 and zero-point fixed by
> a_0 = c H0/(2 pi): M_bar = A v_flat^4 with A = 1/(G a_0). For the sources' own H0 = 71.4 km/s/Mpc
> (R_h0 = 4200 Mpc), A = 68.2 M_sun (km/s)^-4. No adjustable quantity."
>
> decision_rule: "FAIL if the zero-point fitted to SPARC galaxies with slope fixed at 4 (gas mass x
> 1.33, stellar M/L = 0.5 at 3.6 micron) satisfies |log10(A_obs / 68.2)| > 0.11."

Two facts, both true:

1. **By its own frozen rule PR-001 fails.**  Fitting A at slope 4 to all 123 galaxies of
   `BTFR_Lelli2019.mrt` with a flat velocity (log A = log Mb - 4 log Vf, weighted by the published errors)
   gives A = 46.7 +- 1.8 M_sun (km/s)^-4 (median 49.1), so log10(A_obs / 68.2) = -0.165 (median -0.143),
   outside the +-0.11 band.
2. **This eval nevertheless scores binyamin-at as a pass** (chi2 = 55.5 for 61 galaxies; 81.0 without the
   common-mode M/L term, p = 0.04).  The mean offset of the 61 test galaxies from his relation is
   +0.029 dex in log V, about four times its statistical error, but the eval treats the 0.1 dex
   uncertainty of the stellar mass scale as a one-sigma Gaussian common to all galaxies (worth about
   0.02 dex in log V), and a chi-squared over 61 points with 0.06 dex errors each is blunt against a
   coherent offset of 0.03 dex.  The preregistered rule treated the same 0.1 dex as a hard limit.

## Reference

`mond@rar` with a0 from the train half.  The standard theory does not answer: a Tully-Fisher
zero point in LambdaCDM needs a galaxy-formation model (abundance matching), which is not implemented.
