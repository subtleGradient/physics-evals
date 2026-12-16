# eng-coolprop: CoolProp behind an adapter

**What it is.** [CoolProp](http://www.coolprop.org) 8.1.0 (MIT licence) is an open-source C++ library of
thermophysical properties of about 120 fluids, with wrappers for Python, MATLAB, Excel and most
engineering tools. It is what refrigeration, heat-pump, power-cycle and process engineers call when they
need the density, enthalpy or speed of sound of a working fluid; it is the free counterpart of NIST's
REFPROP. For water it evaluates the IAPWS-95 Helmholtz free energy (Wagner and Pruss 2002); for air, the
pseudo-pure-fluid equation of Lemmon and others (2000).

**What this row is.** Not a theory. `modules/fluids.py` (60 lines) turns each request into one call of the
library. The library's knowledge (the fitted coefficients of each equation of state) is compiled in and
opaque to the harness, so the description length shown on the board is the adapter's only, and the cells
carry the flag `library`. The row is of kind `engineering`: it cannot win a badge.

**Results** (run of 2026-12-16 UTC, no probes):

| eval | verdict | what the library did |
|---|---|---|
| matter/water-sound-speed | PASS, chi2/dof 0.00003 | `PropsSI('A', T, p, 'Water')` |
| matter/water-clausius-clapeyron | PASS, chi2/dof 0.92 | slope of the saturation line, `first_saturation_deriv(P, T)` |
| mechanics/sound-speed-air | PASS, chi2/dof 0.53 (353.2 m/s against 348.1 +- 7.0) | `PropsSI('A', p, rho, 'Air')` |

**How to read them.**

- The two water evals are tables that NIST computed from the same IAPWS-95 formulation. CoolProp
  reproducing the sound speed to the last printed figure (chi2/dof of 0.00003) shows that two independent
  codes evaluate one formula alike. It says nothing about nature, and the eval says so itself (it is
  shown, not counted).
- On the slope of the vapour-pressure curve the library gives the derivative of its saturation line and
  does **not** use the Clausius-Clapeyron relation. The target is L / (T dv) from the printed table. The two
  agree to about 3 parts in 10 000, inside the rounding error the eval states. The status quo
  (`thermodynamics`) answers with the relation itself.
- Sound in air: the library's air is dry air with its measured heat capacities, 353.2 m/s for Newton's
  pressure and density; the status quo's ideal diatomic gas gives nearly the same. Both are 1.4 % above the
  1142 English feet per second of the Principia and pass only on the 2 % the eval allows for the unknown
  temperature.

**What it does wrong or cannot do.**

- The water requests do not name the fluid. The adapter assumes water because the evals' titles say so,
  and declines (out of scope) when the density, latent heat or volume change given is more than 1 % from
  water's own. A theory answers these questions for any fluid from the inputs; the library answers them
  for the fluids it has been fitted to and from nothing else. That is the difference between the two
  kinds of row.
- It ignores most of the inputs (heat capacities, expansion coefficient, latent heat): the jitter probe
  will report that it does not respond to them.
- Everything else on the board is out of scope.

**Reproduce.** `uv venv .venv-eng --python 3.12 && uv pip install --python .venv-eng/bin/python --only-binary :all: CoolProp`,
then `./pe run -t eng-coolprop -e 'matter/*' -e 'mechanics/*' --no-probes --no-board`. Without the virtualenv the row
declines every question and says why.
