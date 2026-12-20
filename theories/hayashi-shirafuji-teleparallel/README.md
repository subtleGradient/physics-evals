# hayashi-shirafuji-teleparallel

A calibration row.  Gravity as torsion with no curvature (Weitzenbock spacetime), in the form Mao,
Tegmark, Guth and Cabi worked out for Gravity Probe B
(`~/Uploads/05_arxiv-continuum-analogue-torsion/einstein-cartan-torsion/test__gr-qc_0608121.pdf`).

## What is claimed, with pages

- The Hayashi-Shirafuji Lagrangian admits the Schwarzschild metric and, to first order, the Kerr
  metric, with all of spacetime structure due to torsion (p.19).  So light deflection, Shapiro delay,
  redshift and the perihelion are general relativity's when bodies follow extremals (Table VI, p.21,
  column "EHS in extremal scheme" at tau = 0).  These cells are computed here from that metric
  (`modules/field.py`, with the shared geodesic code); until turn 5 they were borrowed from status-quo.
- A gyroscope is transported with the full connection.  Averaged over a polar orbit its precession
  is general relativity's times 1 - sigma - 4 tau/3 (geodetic) and 1 - sigma (frame dragging)
  (Table VI p.21, Eqs. 120-121 p.22).  At sigma = 1: **no precession**.  This is the row's
  discriminating cell, and it is expected to fail: Gravity Probe B measured both effects.
- The authors say (p.19) that after Flanagan and Rosenthal found defects in the Lagrangian the
  family "should therefore not be viewed as a viable physical model, but as a pedagogical toy
  model".  The row is therefore `kind: historical`: it shows that the gyroscope eval can tell a
  torsion theory from general relativity when the four static tests cannot.

## What is not the paper's and is ours

The bias factors are adopted from the paper, not re-derived.  tau = 0 is the case of its Fig. 6.
Choosing the extremal scheme is forced: in the autoparallel scheme the sigma = 1 theory has no
Newtonian limit (p.10).

## Lorentz invariance, gravitational waves, entanglement

The paper says only that the Weitzenbock geometry is preserved by global, not local, Lorentz
transformations (p.16).  It states nothing on gravitational waves or on quantum matter.  The
dynamics, lorentz and quantum packs are out of scope for that reason.

## Not to be confused with

The teleparallel equivalent of general relativity (TEGR), which is a different choice of the three
coefficients and reproduces general relativity exactly, gyroscopes included.  No paper in the
folder states TEGR; it is not a row.

Generated files: `python3 theories/hayashi-shirafuji-teleparallel/derivations/sync.py`.
