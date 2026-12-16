# lib-box2d: the 2D game physics engine (Box2D)

**What the code is.** Box2D 2.3 (Erin Catto) through its Python binding pybox2d 2.3.10: rigid bodies,
joints and contacts in two dimensions, single precision, fixed time step, sequential-impulse solver.

**Who uses it.** Most two-dimensional games and game frameworks of the last fifteen years.

**What it is asked.** One eval, mechanics/hist-pendulum-collisions (Newton's pendulum trials on impact,
shown and not counted): given the motions (mass times speed) of two bodies before they meet and the first
body's motion after, what is the second body's motion after? An engine needs bodies and an elasticity, and
the question gives neither, because Newton gives neither for his examples. modules/collisions.py therefore
takes two equal bodies of unit mass and searches the engine's own elasticity setting (bisection between
its two ends) until the simulated first body leaves as the trial says; the answer is the simulated second
body's motion in that run. No law of impact is written in the adapter. If the engine keeps the sum of the
motions the adapter's choices cannot matter.

**Last run (no probes, 2026-12-15).** PASS on all three trials: 7.000000, 8.000000, 13.999999 parts against
Newton's 7, 8, 14 (errors 0.4 to 0.5); the last digit is single precision. The restitution the search lands
on is 0.5556 in the first two trials (Newton's 5 to 9 for wool) and 1.0 in the third. Step 1/60 s with 8
velocity and 3 position iterations, the values of the Box2D manual; zero gravity and zero friction.

**What the row shows.** The same as lib-pymunk: the bookkeeping of impact is exact, and restitution is one
ratio. Box2D is known to treat slow impacts (closing speed under its velocity threshold of 1 m/s) as dead;
the trials here close at 9 to 18 units and do not reach that regime, and no eval asks it.

**What it cannot do.** Gravity is one uniform vector: there is no law of gravitation, so the Moon test and
Kepler's law are not its to answer, and nothing in the other packs is either. It does not know how elastic
wool or glass is; that is a number the user types in.

**What it costs.** libraries: [box2d], charged whole ('./pe info -t lib-box2d' prints the bits; the table
in docs/ENGINEERING_CODES.md has them).

**Who is favoured.** Nobody new: the engine contains Newton's third law in its contact solver, and the
eval is Newton's.
