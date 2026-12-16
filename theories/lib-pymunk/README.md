# lib-pymunk: a 2D game physics engine (Chipmunk2D)

**What the code is.** [pymunk](http://www.pymunk.org) 7.4.0, the Python binding of Chipmunk2D: rigid
bodies, joints and contacts in two dimensions, advanced with a fixed time step by a semi-implicit Euler
integrator and an iterative impulse solver.

**Who uses it.** Two-dimensional games, teaching simulations, and reinforcement-learning environments.

**What it is asked.** One eval, mechanics/hist-pendulum-collisions (Newton's pendulum trials on impact,
shown and not counted): given the motions (mass times speed) of two bodies before they meet and the first
body's motion after, what is the second body's motion after? An engine needs bodies and an elasticity, and
the question gives neither, because Newton gives neither for his examples. modules/collisions.py therefore
takes two equal bodies of unit mass and searches the engine's own elasticity setting (bisection between
its two ends) until the simulated first body leaves as the trial says; the answer is the simulated second
body's motion in that run. No law of impact is written in the adapter. If the engine keeps the sum of the
motions the adapter's choices cannot matter.

**Last run (no probes, 2026-12-15).** PASS on all three trials: 7.000, 8.000, 14.000 parts against Newton's
7, 8, 14 (errors 0.4 to 0.5). The sum of the motions is kept to rounding (1e-12). The elasticity the search
lands on is 0.5556 in the first two trials, which is the 5 to 9 that Newton measured for balls of wool, and
1.0 in the third. With step 1/60 s as in the library's examples; nothing else was set except zero gravity
and zero friction.

**What the row shows.** An impulse-based game engine gets the bookkeeping of impact exactly right, and its
coefficient of elasticity behaves as Newton says a material's does: one ratio of relative velocities,
whatever the speeds. What a fixed-step integrator gets wrong (energy drift of a pendulum, the period of an
orbit, stacking) is not probed by this eval; no eval on the board has a time or a period a rigid-body
engine can be asked.

**What it cannot do.** Gravity is one uniform vector: there is no law of gravitation, so the Moon test and
Kepler's law are not its to answer, and nothing in the other packs is either. It does not know how elastic
wool or glass is; that is a number the user types in.

**What it costs.** libraries: [pymunk], charged whole ('./pe info -t lib-pymunk' prints the bits; the table
in docs/ENGINEERING_CODES.md has them).

**Who is favoured.** Nobody new: the engine contains Newton's third law in its contact solver, and the
eval is Newton's.
