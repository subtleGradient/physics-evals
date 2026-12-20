# strained-spacetime

Tartaglia and Radicella's "cosmic defect" theory: space-time as a strained elastic continuum
(`~/Uploads/05_arxiv-continuum-analogue-torsion/elastic-spacetime/src__0903.4096.pdf`).
Of the continuum papers in the uploads this is the one that states a formula a data set can
refuse, so it is the one that became a fitted row.

## Postulates (the paper's)

1. Space-time is a continuum whose unstrained state is flat.  Strain = (g - eta)/2 (Sec. 2).
2. Action = Einstein-Hilbert + elastic energy (lambda (trace strain)^2/2 + mu strain^2), Lame
   coefficients lambda, mu (Sec. 3).
3. The universe is the strained state around a defect with Robertson-Walker symmetry.  The energy
   integral W of the point Lagrangian is set to zero "to recover General Relativity in the absence
   of defects" (p.13).
4. Matter is minimally coupled to the metric (p.15).

## The formula scored

    H^2 = (3B/16) (1 - a^2)^2 / a^4 + (kappa/6) [rho_m (a0/a)^3 + rho_r (a0/a)^4],   B = lambda + 2 mu/3   (Eqs. 30, 32)

Three numbers: a0, the matter density, and B (here a0, Omega_m, H0).  a0 -> infinity is flat
Lambda-CDM.

## Result (derivations/fit_cosmology.out, run 2026-12-15 PST)

| | a0 | Omega_m | H0 | chi2 on the 7 counted evals it answers |
|---|---|---|---|---|
| fitted here | 15.4 | 0.31 | 73.2 | 94.3 |
| Lambda-CDM limit (a0 = 1e4) | | 0.295 | 68.85 | 118.0 |
| the authors' printed values (Eq. 35) | 1.97 | 0.444 (from psi = 10.1) | refitted, runs to the bound | 7.1e7 |

- The authors' fit to 307 supernovae does not survive the CMB acoustic scale (chi2 7e7 on one
  number), BAO (711 on 12) or today's supernova nodes (83 against 43 for the best a0).  The theory
  as published in 2009 is **excluded** by the board's data.
- Refitted, it beats the Lambda-CDM limit by Delta chi2 = 23.6 with one more number.  Almost all of
  the gain is the distance ladder (chi2 2.5 instead of 25): the early radiation-like elastic energy
  shrinks the sound horizon and lets H0 rise to 73.  This is the familiar "extra radiation raises
  H0" degeneracy of a background-only test.
- **The cell that checks the gain.**  The fitted early elastic energy is 0.158 of the
  photon-plus-neutrino density, equivalent to 1.18 extra neutrino species.  The eval
  `cosmology/planck2018-radiation-density` was written after the fit to test that (Planck 2018,
  N_eff = 2.99 +- 0.17, arXiv:1807.06209 p.1).  The row answers 4.23 and **FAILS at 7.3 sigma**, out of
  sample.  Caveat stated in the eval: Planck's number assumes neutrino-like radiation, and the
  elastic energy is smooth, so the comparison is of the effect on the early expansion rate; that
  effect is the larger part of the constraint.  Primordial helium and deuterium, which feel only
  the expansion rate, would decide it cleanly; there is no such eval.
- Every cosmology cell is flagged in-sample: the three numbers are fitted to those evals.

## What is honest to claim

That an elastic term of this form can be fitted to the background expansion as well as a
cosmological constant, and better if the distance ladder is included.  Not that the data favour an
elastic space-time: the same improvement is available to any model with early dark radiation, and
the one cell that constrains such radiation fails.  On the board's evidence the refitted theory is
in trouble too, for a different reason than the published one.

## Lorentz invariance, gravitational waves, entanglement

- Lorentz invariance: matter sees only the metric (minimal coupling, p.15), so special-relativistic
  kinematics and universality of free fall hold; those are special and general relativity's answers, not
  computed from the elastic term, so the lorentz pack is out of scope.  The flat reference
  manifold is a second, fixed structure; it enters gravity only.
- Gravitational waves: not in the paper.  The elastic energy is quadratic in the strain of the
  metric, which for a wave is a mass-like term and, generically, extra polarisations.  Not worked
  out, so the dynamics pack and lorentz/gw-polarization are out of scope.  This is the first thing
  a continuum model of space has to say and this one does not say it.
- Entanglement: nothing.  Classical.

## Not borrowed

Perihelion, light deflection, Shapiro delay, redshift: "indistinguishable from GR at the Solar
system" with the fitted B (p.21), but not derived from the elastic term.  Until turn 5 these four, the
laboratory Lorentz tests and primordial helium (the status quo's nucleosynthesis driven by this row's
expansion rate) were borrowed from status-quo; they are now out of scope.  General relativity's answers
are the row `general-relativity`'s.

Fit: `python3 theories/strained-spacetime/derivations/fit_cosmology.py`.  Generated files:
`python3 theories/strained-spacetime/derivations/sync.py`.
