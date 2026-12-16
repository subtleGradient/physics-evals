# eng-pymunk: a 2D game physics engine asked about orbits

**What it is.** [Pymunk](https://www.pymunk.org) 7.4.0 (MIT) is the Python binding of Chipmunk2D, a
rigid-body engine for two-dimensional games: bodies, shapes, collisions, joints, and a fixed-step
integrator (semi-implicit Euler). It is used in games, in teaching and in 2D robotics toy problems.

**What this row is.** Not a theory and not a model of gravitation. A game engine's "gravity" is one
vector pointing down. Games with planets give each body a velocity function that adds an
inverse-square pull every frame; Pymunk's own example `planet.py` does this, and so does
`modules/orbits.py`. So the inverse-square law here is **the adapter's**; what the engine contributes
is F = m a in two dimensions and its time stepping. Every answer is read off a simulation.

**Results** (run of 2026-12-16 UTC, no probes):

| eval | eng-pymunk | how |
|---|---|---|
| mechanics/principia-third-law | PASS, chi2/dof 0.73 | for each period, the radius whose simulated revolution takes that long (8000 steps per revolution, secant rule) |
| mechanics/moon-test | PASS, 14.759 Paris feet (target 15.096 +- 0.463) | GM from the simulated lunar orbit; a stone stepped for one second at 60 frames per second |
| gravity/mercury-perihelion | **FAIL**, -0.0008 arcsec per century (target 42.981 +- 0.003) | ten revolutions at 8000 and 16000 steps, extrapolated to zero step |

**What the engine says about Mercury, before extrapolation.** Semi-implicit Euler turns a Kepler ellipse
*backwards*, by an amount proportional to the square of the step:

| steps per revolution | simulated advance, arcsec per century |
|---|---|
| 60 | -3 636 945 |
| 1 000 | -6 100 |
| 8 000 | -95.5 |
| 16 000 | -23.9 |
| limit of zero step (Richardson, from the last two) | -0.0008 |

A game that steps Mercury 60 times per orbit gets a perihelion that regresses by nearly three turns per century, of
the wrong sign and 85 000 times the relativistic effect. The artefact equals the measured 43 arcsec in
size near 12 000 steps per revolution. In the limit the engine's answer is Newton's: none. The row
reports the limit, because the raw number is a statement about the step, not about the engine's physics.

**The Moon test is 1.7 % low** (14.76 against REBOUND's 15.01): Chipmunk moves the stone with the
velocity of the previous frame, so after 60 frames it has fallen (1 - 1/60) of g t^2 / 2. Inside the
eval's 3 % error.

**What it cannot do.** Anything in three dimensions, anything that is not rigid bodies under forces.
The engine's own strengths (collisions, friction, joints) are not asked about by any eval on the board; an
eval on a measured collision or a measured pendulum would be the place to test them.

**Reproduce.** `uv pip install --python .venv-eng/bin/python --only-binary :all: pymunk`, then
`./pe run -t eng-pymunk -e 'mechanics/*' -e 'gravity/mercury*' --no-probes --no-board`.
