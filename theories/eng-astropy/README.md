# eng-astropy: astropy behind an adapter

**What it is.** [astropy](https://www.astropy.org) 8.0.3 (BSD 3-clause) is the core Python library of
observational astronomy: units, constants, coordinates, time scales, FITS files and a small cosmology
module. Observatories, survey pipelines and most astronomy papers of the last decade use it.
`astropy.cosmology` integrates the Friedmann equation for a handful of model families and ships named
parameter sets; `Planck18` is flat Lambda-CDM with the Planck 2018 parameters (Paper VI, Table 2,
TT,TE,EE+lowE+lensing+BAO: H0 = 67.66 km/s/Mpc, Omega_m = 0.30966, one neutrino of 0.06 eV).

**What this row is.** Not a theory. Three modules, about 160 lines, turn requests into calls of
`Planck18`, of `astropy.constants` / `astropy.modeling`, and of ERFA. Nothing is fitted to this board's data: the
parameters are the library's. The model is the status quo's (`same_physics_as: status-quo` on every
cosmology cell), so the row measures two things: whether the status quo's own integrals are right, and
how much the verdicts move between two published sets of fitted numbers.

**Results** (run of 2026-12-16 UTC, no probes; status quo in the last column, with its own joint fit
Omega_m = 0.295, H0 = 68.85):

| eval | eng-astropy (Planck18) | status-quo |
|---|---|---|
| cosmology/pantheonplus, des-sn5yr, des-dovekie (every supernova) | PASS 0.88, 0.90, 0.90 | PASS 0.89, 0.90, 0.90 |
| cosmology/pantheonplus-nodes, des-sn5yr-nodes, des-dovekie-nodes, union3-nodes | PASS 1.49, 1.54, 0.93, 1.28 | PASS 1.64, 1.86, 1.14, 1.41 |
| cosmology/desi-dr1-bao, desi-dr2-bao, sdss-eboss-bao (shape) | PASS 1.24, 1.06, 0.87 | PASS 1.13, 0.86, 0.84 |
| cosmology/cosmic-chronometers | PASS 0.41 | PASS 0.42 |
| cosmology/cmb-temperature | PASS 0.56 | PASS 0.56 |
| cosmology/shoes-distance-ladder | **FAIL** 8.98 (5.1 sigma) | TENSION 5.94 (3.9 sigma) |
| cosmology/desi-dr2-bao-absolute, planck2018-acoustic-scale | out of scope | PASS |
| electromagnetism/blackbody-radiation-constants | PASS 1.30 | PASS 1.30 |
| gravity/solar-light-deflection | PASS 0.79: 4.0719 mas at 90 degrees, 1.75118 arcsec at the limb | PASS 0.82: 1.75119 at the limb |
| electromagnetism/stellar-aberration-1729 | PASS 1.14: 18.480 arcsec | PASS 1.14, the same |

(the numbers are chi2 per degree of freedom)

**How to read them.**

- Planck's own parameters describe the supernovae and the BAO shape as well as the status quo's joint
  fit does, a little better on the supernova nodes (higher Omega_m) and a little worse on the DESI shape.
- The distance ladder is the Hubble tension, and the library shows it undiluted: with Planck's
  H0 = 67.66 the Cepheid-calibrated distances are off by 5.1 sigma. The status quo's cell reads 3.9 sigma
  only because its H0 was fitted with the ladder among the data. The ladder cell of the status quo is a
  compromise, and this row is what it looks like without one.
- The black-body cell is Planck's law with the CODATA 2018 constants that the library carries. It is
  declared `lookup`: a table of constants applied to a formula. It equals the status quo's answer.

- The two astrometry cells call ERFA (the open twin of the IAU's SOFA library, which astropy and most
  observatory software use for coordinates): `ld` for the deflection of light by the Sun and `ab` for
  aberration. The adapter prepares unit vectors and units. They reproduce the status quo's formulas; the
  deflection routine *is* general relativity at first post-Newtonian order, so this checks an
  implementation, not the theory.

**What it cannot do.** `astropy.cosmology` has no recombination and no sound horizon, so the two
questions that need the early universe are out of scope here (see `eng-camb`). The tilt of the primordial
spectrum is stored in `Planck18.meta` as a label and is not a result of the library; the row does not
restate it. ERFA has no routine for the Shapiro delay, gyroscope precession or clock rates as the evals ask them.
Everything else is out of scope.

**Reproduce.** `uv pip install --python .venv-eng/bin/python --only-binary :all: astropy`, then
`./pe run -t eng-astropy -e 'cosmology/*' -e 'electromagnetism/blackbody*' -e 'gravity/solar-light*' -e 'electromagnetism/stellar*' --no-probes --no-board`. To compare two
rows answer by answer: `python3 theories/eng-camb/derivations/compare.py eng-astropy status-quo 'cosmology/*'`.
