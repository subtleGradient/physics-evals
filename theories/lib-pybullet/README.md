# lib-pybullet: the Bullet physics engine

**What the code is.** Bullet (Erwin Coumans) through pybullet 3.2.7, built from source on this machine (no
wheel for this Python; the build took twenty minutes): rigid and articulated bodies in three dimensions,
fixed time step of 1/240 s by default, iterative constraint solver.

**Who uses it.** Games and film effects; robotics and reinforcement-learning research (it was the standard
free simulator for robot learning before MuJoCo was opened).

**What it is asked.** One eval, mechanics/hist-pendulum-collisions (Newton's pendulum trials on impact,
shown and not counted): given the motions (mass times speed) of two bodies before they meet and the first
body's motion after, what is the second body's motion after? An engine needs bodies and an elasticity, and
the question gives neither, because Newton gives neither for his examples. modules/collisions.py therefore
takes two equal bodies of unit mass and searches the engine's own elasticity setting (bisection between
its two ends) until the simulated first body leaves as the trial says; the answer is the simulated second
body's motion in that run. No law of impact is written in the adapter. If the engine keeps the sum of the
motions the adapter's choices cannot matter.

**Last run (no probes, 2026-12-15).** PASS on all three trials: 7.0000, 8.0000, 13.9988 parts against
Newton's 7, 8, 14 (errors 0.4 to 0.5). The sum of the motions is kept to rounding. The restitution the
search lands on is 0.5558 and 0.5557 in the first two trials (Newton's 5 to 9 is 0.5556) and 1.0 in the
third, where the engine's most elastic impact leaves the first body with 5.0012 instead of 5: its
restitution falls short of its setting by a few parts in ten thousand.

**One default was overridden, and it matters.** As shipped, pybullet damps free motion (linear damping
0.04): a body moving at 9 units in empty space without gravity has 6.39 left after one second, a loss of
29 per cent, in plain violation of the first law. It is a game setting, meant to make scenes settle. The
adapter sets the damping to zero (declared in the module's text); with the default the answer to the first
trial is 5.3 instead of 7 for one second of flight, and depends on how long the bodies fly.

**What the row shows.** The contact solver keeps the sum of the motions; the defaults around it do not keep
a free body moving. An engine tuned to look right is not, as shipped, an engine that is right.

**What it cannot do.** Gravity is one uniform vector: there is no law of gravitation, so the Moon test and
Kepler's law are not its to answer, and nothing in the other packs is either. It does not know how elastic
wool or glass is; that is a number the user types in.

**What it costs.** libraries: [pybullet], charged whole: 777.5 million bits (the package ships its example meshes and robot models) of description length
(the table in docs/ENGINEERING_CODES.md).

**Who is favoured.** Nobody new: the engine contains Newton's third law in its contact solver, and the
eval is Newton's.
