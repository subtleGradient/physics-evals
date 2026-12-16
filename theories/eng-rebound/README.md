# eng-rebound: REBOUND behind an adapter

**What it is.** [REBOUND](https://rebound.readthedocs.io) 5.2.2 (GPL-3) is an N-body integrator written
by Hanno Rein and collaborators. Planetary dynamicists use it for the long-term stability of planetary
systems, rings, planet formation and the orbits of small bodies. Its default integrator, IAS15, is a
15th-order adaptive scheme whose error stays at machine precision over billions of orbits.

**What this row is.** Not a theory. `modules/orbits.py` sets up point masses, integrates, and reads the
answer off the final state. The physics inside is Newton's inverse-square attraction and nothing else
(`same_physics_as: newton` on every cell). No constant of gravitation is used: each run has G = 1 and a
central mass fixed by the orbit in the request.

**Results** (run of 2026-12-16 UTC, no probes):

| eval | eng-rebound | how | `newton` row |
|---|---|---|---|
| mechanics/principia-third-law | PASS, chi2/dof 0.73 | bodies placed on circles with the given periods, integrated one period, checked to close | PASS 0.73 |
| mechanics/moon-test | PASS, 15.009 Paris feet against 15.096 +- 0.463 | central mass from the Moon's orbit; a stone released at one radius, integrated one second | PASS, same |
| dynamics/solar-system-extra-acceleration | PASS, 0 | simulated acceleration minus inverse-square | PASS |
| gravity/mercury-perihelion | **FAIL**, 0.0 arcsec per century against 42.981 +- 0.003 | two bodies, 415 revolutions, line of apsides from the final state | FAIL, 0 |
| mechanics/cavendish-earth-density-1798 | out of scope | the code takes G as an input; the question forbids it | out of scope |

**How to read them.** The library and the historical row `newton` give the same answers, one by
integration and one by formula: the formulas in `theories/newton` are checked by a code that does not
know them. The failure on Mercury is the right failure: a Newtonian integrator that conserves the
Laplace-Runge-Lenz vector to rounding turns the ellipse by exactly nothing. `eng-reboundx` is the same
integrator with a relativistic force added, and passes.

**What it cannot do here.** Light, clocks, gravitational waves, anything that is not a point mass moving
under forces. REBOUND could answer N-body questions the board does not ask (the precession of Mercury's
perihelion *caused by the other planets*, about 530 arcsec per century (recalled from memory, not from a
file here), which the eval subtracts beforehand; the
stability of a resonant chain), and those need initial conditions that are not on this machine (no
ephemeris file: JPL Horizons is not reachable from here).

**Reproduce.** `uv pip install --python .venv-eng/bin/python --only-binary :all: rebound`, then
`./pe run -t eng-rebound -e 'mechanics/*' -e 'gravity/mercury*' -e 'dynamics/solar*' --no-probes --no-board`.
