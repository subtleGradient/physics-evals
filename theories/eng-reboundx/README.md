# eng-reboundx: REBOUND with the REBOUNDx relativity force

**What it is.** [REBOUNDx](https://reboundx.readthedocs.io) 5.1.0 (GPL-3; Tamayo, Rein, Shi and
Hernandez 2020) is the library of additional effects for REBOUND: tides, radiation forces, migration and
three levels of post-Newtonian gravity. The force used here, `gr`, is the first post-Newtonian correction
for a system with one dominant mass, the cheap form used in long integrations of planetary systems.

**What this row is.** Not a theory. One function integrates the two-body orbit of the request for 415
revolutions with the force switched on and reads how far the line of apsides has turned. The speed of
light is the SI definition; the Sun's GM comes from the semi-major axis and period of the request.

**Result** (run of 2026-12-16 UTC, no probes):

| eval | eng-reboundx | general-relativity (formula) | eng-rebound (no add-on) |
|---|---|---|---|
| gravity/mercury-perihelion | PASS, 42.9808 arcsec per century (target 42.9812 +- 0.0034) | PASS, 42.9807 | FAIL, 0.0 |

The simulated advance differs from the closed formula 6 pi GM / (c^2 a (1 - e^2)) per orbit by 3 parts in
a million. With REBOUNDx's two other forms of the force the same run gives 42.9810 (`gr_potential`, a
potential that reproduces the precession only) and 42.9808 (`gr_full`, the full first-order equations, run with the same massless planet).

**How to read it.** This checks the status quo's formula with an orbit integration by code written by
other people for other purposes. It is not an independent test of general relativity: the force law in
the library *is* the post-Newtonian expansion of general relativity.

**What it cannot do here.** Only this question. The other post-Newtonian evals of the board (light
deflection, Shapiro delay, gyroscope precession, binary-pulsar timing) concern light or spin or radiation
reaction, which REBOUNDx does not model (it has a Lense-Thirring force, not tried).

**Installing.** REBOUNDx has no binary wheel; `uv pip install --python .venv-eng/bin/python reboundx`
compiles it (about a minute). Its shared object finds REBOUND's through the loader path, which `main.py`
sets before it starts the virtualenv's interpreter.
