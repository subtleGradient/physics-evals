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

What a cross-sector eval can and cannot show. It can show whether a theory's sectors compose: whether its
account of matter yields a pressure that its account of gravity can balance. It cannot by itself tell a
unified theory from a union, because a union can borrow the finished calculation from the status quo; the
board then draws that cell as the status quo's, which is the honest reading.
