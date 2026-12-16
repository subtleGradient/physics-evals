# atomic/muonic-hydrogen-lamb-shift

**Question.** A muon is bound to a proton. Given the proton's rms charge radius as electrons measure
it, how far does the 2P1/2 level lie above the 2S1/2 level?

**Why this eval.** In 2010 the answer computed from the electron-side radius of the time missed the
first laser measurement in muonic hydrogen by several standard deviations: the "proton radius
puzzle". The eval asks that question with today's electron-side radius. It is the one place on the
board where a nuclear size, measured with one lepton, must predict an atomic interval of another.

**Data.** Target: E(2P1/2) − E(2S1/2) = 202.3706(23) meV (CREMA 2013), typed from CODATA 2022,
Table XIV item C1, PDF p. 21; the review of Antognini, Hagelstein and Pascalutsa prints the same
number (Eq. 37, p. 17). Input radius: r_p = 0.8529(43) fm, CODATA 2022, Table XVI, column "No
muonic atom data", p. 22: the 2022 least-squares adjustment of all electronic hydrogen and deuterium
transition frequencies, run without the muonic data. Typed file:
[`data/muonic-atoms-typed/lamb_shifts_and_radii.yaml`](../../../data/muonic-atoms-typed/lamb_shifts_and_radii.yaml).

**Error model, stated before any theory was run.** sigma = hypot(0.0023 meV, |dE/dr| × 0.0043 fm) =
0.038 meV, with dE/dr = 2 C r and C = −5.2259 meV/fm² printed in CODATA 2022, Table XV. The
input's uncertainty is sixteen times the measurement's. The slope is a number from the theory under
test; see `theory_laden` in [eval.yaml](eval.yaml) for why that is acceptable and what it costs a
row with another coefficient.

**Why this input is the counted one.** Which electron-side radius is handed over decides the verdict,
so the builder must not pick among single analyses. The counted input is the latest adjustment of
all electronic spectroscopy by CODATA, with CODATA's own expansion factor of 1.7 for the scatter
among those measurements. It leaves out electron scattering, which CODATA dropped in 2022 because
there is no agreed way to extract a radius from the cross sections (p. 3). Every other electron-side
radius printed in the owner's papers is asked in
[muonic-lamb-shift-by-radius-source](../muonic-lamb-shift-by-radius-source/README.md), not counted.

**What a cell of the status quo means here.** The status quo takes the three coefficients of the
published formula E = E_QED + C r² + E_NS (CODATA 2022, Table XV, from Pachucki et al. 2024) and
does not compute them. Its cell tests the arithmetic from radius to energy of that formula and the
consistency of two radii, not bound-state QED computed in this repository. The outcome was known
in advance: CODATA prints "2.8 σ" next to the table.

**History, to be read next to the cell.** With the inputs of 2010 the same question failed by four to
seven sigma (see the view). The counted cell does not say that the puzzle never existed. It says
that the electron-side data as adjusted in 2022 no longer exclude the muonic value at three sigma.

**First runs (2026-12-15; eval and modules committed before the status quo was run).**

| row | answer, meV | distance | verdict |
|---|---|---|---|
| measured (CREMA 2013) | 202.3706 ± 0.0023; eval sigma 0.0384 with the input radius | | |
| `status-quo` (lookup of the published formula) | 202.2618 ± 0.0025 (its own) | 2.83 σ | PASS, marginal: TENSION if the errors were 10 % smaller |
| `muonic-leading-order` (one-loop vacuum polarization + leading finite size, computed here) | 201.2266 | 29.8 σ | FAIL |
| `asymmetric-tensor-fork` | declines: "no statement on intervals within a shell, no vacuum polarization and no effect of the proton's size" | | out of scope |

The second row is what this repository can derive by itself; the 1.04 meV between it and the first
is quoted. `muonic-leading-order` was run once before it was committed, by oversight; nothing in it
was changed afterwards.

**Known weaknesses.** One number. The input and the slope are theory-laden. The radius "from
electrons" of 2022 rests on a set of hydrogen measurements that disagree among themselves (hence the
expansion factor). No rival theory on the board is expected to answer.
