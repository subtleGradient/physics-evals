# sparc-rotation-curves: sources and choices

## Files

All under `~/Uploads/16_datasets-cosmology-galaxies/cosmology/sparc/`:

| file | columns used |
|---|---|
| `SPARC_Lelli2016c.mrt` (Table 1 of Lelli, McGaugh & Schombert 2016, arXiv:1606.09251) | D, e_D, f_D, Inc, e_Inc, L[3.6], MHI, Q |
| `Rotmod_LTG.zip` | Rad, Vobs, errV, Vgas, Vdisk, Vbul (M/L = 1; Vgas includes helium) |
| `Bulges.mrt` | bulge luminosity at 3.6 micron |

Paper text: `~/Uploads/12_reference-pdfs-papers-books/reference-pdfs/galaxies-cosmology/1606.09251.pdf`.

## How `data/` is made

`python3 evals/galaxies/sparc-rotation-curves/extract.py` copies numbers without converting them.

1. Galaxies with Q < 3 and Inc >= 30 deg (153 of 175), then the odd (0-based) rows of Table 1: 75
   galaxies.  The even rows are the train half used by sparc-rar.
2. Points with errV/Vobs < 0.1 and positive Newtonian baryonic acceleration at M/L = 0.5, 0.7 (the cuts
   of the radial-acceleration-relation analysis): 1311 of 1531 points.
3. Galaxies left with fewer than 5 points are dropped (8 galaxies, 12 points: D512-2, F565-V2, F568-V1,
   UGC05750, UGC07232, UGC07577, UGC07866, UGC09992).  Result: 67 galaxies, 1299 points.

`eval.py` converts: kpc and M_sun from astropy (M_sun = nominal G M_sun / the harness G), gas mass
= 1.33 MHI, disc luminosity = L[3.6] - L_bulge, component accelerations g = V|V|/R.

## Error model

sigma^2 = errV^2 + (0.05 Vobs)^2 per point, plus five nuisance parameters per galaxy with Gaussian
priors and one common to all galaxies, the same for every theory:

| nuisance | prior width | source |
|---|---|---|
| ln(distance) | e_D / D from Table 1 (median 14 per cent) | catalogue |
| inclination | e_Inc from Table 1 (median 3 deg) | catalogue; Vobs scales as sin(i0)/sin(i) (Sect. 3.2) |
| ln(M/L disc), ln(M/L bulge), per galaxy | 0.1 dex each, centred on 0.5 and 0.7 | Sect. 5.1: "nearly constant in the NIR (within ~0.1 dex)"; Sect. 5.3.2: scatter "of ~0.1 dex" |
| ln(gas mass), per galaxy | 10 per cent | Sect. 4.2: "typical errors of 10% on MHI and RHI due to flux calibration" |
| ln(M/L), common to all galaxies | 0.1 dex | Sect. 5.1: population-synthesis models give 0.4 to 0.6 at 3.6 micron |

errV is, by the paper's own description (Sect. 3.2, Eq. 1), the difference between the approaching and
receding sides added to the formal fit error; "it does not include ... systematic errors due the
assumed inclination".

How the profile is computed is described in the docstring of `eval.py`.  It is one Gauss-Newton step
per galaxy followed by an exact evaluation, so the reported chi-squared is an upper bound on the fully
profiled one; for theories close to the data the bound is tight (three iterations change the total by
about 1 per cent for MOND).  For theories far from the data (Newton) it is loose, and they fail anyway.

## The error floor: 3 per cent, set without reference to any theory

No theory fits these curves within errV alone, and errV alone is too small by the data's own
standard: a cubic polynomial in ln R fitted to each galaxy's Vobs (four free coefficients per galaxy,
no physics) has chi2/dof = 3.8 with errV only; it needs a floor of about 2 per cent to reach 1, a
quadratic needs 3 per cent.  On top of that come effects that are smooth in radius and that no theory
of gravity is responsible for: non-circular motions, warps, disc thickness, radial gradients of M/L,
pressure support.  Their size cannot be read off the data without a theory, so they are NOT put into
the floor: the floor is 3 per cent, the larger of the two theory-free numbers above.  The sensitivity,
on these 67 galaxies (MOND with a0 = 1.2e-10 m/s^2; chi2 per point):

| floor | NFW halo, 2 parameters per galaxy | MOND (rar) | MOND (simple) | Newton, baryons only |
|---|---|---|---|---|
| 0 | 4.0 | 9.6 | 10.6 | 288 |
| 2 % | 1.46 | 3.4 | 3.7 | 48 |
| **3 %** | **1.06** (p = 1e-5 with 1165 dof, fails) | **2.1** (fails) | 2.3 | 27 |
| 5 % | 0.62 (passes) | 1.17 (p = 1e-5, fails) | 1.20 | 12.5 |
| 7 % | 0.41 | 0.79 (passes) | 0.80 | 7.8 |
| 10 % | 0.24 | 0.51 | 0.51 | 4.4 |

History of this choice: the first version of this eval used 5 per cent, the smallest round value at
which the halo fit passes, "chosen knowing this table".  An independent review pointed out that a
tolerance chosen so that one theory passes and another fails is not a test of either.  At 3 per cent
nothing implemented passes, and the eval is declared an open problem (reference: null).  A fitted
halo per galaxy is about twice as close to the data as a law with no per-galaxy freedom; MOND's
misfit is concentrated in a few dwarfs (IC 2574, UGC 731, DDO 168, D631-7) while its median galaxy has
chi2 per point near the halo fit's.  Both would pass at 7 per cent.  Read this eval through the
distance D and the skill.

## Other judgment calls

- Per-galaxy theory parameters (scope: object, names starting `halo_` or `galaxy_`) are fitted
  inside their declared prior range with the nuisances profiled at every step, and reported through
  `k_local` (134 for the NFW halo).  The fit is a 6 x 6 scan followed by bounded least squares from the
  two best points; a better optimiser could only lower the chi-squared of such theories.
- The common M/L shift is profiled by one joint Gauss-Newton step after the per-galaxy fits; for halo
  theories the halo parameters are not refitted at the shifted M/L (upper bound again).
- The train eval fixes M/L = 0.5 and this one allows a common shift.  For MOND with a0 from the train
  eval the joint step does not lower the chi-squared (rar) or lowers it by 0.7 per cent (simple, shift
  -0.016 in ln M/L), so the asymmetry has no effect on theories that fit their acceleration scale.

## Model dependence

As for sparc-rar: the inputs are summaries of the observed light and gas; distances partly rest on
H0 = 73 km/s/Mpc and are profiled within e_D.  The mass models assume a spherical bulge and a disc
with an exponential vertical profile of scale height 0.196 Rd^0.633 (SPARC paper Sect. 3.3), and
neglect molecular gas.  No dark matter or modified gravity
enters the data.

## Reference

`standard`: Newtonian baryons plus an NFW halo with two free numbers per galaxy, no
mass-concentration relation and no abundance matching (see `theories/standard/cap_galaxies.py`).
