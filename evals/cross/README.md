# Cross pack: questions that need two sectors in one calculation

Every other eval on the board can be answered from one sector of physics: a gravity eval needs no quantum
mechanics and an atomic eval needs no gravity. That is why a union of sector theories with nothing tying
them together (the fixture [`_patchwork`](../../theories/_patchwork/)) scores as well as a theory that
claims to unify them ([journal/0007](../../journal/0007-out-of-scope-a-fork-and-what-unified-means.md)).
This pack is for evals in which one number needs two or more sectors at once, so that a theory has to
connect its sectors in order to answer.

The pack has two evals with data and one slot that is skipped on every run until measured values are supplied.

| eval | sectors needed in one formula | state |
|---|---|---|
| [big-g-matter-wave](big-g-matter-wave/) | the gravitational potential of a source inside the wave equation of one atom on two paths | counted; one case: the G read by the Florence rubidium gradiometer (2013) against the mean of 16 measurements with macroscopic bodies, error 193 ppm including the scatter of the macroscopic set |
| [primordial-helium](primordial-helium/) | the expansion rate of a radiation-filled universe (gravity), the weak rates between neutrons and protons (particle), the binding of the deuteron (nuclear) | counted; one case: 4 n_He / n_b = 0.2486 ± 0.0039 (random-effects combination of the three analyses quoted by Planck 2018, which disagree) from the baryon density, the radiation temperature and the neutron lifetime |
| [white-dwarf-mass-radius](white-dwarf-mass-radius/) | quantum statistics of electrons, special relativity, gravity | slot, skipped: no measured mass and radius on this machine |

The observable is in [OBSERVABLES.md](OBSERVABLES.md). The checks of the status quo's calculation that need no
data are in [tests/](tests/): `python3 -m unittest discover -s evals/cross/tests`.

State on 2026-12-15 (own runs, not the board):

| eval | status quo | other rows |
|---|---|---|
| big-g-matter-wave | PASS, 1.6 σ (the atom value is the lowest of the 17 G values of its table) | none answers; the parts (general relativity alone, quantum theory alone, ...) are out of scope. No published theory on this machine says atoms gravitate differently, so no row fails |
| primordial-helium | PASS, 1.3 σ, flagged approximate: its own integration gives 0.2436 ± 0.0064 against 0.2486 ± 0.0039; professional codes print 0.2467 | strained-spacetime 0.2582, +2.5 σ (registered before its run; borrowed integration, its own expansion rate). milne, rh-ct, dirac-milne decline with the reason. No historical row fails: no file here states what the neutron-start theory or the steady state gave |

Both evals are single measurements. Both can be passed by any theory in which gravity couples to everything alike and the
early universe was hot; what they add is a place where a row must connect two of its sectors in one calculation before it
may answer at all. Only the status quo can earn the first cell (every other correct answer is its twin); the second can
be earned or lost by a row with its own expansion law.

What a cross-sector eval can and cannot show. It can show whether a theory's sectors compose: whether its
account of matter yields a pressure that its account of gravity can balance. It cannot by itself tell a
unified theory from a union, because a union can borrow the finished calculation from the status quo; the
board then draws that cell as the status quo's, which is the honest reading.
