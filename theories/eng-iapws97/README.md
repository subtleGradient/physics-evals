# eng-iapws97: the industrial steam tables behind an adapter

**What it is.** IAPWS-IF97, the "Industrial Formulation 1997" of the International Association for the
Properties of Water and Steam, is the set of equations with which steam turbines, boilers and power
plants are designed and their guarantees tested. It divides the pressure-temperature plane into regions
and gives each a polynomial fit, fast to evaluate, of the scientific formulation IAPWS-95 (which is the
fit to the measurements). Here it is evaluated by the Python package
[iapws](https://github.com/jjgomera/iapws) 1.5.5 (GPL-3).

**What this row is.** Not a theory. `modules/steam.py` reads the speed of sound from `IAPWS97(T, P).w` and
differentiates the library's saturation pressure numerically for the slope of the vapour-pressure curve.
The two water evals are tables computed from IAPWS-95, so the row measures the distance between the
engineers' approximation and what it approximates.

**Results** (run of 2026-12-16 UTC, no probes):

| eval | eng-iapws97 | eng-coolprop (IAPWS-95) |
|---|---|---|
| matter/water-sound-speed | PASS, chi2/dof 0.080 | PASS 0.00003 |
| matter/water-clausius-clapeyron | PASS, chi2/dof 1.15 | PASS 0.92 |

**How to read them.** In the liquid at 0.1 MPa the industrial formulation's speed of sound is above the
scientific one by 0.05 % at 290 K and 0.19 % at 340 K (1556.89 against 1554.02 m/s); in steam the two agree
to 0.01 %. That is inside the errors the eval states for the liquid (0.2 to 0.9 %, which come from
differencing a five-figure table, not from IF97). The difference is a property of IF97 and not of this package:
CoolProp's own implementation of IF97 (`IF97::Water`) gives the same numbers to 15 figures, and the two
packages' implementations of IAPWS-95 agree to 9.

**What it cannot do.** As for `eng-coolprop`: it answers for water only, from temperature and pressure,
ignores the heat capacities in the request, and declines when the density or latent heat given is not
water's. Everything else on the board is out of scope.

**Reproduce.** `uv pip install --python .venv-eng/bin/python --only-binary :all: iapws`, then
`./pe run -t eng-iapws97 -e 'matter/water*' --no-probes --no-board`.
