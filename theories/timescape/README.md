# timescape

Wiltshire's timescape cosmology (New J. Phys. 9, 377, 2007; arXiv:gr-qc/0702082).  The sources are the three
papers in `~/Uploads/06_arxiv-alt-cosmologies/timescape/`; every formula implemented is printed in Dam, Heinesen
and Wiltshire 2017 (arXiv:1706.07236), Appendix A, p.13.

## What the theory says

1. Gravity is general relativity; matter is ordinary (baryons and non-baryonic dark matter, about 1:3); there
   is no dark energy (Wiltshire 2007, abstract).
2. The universe today is not homogeneous below about 100 Mpc/h: most of its volume is voids, and observers live
   in dense walls.  Its average evolution obeys Buchert's equations for a mix of flat walls and open voids.
3. Clocks in walls run slower than the volume-average clock, by the lapse (2 + f_v)/2, where f_v is the fraction
   of the volume in voids (38% slower today in the author's example, p.37).  Cosmological parameters inferred by
   a wall observer ("dressed") differ from the volume averages ("bare"), and the dressed expansion appears to
   accelerate once f_v exceeds 0.587 (Dam et al. 2017, Eq. A12).

## What is implemented

The "tracker" solution (Eqs. A3-A11): the dressed angular and luminosity distance and the dressed Hubble rate
as closed forms in one shape number f_v0 and the dressed H0.  `tests/test_tracker.py` checks our transcription
four ways: z(t0) = 0; the closed form (A5) against quadrature of (A4); the slope of the distance modulus at
z = 0 against the printed series (A13); the dressed H(z) against -(1+z)^-1 dz/dtau from (A6) and (A8).

| observable | status | what is ours |
|---|---|---|
| cosmo.distance_modulus | derived from the printed solution | nothing |
| cosmo.hubble_rate | derived | one line: the dressed H is the rate a wall clock measures |
| cosmo.distance_modulus_absolute | fitted (H0) | nothing |
| cosmo.bao (shape) | derived, **our inference** (`stated: false`) | that published BAO distances can be compared with the dressed D_M and c/H |
| cosmo.cmb_temperature | derived, **our inference** (`stated: false`) | three lines: T(z) = T0 (1 + z) for absorbers in walls |
| cosmo.cmb_acoustic_scale, cosmo.bao_absolute, cosmo.primordial_spectrum | out of scope | the printed solution has no radiation |

Two numbers are fitted under the pack's common rule (`derivations/fit_cosmology.py`, output next to it):
f_v0 = 0.71, H0 = 72.0 km/s/Mpc.  The counted cosmology cells are therefore in sample.

## Results of the last run (cosmology pack, no probes)

PASS: cmb-temperature, cosmic-chronometers, shoes-distance-ladder, des-dovekie-nodes (2.9 sigma, marginal),
union3-nodes, sdss-eboss-bao, and the three unreduced supernova evals.  TENSION: pantheonplus-nodes (3.7 sigma),
desi-dr1-bao (3.6 sigma).  FAIL: desi-dr2-bao (6.5 sigma).

## What fails, and what is honest to say

- **The Hubble constant.**  The author's printed all-sky value is 62.0 km/s/Mpc; the fit here without the
  Cepheid ladder gives 61.8.  With the ladder in the fit (the pack's rule) H0 becomes 72.0 and the ladder cell
  passes, in sample.  Read the ladder cell as "the shape is compatible with a Hubble constant of 72", not as a
  prediction: at the author's numbers the ladder fails at 11 sigma (the `red:` commit of this row).  The theory
  expects a higher Hubble constant measured locally, within the inhomogeneity scale (Sect. 7.5, 8.1 of the 2007
  paper), but gives no formula for the ladder's sample that we could implement.
- **BAO shape.**  With the dressed geometry the DESI DR2 shape fails at 6.5 sigma whatever f_v0 is, and it
  pulls f_v0 from the 0.85 the supernovae prefer to 0.71, which in turn puts the Pantheon+ nodes in tension.
  The authors say that this comparison is not the theory's prediction (Seifert et al. 2024, p.2): the BAO scale
  has to be re-extracted from galaxy clustering in the timescape geometry.  In 2007 the author made the
  geometric comparison himself (p.50).  The cell is flagged `implied`.  Without the BAO evals in the fit, the
  supernova nodes pass.
- **No sound horizon.**  The CMB acoustic angle, which the author claims "at the level of a few percent"
  (p.51), needs the radiation-era solution of Duley, Nazer and Wiltshire 2013, which is not on this machine.
- **Outside cosmology** the theory is general relativity by its author's statement (abstract, p.1).  The gravity,
  dynamics and lorentz cells are general relativity's answers, borrowed from `status-quo` through
  `derivations/borrow_general_relativity.py` and drawn as borrowed: they show consistency and say nothing about
  timescape.
- The theory's most distinctive claims (clock-rate variance between walls and voids, a Hubble constant that
  varies with direction and depth below z = 0.033, CMB ellipticity) have no eval here.

## Sectors

gravity and cosmology.  It says nothing about quantum theory, atoms, nuclei or particles.
