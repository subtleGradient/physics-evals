# weak-equivalence: sources

Text extracted with 'pdftotext -layout'.

## MICROSCOPE

File: ~/Uploads/38_reference-pdfs-4-invalidation-suite/2209.15487_Touboul-MICROSCOPE-final-results.pdf
(Touboul et al., PRL 129, 121102 (2022)).

| number | where |
|---|---|
| eta(Ti, Pt) = [-1.5 +- 2.3 (stat) +- 1.5 (syst)] x 10^-15 at 1 sigma | abstract and Eq. (5) |
| test masses "PtRh(90/10) and TiAlV(90/6/4) alloys" | p. 2, description of the SUEP sensor unit, and Table I |
| eta(A, B) = 2 (a_A - a_B)/(a_A + a_B) | Eq. (1) |

Statistical and systematic errors are added in quadrature: 2.7 x 10^-15.

## Eot-Wash

File: ~/Uploads/38_reference-pdfs-4-invalidation-suite/0712.0607_Schlamminger-rotating-torsion-balance-EP.pdf
(Schlamminger et al., PRL 100, 041101 (2008)).

| number | where |
|---|---|
| eta(Be - Ti) = (0.3 +- 1.8) x 10^-13 | abstract and Eq. (2); 1 sigma, systematic corrections of Table I included |
| "B/mu is 0.99868 for Be and 1.001077 for Ti" | p. 1 (used only to check test_bodies.yaml) |

## Test-body compositions (data/test_bodies.yaml, written by extract.py)

Mean proton number, neutron number and atomic mass per atom, from natural isotopic abundances
and atomic masses in the IAEA LiveChart ground-state table
(~/Uploads/29_iaea-livechart-levels-gammas-radii/ground_states_all_nuclides_incl_charge_radii.csv).
Check: (Z + N)/m comes out as 0.998648 for Be and 1.001077 for Ti, against 0.99868 and 1.001077
printed by Schlamminger et al.

## Judgment calls

* "90/10" and "90/6/4" are read as percent by mass (the usual meaning for these alloys; the
  MICROSCOPE paper does not say).  Means are per atom (number-weighted).
* The source body is the Earth in both experiments (MICROSCOPE in low Earth orbit, Eot-Wash at
  the surface, horizontal component).  The capability does not take the source's composition or
  distance: a theory with a composition-dependent force of finite range needs a richer question.
* The sign convention follows each paper: body 1 is the first-named material.
* Only two points, but each error bar is 1e-13 or smaller, so nothing but an (almost) exact
  null passes.  A theory that predicts exactly zero passes trivially; that is the content of
  the equivalence principle, not a weakness of the eval.
