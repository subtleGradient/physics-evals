# superfluid-vacuum

Volovik, "Superfluid analogies of cosmological phenomena" (arXiv:gr-qc/0005091v3, 113 pages;
`~/Uploads/05_arxiv-continuum-analogue-torsion/superfluid-vacuum/src__gr-qc_0005091.pdf`).

The review's thesis (abstract): relativistic quantum field theory is "the emergent phenomenon
arising in the low energy corner of the physical fermionic vacuum - the medium, whose nature
remains unknown".  It argues from superfluid 4He and 3He-A.  It is the closest thing in the uploads
to a worked statement of "space as a medium" by a condensed-matter physicist, and it is careful
about what the analogy does not give.  The row scores only the statements that carry a number.

## What is claimed, with pages, and how it is scored

| claim | where | scored on |
|---|---|---|
| The zero-point sum is not the vacuum energy; a self-sustained liquid has zero vacuum energy in equilibrium | Eqs. 23-24, p.10; p.11 | |
| Out of equilibrium the vacuum energy is "of order of the energy density of matter" | p.11, p.16, p.107 | `cosmology/dark-energy-density` (own cell, implied) |
| Lorentz invariance is a low-energy symmetry; the spectrum is E^2 = c^2 p^2 + gamma p^4, superluminal in 3He-A | pp.76-79, 89, 107 | `lorentz/vacuum-dispersion-grb` (own cell, implied) |
| Low-energy physics is relativistic quantum field theory | abstract | laboratory Lorentz tests and the quantum pack **out of scope** (the answers would be special relativity's and quantum theory's) |
| The effective metric's dynamics is not Einstein's in these liquids: the Einstein action is a small term, non-covariant terms and a graviton mass remain | pp.12, 107 | gravity and dynamics packs **out of scope** |

## The two own cells

- **Vacuum energy.**  Answer: half the critical density.  Measured: 0.685.  Strict verdict **FAIL**,
  11.8 sigma (27% off against an error of 1-3%).  The review states no spread.  Half a decade is
  returned as our reading of "of order" (a declared parameter), at the reviewer's request, so that
  this row and causal-sets, two order-of-magnitude statements on the same eval, are scored alike.
  Within that spread: **PASS**, 0.3 sigma, vagueness 46%.  "Of order" is right, and that is all
  that can be said.  The equality, the flatness and the spread are ours (`stated: false`).  The
  eval names this row under `selected_for`.
- **Dispersion.**  No linear term; a quadratic lead of about 1e-20 s/GeV^2, nineteen orders below
  what Fermi-LAT resolves.  A pass here is the null shared with special relativity.  What it does
  show: a medium whose first correction is quartic is not touched by the limits that put the
  linear-dispersion rows (lqg-linear-dispersion, logarithmic-nonlinear-vacuum) in tension.

## The three questions asked of every continuum row

- **Lorentz invariance:** emergent and approximate.  Violated at the second "Planck" scale, where
  quasiparticles become superluminal (pp.76-77, 89).  There is a preferred frame, the liquid's.
- **Gravitational waves:** not stated for the real vacuum.  In the liquids reviewed the metric's own
  dynamics is hydrodynamics, not Einstein's equations; the review names fermionic systems with Fermi
  points as the only ones with "the full dynamical realization of gravity" (p.107) and still finds
  non-covariant terms there.  A medium model that wants two transverse tensor polarisations at
  exactly c has to derive them; this review does not.
- **Entanglement:** real.  The medium is a quantum many-body system from the start.  The programme
  does not explain quantum theory by a classical medium; it assumes quantum theory for the medium.

## Not borrowed

Until turn 5 three laboratory Lorentz tests and the five evals of the quantum pack were borrowed from
status-quo on the author's statement that the low-energy theory is relativistic quantum field theory.
The liquid is not solved for any of them, so they are out of scope; quantum theory's answers are the row
`quantum-theory`'s.

Generated files: `python3 theories/superfluid-vacuum/derivations/sync.py`.
