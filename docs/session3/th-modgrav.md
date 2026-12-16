# th-modgrav, session 3: modified gravity, dark sector and alternative cosmologies

Helper th-modgrav, 2026-12-15.  Sources: `~/Uploads/02a_, 02b_, 02c_arxiv-modified-gravity-dark-sector` and
`06_arxiv-alt-cosmologies`.  The table of every theory in those folders is
[docs/THEORIES_FROM_UPLOADS_th-modgrav.md](../THEORIES_FROM_UPLOADS_th-modgrav.md).

## What was added

Four rows, each with theory.yaml (claims block with page references), modules, README, and generators or fit
scripts under derivations/:

| row | its own answers | borrowed and declared | fitted here |
|---|---|---|---|
| `timescape` | supernova distances, H(z), BAO shape (our inference), T_cmb(z) | gravity, dynamics, lorentz from general relativity (status-quo's modules); two mechanics cells from newton | f_v0 = 0.71, H0 = 72.0 (pack's common rule); refitted later that evening without the BAO cell, which is our inference: 0.85, 72.0 (theories/timescape/README.md) |
| `mog-stvg` | rotation curves, Tully-Fisher, galaxy lensing; GW170817 cells (our reading) | perihelion, light deflection, pulsar decay, free fall from general relativity; two mechanics cells from newton | nothing (the authors' M0, r0) |
| `aest` | the two GW170817 cells | galaxies from mond; cosmology from flat Lambda-CDM; weak-field gravity and laboratory Lorentz tests from general relativity; two mechanics cells from newton | nothing of its own (inherits a0, Omega_m, H0) |
| `lerner-static-euclidean` | supernova distances, BAO shape (our inference) | nothing | H0 = 72.5 (ladder only) |

## Numbers from the last run (./pe run -t <row> -e "<pack>/*" --no-probes --no-board -q -j 1)

- timescape, cosmology: PASS cmb-temperature, cosmic-chronometers (0.8 sigma), shoes-distance-ladder (0.8 sigma, in
  sample), des-dovekie-nodes (2.9 sigma), union3-nodes (1.1), des-sn5yr-nodes (2.3), sdss-eboss-bao (1.2), the three
  unreduced supernova evals; TENSION pantheonplus-nodes (3.7 sigma), desi-dr1-bao (3.6); FAIL desi-dr2-bao (6.5 sigma).
  At the author's own numbers (f_v0 = 0.759, H0 = 62.0): ladder FAIL at 11.0 sigma, desi-dr2-bao FAIL at 9.4 sigma,
  pantheonplus-nodes PASS at 2.8 sigma.
- mog-stvg, galaxies: sparc-rotation-curves FAIL (chi2/dof 9.3), sparc-outer-from-inner FAIL (16.9), sparc-btfr TENSION
  (3.5), lensing-btfr FAIL (68), lensing-circular-velocity FAIL (160), kids-lensing-rar FAIL (13.4), slacs PASS.
  dynamics: gw170817-speed and gw170817-shapiro-delay PASS (implied).
- aest: gw170817-speed and gw170817-shapiro-delay PASS (own).  Galaxies as mond: sparc-rotation-curves PASS (4.4 per
  dof, in sample), sparc-outer-from-inner TENSION, lensing-circular-velocity TENSION, the rest PASS.  Cosmology as
  Lambda-CDM: all PASS except shoes-distance-ladder TENSION (3.9 sigma).
- lerner-static-euclidean, cosmology: pantheonplus-nodes FAIL (7.7 sigma), des-dovekie-nodes FAIL (7.6),
  des-sn5yr-nodes FAIL (6.4), union3-nodes PASS (2.7), the three unreduced supernova evals PASS, ladder PASS (in
  sample), the three BAO-shape evals FAIL (52 to 103 sigma, implied).

## What is honest to claim, and what is not

- **None of the four rows has a firm pass of its own that the status quo lacks.**  timescape's passes are where
  flat Lambda-CDM passes too, with the same number of fitted parameters (two), and it does worse on the supernova
  nodes and on BAO.  aest's two own cells are general relativity's answer, reached by construction.
- **timescape is not refuted by this board, and not supported by it.**  Its authors' published case is a Bayesian
  comparison on supernovae with their own light-curve treatment and a redshift cut at z = 0.033 (Dam et al. 2017;
  Seifert et al. 2024); the board's node evals use the surveys' standard reductions, which assume a fiducial
  Lambda-CDM in places (bias corrections).  The BAO cell is our geometric reading and the authors reject such
  readings.  The one clean statement is about the Hubble constant: the theory as printed says 62, the ladder says
  73, and the row passes the ladder only because the pack's rule lets H0 be fitted to it.
- **mog-stvg fails where its authors said it would differ from MOND.**  That is a real result for the printed
  2005 law with galaxy parameters.  It is not a result about later versions of MOG, in which the parameters run
  with the mass of the system by a rule not printed in the sources on this machine.
- **The GW170817 cells of mog-stvg are our inference** and contradict a paper on this machine (Boran et al.).
  We think the paper's classification does not fit a one-metric action; a reviewer may rule otherwise, and then
  the two cells become FAIL.
- **lerner-static-euclidean: the authors' supernova claim fails on today's data.**  The row cannot be scored on
  its own evidence (surface brightness) nor on its most exposed consequence (no time dilation), for lack of evals.
- **What was not done:** no probes were run on the final state except one pass on the cosmology, galaxy and
  dynamics packs to look for flags; the lead's full run is the record.

## What a classical continuum model would have to say to stand next to these rows

Each of these theories is, in the board's sense, a continuum model of gravity with extra fields, and each shows one
requirement that a medium-based model must meet in the same calculation, not in separate ones:

1. Light and gravitational waves must share one causal cone through a galaxy's potential (dynamics/gw170817-*):
   teves fails, aest passes by construction, mog-stvg passes only on our reading.  A medium with two wave speeds
   (shear and compression, or sound and light) has to say which wave each signal is.
2. Whatever holds rotation curves flat must still act at 100 to 1000 kpc (the three weak-lensing evals): mog-stvg's
   Yukawa range fails there.  A medium with a finite correlation length will fail the same way.
3. The same field must behave as dust in the expanding background (rho proportional to 1/a^3 to a part in a
   thousand between equality and recombination: Skordis and Zlosnik, p.2).  This is the requirement the board
   cannot yet test: no eval asks for the CMB or matter power spectrum.
4. A model that explains acceleration by inhomogeneity (timescape) must give the Hubble constant measured locally
   and the BAO scale with the same two numbers that fit the supernovae.

## Data wish list: the measurement each theory says would decide it

| theory | deciding measurement, as the sources state it | on this machine? | what is needed |
|---|---|---|---|
| timescape | the Hubble constant averaged over the whole sky beyond z = 0.033, and its variation with direction and depth below that (Wiltshire 2007, Sect. 7.5, 8.1) | the SH0ES ladder is on the board; the directional data are not | Cosmicflows-4 or Pantheon+ with positions, and an eval of H0 in shells and cones |
| timescape | BAO re-extracted from galaxy clustering in the timescape geometry (Seifert et al. 2024, p.2; Heinesen et al. 2019) | no | the paper of Heinesen et al. 2019 and its measured scale; then cosmo.bao can be asked fairly |
| timescape | the CMB acoustic scale with its own early-universe calibration (Wiltshire 2007, Sect. 7.2; Duley, Nazer, Wiltshire 2013) | no | Duley, Nazer & Wiltshire 2013 (Class. Quantum Grav., as cited in Dam et al. 2017), for the radiation-era solution |
| timescape | supernovae analysed without a Lambda-CDM fiducial (Seifert et al. 2024) | Pantheon+ is vendored with standard bias corrections | the light-curve parameters (x1, c, m_B) without bias corrections, to build an eval both sides accept |
| mog-stvg | circular speed of isolated galaxies beyond a few r0, from weak lensing (Brownstein & Moffat 2007, p.2: "an eventual return to the familiar 1/r^2 law") | yes: galaxies/lensing-btfr, lensing-circular-velocity, kids-lensing-rar; the row fails them | nothing; a later MOG paper with the rule for M0(M), r0(M) would let the row be updated |
| mog-stvg | convergence map of a merging cluster from its visible matter alone (Brownstein & Moffat 2007) | figures only | the kappa and Sigma maps of 1E0657-558 (Clowe et al. 2006 data release) as files |
| aest | CMB temperature and polarization spectra and the matter power spectrum from its own linear equations (Skordis & Zlosnik, Figs. 1, 2, p.4) | figures only; Planck spectra are not vendored | Planck 2018 TT, TE, EE band powers and a Boltzmann code for the theory |
| aest | the force beyond r_C ~ (r_M mu^-2)^(1/3), where the MOND law gives way to an oscillating potential (p.3) | galaxies/lensing-rar-deprojected reaches 2 Mpc | a printed solution for r > r_C from the authors |
| aest | preferred-frame effects of its vector field (not computed in the source) | dynamics/preferred-frame-gravity exists | the post-Newtonian parameters of the theory, from a later paper |
| lerner-static-euclidean | surface brightness of galaxies against redshift (its own evidence, pp.3, 10) | the paper's tables; critique astro-ph/0106566 (Lubin & Sandage) | an eval on the Tolman signal; it is theory-laden through galaxy evolution, which the eval would have to state |
| lerner-static-euclidean | time dilation of supernova light curves and spectra | yes: 0804.3595 (Blondin et al.), 2406.05050 (White et al., DES) in the same folder | an eval "by what power of (1 + z) are supernova clocks slowed?"; White et al. print the exponent in the abstract (p.1: b = 1.003 +- 0.005 (stat) +- 0.010 (sys)); Blondin et al. give theirs in the body |
| any static cosmology | the black-body form and the temperature history of the microwave background | astro-ph/9605054 (FIRAS) is in the folder; cosmology/cmb-temperature is on the board | an eval on the FIRAS residuals (limits on distortions) |
| mond (existing row) | wide binary stars at low acceleration | yes, two papers that disagree: 2305.04613 (Chae) and 2311.03436 (Banik et al.) | one eval, counted once, with the disagreement between the two reductions stated as the systematic |
| mond (existing row) | the Galaxy's external-field quadrupole on Saturn's orbit | yes: 1510.01369 (Hees et al., Cassini) | an eval on Q2; the interpolating function decides the prediction, which is the point |
| verlinde-emergent (existing row) | isolated dwarf galaxies; perihelion precession in the solar system | yes: 1706.00785, 1702.04358 | evals from the tables of those papers |

## Not built, and why

- No f(R), chameleon, bimetric, massive-gravity, fuzzy or self-interacting dark matter, early or interacting dark
  energy, steady-state or cyclic row: no paper on any of them is in the four folders.
- No eval was written: the brief gave this helper theory paths only.  The evals listed above are the ones these
  rows most need.
- MOG's cluster and cosmology sectors, AeST's perturbations, timescape's early universe: each needs either data
  that exist only as figures or a source not on this machine.

## For the lead

- Four new rows; no harness change needed.  `stated: false` is used on timescape's cosmo.bao, lerner's cosmo.bao and
  mog-stvg's two GW cells.
- Each row has `derivations/scope.py`; run it again after new evals land so that new observables are declined
  with a reason (or, for the three gravity theories, so that nothing Newtonian is left unanswered).
- timescape and aest depend on generated fragments copied from general-relativity and lambda-cdm; if status-quo's
  fitted Omega_m or H0 change, rerun `theories/aest/derivations/borrow.py`.
