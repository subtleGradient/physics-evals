# cross/white-dwarf-mass-radius (a slot; no data yet)

**State: skipped on every run.** `./pe run` prints `SKIP` for this eval because
`data/white-dwarfs/measured.yaml` does not exist. No measured white-dwarf mass or radius is on this machine,
and none was typed from memory (see [data/white-dwarfs/PROVENANCE.md](../../../data/white-dwarfs/PROVENANCE.md)).
Nothing here is a result.

## The question

A star that no longer burns has a mass, measured from the orbit of a companion or from the bending of
light, and an interior with two nucleons per electron. What is its radius?

## Why it needs two sectors in one calculation

The star is held up by its electrons and held together by its weight, and the radius is where the two
balance. The pressure of the electrons at zero temperature comes from the exclusion principle (they fill
momentum states up to a Fermi momentum) and, because that momentum reaches m_e c in a star of a solar mass,
from the relativistic energy of an electron. The weight comes from gravity. The radius that results
contains ħ, c, m_e, the mass of a nucleon and G in one expression; the mass at which it goes to zero is
(ħc/G)^(3/2) divided by the square of the nucleon mass, times a pure number. No theory of gravity alone
and no theory of atoms alone has an answer. This is the first question of that kind on the board.

## The data that will be used, and the error model, stated before any number is seen

Written on 2026-12-15 with no measured value available.

- Stars: white dwarfs with a dynamical mass (a visual-binary orbit with a parallax, or astrometric
  microlensing) and a radius from flux, effective temperature and parallax. The template
  [data/white-dwarfs/TEMPLATE.yaml](../../../data/white-dwarfs/TEMPLATE.yaml) names four candidates and the
  papers to fetch. Masses that come from a mass-radius relation are not admissible.
- The harness compares on the output axis, so the mass error is moved to the radius axis:
  σ² = σ_R² + (s R σ_M / M)², with s the least-squares slope of ln R on ln M through the stars in the file,
  a single number taken from the data alone. Its known weakness is that the relation steepens with mass, so
  one slope understates the mass term of the heaviest star. A theory's own slope is not used, so that the
  errors do not depend on the theory being tested.
- Verdict bands in χ² per degree of freedom: PASS up to 2, TENSION up to 4, FAIL beyond.
- Real white dwarfs are hot and have a non-degenerate envelope, which makes them a few per cent larger than
  the zero-temperature relation, the hottest most of all. The status quo's answer here is the
  zero-temperature relation, so it is flagged `approximate` and states no uncertainty of its own. It may
  well come out in tension for a hot star with a small error bar. That would be a statement about the
  approximation, and the module says so in advance.
- `counts: false` until the file exists **and** a second reader has re-read every typed value
  (`reread_by` for each star). `build.py` carries the reader's name, or `NOT RE-READ`, into each case.

`./pe selftest -e cross/white-dwarf-mass-radius` also prints SKIP today. The build and the error model are
exercised by [../tests/test_chandrasekhar.py](../tests/test_chandrasekhar.py) on three synthetic stars that
exist only inside the test.

## Who could answer it, as the rows stand today

| row | can it answer from what it has? | what it would need |
|---|---|---|
| `status-quo`, `stellar-structure` | Yes, at zero temperature: [modules/stars.py](../../../theories/status-quo/modules/stars.py). Checked against closed forms, not against stars. | The envelope and the temperature, for a fair comparison with hot stars. |
| `general-relativity`, `quantum-mechanics`, `dirac` (each alone) | No. Each has one of the two halves. | The other half. |
| `fluid4d` | No, as written. Gravity is there (P1 to P3 give Einstein's equations, whose weak-field limit is the hydrostatic equation). The electrons are not: P8 is one electron bound to a nucleus and P10 is two electrons with exchange symmetry postulated for the pair. The statistics of many electrons is not among P1 to P11. | One more postulate, the antisymmetry of the wave function of any number of electrons. It would be the status quo's, and the answer would then be the status quo's calculation, not something the medium adds. |
| `asymmetric-tensor-fork` | No, as written. Its README has a law of gravity and a level formula for atoms, and neither the exclusion principle nor a statistics of many electrons. (Judged from the README of the fork, not from the manuscripts.) | An equation of state of dense matter. If the continuum supplied one of its own, that would be a prediction of the model; otherwise it borrows. |
| `_patchwork` | No. Its lenders are sector modules (orbits and light around one body; one- and two-electron atoms), and no combination of them contains an electron gas or a star. | To staple in the status quo's finished calculation, `modules/stars.py`. The cell would then be drawn as the status quo's. |
| classical physics (no row) | No definite radius. A star of classical ideal gas is in equilibrium at any radius, with an internal temperature of order G M m_nucleon / (k R); as it radiates it shrinks and heats without limit, and cold classical matter has no pressure to stop it. This was the puzzle that the degenerate gas resolved (Fowler 1926). | Nothing classical helps. A historical row would decline, so none was added. |

## Weaknesses

- Four stars at most, one of them much heavier than the rest: the slope used in the error model is close to
  a two-point slope.
- The radii rest on model atmospheres, and the composition is assumed.
- A union can answer by borrowing the status quo's module, so the eval does not by itself separate a unified
  theory from a union. It separates rows whose sectors compose from rows whose sectors do not.
