# logarithmic-nonlinear-vacuum

Zloshchastiev, "Logarithmic nonlinearity in theories of quantum gravity: origin of time and
observational consequences" (arXiv:0906.4282;
`~/Uploads/05_arxiv-continuum-analogue-torsion/superfluid-vacuum/src__0906.4282.pdf`).

## What is claimed, with pages

| claim | where | scored on |
|---|---|---|
| The wave equation has a term in ln(abs(Psi)^2); it rescales each system's evolution time by a factor that depends on its energy | Eqs. 6-14, pp.2-4 | not directly |
| The vacuum is a medium with energy scale E_0, abs(E_0) = E_QG <~ 1e19 GeV, and "creates a preferred frame of reference" | p.4 | lorentz pack (below) |
| v/c = 1 - xi E/E_QG; higher energies slower; Delta t = (L/c) Delta E/E_QG | Eqs. 16-19, p.5; abstract | **lorentz/vacuum-dispersion-grb, the row's own cell** |
| The logarithmic terms "are not observed in current quantum-mechanical experiments" because the rescalings are "indistinguishable in the low-energy regime" | p.4 | quantum pack and laboratory Lorentz tests: **out of scope** (the answers would be special relativity's and quantum theory's) |
| Raised photopion and pair-production thresholds | p.6 | no eval |

## What it says on the three questions asked of every continuum row

- **Lorentz invariance: violated**, by the authors' own statement, at relative order E/E_QG, with a
  preferred frame.  For optical photons that is 1e-28, ten orders below the cavity experiments, so the
  laboratory answers would be special relativity's (out of scope).  For GeV photons over cosmological distances
  it is not negligible: that is the own cell.
- **Gravitational waves:** nothing.  The paper is not a theory of gravity.  Out of scope.
- **Entanglement:** not denied.  The paper chooses the logarithmic term because it keeps
  non-interacting subsystems uncorrelated (pp.1-2).  It gives no formula for correlations that
  differs from quantum theory's, and says the term is invisible at low energy, so the Bell tests are
  out of scope here (quantum theory's answers are the row `quantum-theory`'s).

## Result of the last run

See the session notes (docs/session3/th-qg.md) for the numbers of the last run.  The own cell uses
E_QG = 1e19 GeV, 0.82 of the Planck energy, so it sits slightly farther from the Fermi-LAT limits
than lqg-linear-dispersion does.

## What is ours, not the paper's

The redshift integral (the paper works in flat space and only discusses GRB 080916C in words, p.5),
and taking the printed upper bound of E_QG as its value.  The cell is marked implied.

Generated files: `python3 theories/logarithmic-nonlinear-vacuum/derivations/sync.py`.
