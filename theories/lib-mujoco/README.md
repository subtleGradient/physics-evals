# lib-mujoco: the robotics simulator MuJoCo

**What the code is.** [MuJoCo](https://mujoco.org) 4.1.0 (Todorov, Erez and Tassa; developed by Google
DeepMind and open source since 2022): articulated rigid bodies in generalized coordinates with soft,
convex contact dynamics, default time step 0.002 s. Installed from PyPI (mujoco and mujoco-core).

**Who uses it.** Robotics, biomechanics and nearly all of reinforcement-learning research on locomotion
and manipulation.

**What it is asked.** One eval, mechanics/hist-pendulum-collisions (Newton's pendulum trials on impact,
shown and not counted): given the motions (mass times speed) of two bodies before they meet and the first
body's motion after, what is the second body's motion after? An engine needs bodies and an elasticity, and
the question gives neither, because Newton gives neither for his examples. modules/collisions.py therefore
takes two equal bodies of unit mass and searches the engine's own elasticity setting (bisection between
its two ends) until the simulated first body leaves as the trial says; the answer is the simulated second
body's motion in that run. No law of impact is written in the adapter. If the engine keeps the sum of the
motions the adapter's choices cannot matter.
MuJoCo has no coefficient of restitution: a contact is a spring and a damper set by 'solref' (time
constant and damping ratio). The time constant is left at the default 0.02 s and the searched setting is
the damping ratio.

**Last run (no probes, 2026-12-15).** PASS on all three trials: 7.000000, 8.000000, 14.000000 parts against
Newton's 7, 8, 14 (errors 0.4 to 0.5). The sum of the motions is kept to rounding (1e-14).

**What the search found, which is the finding.** To make the first body leave as in the first trial
(closing speed 9) the damping ratio has to be 0.254; for the second trial (closing speed 18, the same
ratio of relative velocities, 5 to 9) it has to be 0.179; for the third (perfectly elastic) 0.075. Newton
reports that a material returns "a relative velocity which is in a given ratio to that relative velocity
with which they met": one number per material. MuJoCo's soft contact has no such number; the same setting
gives a different bounce at a different speed. And below a damping ratio of about 0.07 at the default time
step the contact creates motion: at 0.05 two bodies that meet at 9 part at 29, and at 0.01 at 890, the sum
of the motions still exact. Momentum is built into the solver; energy is not.

**What the row shows.** The engine most used to train robots keeps the third law exactly and does not
contain the empirical law of restitution; its contacts are a numerical regularization, documented as
such, and a user who needs a bounce tunes it per situation.

**What it cannot do.** Gravity is one uniform vector: there is no law of gravitation, so the Moon test and
Kepler's law are not its to answer, and nothing in the other packs is either. It does not know how elastic
wool or glass is; that is a number the user types in.

**What it costs.** libraries: [mujoco], charged whole ('./pe info -t lib-mujoco' prints the bits; the table
in docs/ENGINEERING_CODES.md has them).

**Who is favoured.** Nobody new: the engine contains Newton's third law in its contact solver, and the
eval is Newton's.
