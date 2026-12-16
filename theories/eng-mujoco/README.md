# eng-mujoco: a robotics physics engine asked about orbits

**What it is.** [MuJoCo](https://mujoco.org) 4.1.0 (Apache-2.0; Todorov, Erez and Tassa 2012, maintained
by Google DeepMind) simulates articulated rigid bodies with contacts, tendons and actuators. It is the
standard engine of robotics research and reinforcement learning (legged locomotion, manipulation), and
it is used to design controllers that then run on real robots.

**What this row is.** Not a theory and not a model of gravitation: MuJoCo's gravity is one uniform
vector. The adapter switches it off and adds an inverse-square pull on one free body through the engine's
passive-force callback, the documented hook for user forces, which the integrator evaluates at each of
its stages. The inverse-square law is **the adapter's**; the equations of motion and the fourth-order
Runge-Kutta stepping are the engine's. Every answer is read off a simulation.

**Results** (run of 2026-12-16 UTC, no probes):

| eval | eng-mujoco | how |
|---|---|---|
| mechanics/principia-third-law | PASS, chi2/dof 0.73 | for each period, the radius whose simulated revolution takes that long (secant rule on simulated periods) |
| mechanics/moon-test | PASS, 15.009 Paris feet (target 15.096 +- 0.463) | GM from the simulated lunar orbit; a stone stepped for one second at the default 2 ms |
| gravity/mercury-perihelion | **FAIL**, +0.0003 arcsec per century (target 42.981 +- 0.003) | ten revolutions at 4000 steps each, line of apsides from the final state |

**What the engine says about Mercury depends on how it is used** (ten revolutions each):

| integrator, how the force is applied | steps per revolution | simulated advance, arcsec per century |
|---|---|---|
| Runge-Kutta, force in the passive callback (this row) | 1 000 | +0.08 |
| the same | 4 000 | +0.0003 |
| Euler (MuJoCo's default), force written to `xfrc_applied` once per step | 1 000 | -6 092 |
| the same | 4 000 | -382 |
| Runge-Kutta, force written to `xfrc_applied` once per step | 1 000 | +316 925 |
| the same | 4 000 | +113 901 |

The last two rows are the trap: a force that is held constant across the stages of a Runge-Kutta step
makes the scheme first order, and the ellipse turns forward by a quarter of a turn per century; the
eccentricity drifts too (0.206 to 0.247 in ten revolutions at 1000 steps). With the force in the
callback the engine conserves the ellipse to a thousandth of an arcsecond per century, and then its
answer is Newton's: none. Nothing in a rigid-body engine knows about the 43 arcsec.

**What it cannot do.** Gravitation beyond what the adapter supplies; light; fields. The engine's own
subject (contact, friction, actuated chains) is not asked about by any eval on the board.

**Reproduce.** `uv pip install --python .venv-eng/bin/python --only-binary :all: mujoco`, then
`./pe run -t eng-mujoco -e 'mechanics/*' -e 'gravity/mercury*' --no-probes --no-board`.
