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

Two numbers are fitted by `derivations/fit_cosmology.py` (output next to it): f_v0 = 0.85, H0 = 72.0 km/s/Mpc.
They are fitted jointly on pantheonplus-nodes, des-dovekie-nodes, cosmic-chronometers and shoes-distance-ladder:
every counted cosmology eval the theory answers, except the two it answers with `stated: false`.  Those four
cells are therefore in sample.

### 2026-12-15: the fit no longer uses the BAO cell

Until this date f_v0 was fitted jointly on the four evals above AND on cosmology/desi-dr2-bao, and the result
was f_v0 = 0.71 (H0 = 72.0).  That was unfair to the theory.  The BAO cell is marked `stated: false` by this
row itself: comparing published BAO distances with the dressed geometry is our inference, and the authors say
in print that it is not their prediction (Seifert et al. 2024, p.2).  Fitting on it let our inference pull the
one shape number away from what the supernovae prefer (0.85), and so made the theory's own stated answers, the
supernova cells, look worse than they are.  The reviewer (audit-rows-b, review/audit3b_fit_on_implied.py) found
it; the board rule adopted the same evening is that no parameter is fitted on a cell the row answers with
`stated: false`.  The fit script now reads those cells from the manifest and leaves them out.  The BAO cells
are still answered and still flagged; their failure is now larger and is shown.

Verdicts of the cosmology pack before and after (our spot runs of that evening, no probes; sigma in brackets):

| eval | f_v0 = 0.71 (fit with BAO, before) | f_v0 = 0.85 (fit without, now) |
|---|---|---|
| pantheonplus-nodes (in sample) | TENSION (3.7) | PASS (2.1) |
| des-dovekie-nodes (in sample) | PASS, marginal (2.9) | PASS (0.6) |
| des-sn5yr-nodes (not fitted on) | PASS (2.3) | PASS (1.3) |
| union3-nodes (not fitted on) | PASS (1.1) | PASS (1.2) |
| cosmic-chronometers (in sample) | PASS (0.8) | PASS (0.7) |
| shoes-distance-ladder (in sample) | PASS (0.8) | PASS (0.7) |
| cmb-temperature (our inference; no fitted number enters) | PASS (0.0) | PASS (0.0) |
| desi-dr2-bao (our inference) | FAIL (6.5), was in sample | FAIL (15.3), not fitted on |
| desi-dr1-bao (our inference) | TENSION (3.6) | FAIL (8.6) |
| sdss-eboss-bao (our inference) | PASS (1.2) | FAIL (5.7) |

The three unreduced supernova evals pass in both states.  Neither column is a clean prediction: in both, H0 is
fitted to the ladder (see below), and in the second the supernova cells are in sample.

## Results of the last run (cosmology pack, no probes; 2026-12-15, after the refit)

PASS: cmb-temperature, cosmic-chronometers, shoes-distance-ladder, pantheonplus-nodes (2.1 sigma),
des-dovekie-nodes, des-sn5yr-nodes, union3-nodes, and the three unreduced supernova evals.
FAIL: desi-dr2-bao (15.3 sigma), desi-dr1-bao (8.6 sigma), sdss-eboss-bao (5.7 sigma); all three are the
geometric comparison that is our inference.

## What fails, and what is honest to say

- **The Hubble constant.**  The author's printed all-sky value is 62.0 km/s/Mpc; the fit here without the
  Cepheid ladder gives 62.5.  With the ladder in the fit (the pack's rule) H0 becomes 72.0 and the ladder cell
  passes, in sample.  Read the ladder cell as "the shape is compatible with a Hubble constant of 72", not as a
  prediction: at the author's numbers the ladder fails at 11 sigma (the `red:` commit of this row).  The theory
  expects a higher Hubble constant measured locally, within the inhomogeneity scale (Sect. 7.5, 8.1 of the 2007
  paper), but gives no formula for the ladder's sample that we could implement.
- **BAO shape.**  With the dressed geometry the DESI DR2 shape fails: at 15.3 sigma with the f_v0 = 0.85 that
  the supernovae, chronometers and ladder choose, and still at 6.5 sigma when f_v0 is fitted jointly to it
  (0.71, the state before 2026-12-15, which put the Pantheon+ nodes in tension).
  The authors say that this comparison is not the theory's prediction (Seifert et al. 2024, p.2): the BAO scale
  has to be re-extracted from galaxy clustering in the timescape geometry.  In 2007 the author made the
  geometric comparison himself (p.50).  The cells are flagged `implied` and are not fitted on.  If the
  comparison is valid after all, this is a decisive failure of the tracker solution; if the authors are right
  that it is not, the cells say nothing, and no eval here can tell the two apart.
- **No sound horizon.**  The CMB acoustic angle, which the author claims "at the level of a few percent"
  (p.51), needs the radiation-era solution of Duley, Nazer and Wiltshire 2013, which is not on this machine.
- **Outside cosmology** the theory is general relativity by its author's statement (abstract, p.1), and the row
  declares `extends: general-relativity`.  It borrows one cell from that row (`lensing.mass_ratio`, gamma = 1,
  from `modules/metric_only.py`).  The gravity, dynamics and lorentz cells would be general relativity's answers
  and say nothing about timescape; until turn 5 they were borrowed from `status-quo` (and two Newtonian cells
  from `newton`), and now they are out of scope with a pointer to `general-relativity`.
- The theory's most distinctive claims (clock-rate variance between walls and voids, a Hubble constant that
  varies with direction and depth below z = 0.033, CMB ellipticity) have no eval here.

## Sectors

gravity and cosmology.  It says nothing about quantum theory, atoms, nuclei or particles.
