# mechanics/hist-jupiter-oblateness

**What is asked.** A fluid planet turns in a known time; a satellite circles it in a known time at a known
number of the planet's radii. How flat is the planet? The theory is not told how the matter is distributed
inside: a theory of gravitation and matter has to say.

**Why it is in the pack.** It is the third measured table of the Newton era in Book III of the *Principia*,
after Kepler's third law and the Moon test, and the only one where Newton's own number does not fit: he
computes the figure of a uniformly dense Jupiter (diameters as 10⅓ to 9⅓), prints Pound's measurements beside
it (12 to 11, 13¾ to 12¾, 12⅔ to 11⅔, 14½ to 13½) and concludes that Jupiter must be denser inside.

**Data.** *Principia*, Book III, Proposition XIX: the rotation of Jupiter (9 h 56 min) and Pound's table of
1719 (greatest and lesser diameter on four nights, with a micrometer on a 123-foot telescope); Phaenomenon I:
the period of the outermost satellite and its distance in semi-diameters of Jupiter by four observers (typed
by the first pass for `hist-kepler-third-law`). One case. New typed numbers in `data/hist2-principia/`,
checked against the source by `check_typed_numbers.py`.

**Era.** Newton's.

## What is input, what is predicted, what is measured

| | quantity | from |
|---|---|---|
| input | rotation period, 9 h 56 min | spots on the disc |
| input | period of the outermost satellite, 16 d 16 h 32 min 9 s | eclipses |
| input | its distance, 24.42 semi-diameters of Jupiter (mean of 24⅔, 24.72, 23, 25.3) | Borelli, Townly, Cassini twice |
| predicted | (greatest − lesser diameter)/greatest | the theory, with its own account of the planet's interior |
| measured | 0.0753 (nights: 0.0836, 0.0701, 0.0793, 0.0682) | Pound's micrometer, 1719 |

The inputs give a ratio of centrifugal force to gravity at the equator of 0.112.

## Error model (written before any theory was run)

- Target: mean of the four nights; their sample standard deviation divided by √4: 4.9 %.
- Input: mean of the four observers' distances; their standard deviation divided by √4, 2.0 %, which enters
  the comparison as its cube: 6.1 %.
- In quadrature: 7.8 %, 0.0059. The periods are taken as exact.

The eval is counted: both terms come from replicates printed in the source.

## The data leave the interior free (reviewer audit-3, on the red commit)

The inputs give m = 0.1116, and the target accepts any coefficient f/m from 0.53 to 0.85 at three standard
deviations. Theories of a gravitating fluid can say anything from 0.50 (all the mass at the centre) to 1.25
(uniform density). The question does not say what the planet is made of. A row that computes the equation of
state of the planet's matter answers a two-sector question; a row that picks a density law is choosing a
number in [0.5, 1.25] with the answer in view. The status quo here does the second: its interior (pressure ∝
density², a cold planet of hydrogen and helium) is **postulated**, and its cell is marked `selected`. This
paragraph was asked for before any theory answered; it was written a minute after the first answers were
committed, and nothing in the eval was changed by it.

## Results (2026-12-15)

Scored on the logarithmic scale of the prior, against 0.0753 ± 0.0059 (7.8 %).

| row | how the interior is described | flattening | distance |
|---|---|---|---|
| status-quo | pressure ∝ density² (postulated); figure derived to first order, f = 15 m/(2π²) = 0.76 m | 0.0848 (± 0.0095, its own truncation error, not used in the score) | 1.5 σ above, PASS |
| newton | uniform fluid, **as Newton printed it**: by proportion from the Earth with his own density of Jupiter (diameters as 10⅓ to 9⅓) | 0.0969 | 3.2 σ above, TENSION (3.7 σ on a linear scale) |
| every other row | | | out of scope |

Not rows, not scored, for orientation:

| what | flattening | distance |
|---|---|---|
| the uniform fluid with this eval's satellite input (m = 0.1116): (5/4) m read as the flattening | 0.140 | 7.9 σ (10.9 on a linear scale) |
| the same read as the excess over the polar diameter | 0.122 | 6.2 σ |
| all the mass at the centre, m/2 | 0.056 | 3.8 σ below |
| **status quo with the modern satellite distance** (about 26.3 radii, from memory, unchecked; m = 0.089) | 0.068 | 1.3 σ **below** |
| uniform fluid with that distance, (5/4) m | 0.112 | 5.1 σ |

The fourth line matters: the bias of the seventeenth-century distances is larger than the error of the eval
and moves every prediction by a fifth. The status quo's answer goes from 1.5 σ above Pound to 1.3 σ below; no
verdict flips. Newton's printed figure misses Pound by 3 to 4 σ, not by 6 to 11: he used a density of Jupiter
from another proposition (equivalent to a satellite near 26.8 radii), and the first run of this eval, in
which the `newton` row was given the uniform-fluid formula with the eval's inputs (0.122, FAIL at 6.2 σ),
overstated how badly he missed. On the reviewer's ruling the row now answers what Newton printed; it does not
move with the satellite inputs and is flagged for that.

Newton's TENSION is the failure of the supposition of uniform density, which the *Principia* itself flags
("if its body be denser ... its diameters may be to each other as 12 to 11, or 13 to 12, or perhaps as 14 to
13"); it is not a failure of the inverse-square law.

## Who is favoured by its existing

Any theory that makes Jupiter denser at the centre than Newton's uniform fluid, and so the status quo, whose
account of a cold hydrogen planet does that. The author knew before building it that Newton's uniform Jupiter
(0.097 as he prints it) is flatter than Pound's (0.075) and that the modern figure of Jupiter is near Pound's:
`selected_for: [status-quo]`. A theory with no account of planetary interiors may answer with Newton's uniform
fluid and fail, or decline.

## Known weaknesses

- One case, one planet.
- **A bias common to the four observers is not in the error**, and it is larger than the error: see the
  second table of the results. The satellite distances are in semi-diameters of a disc that
  seventeenth-century telescopes enlarged.
- Pound's ratio is taken as it stands; an enlargement common to both diameters would make the true flattening
  larger than the measured one.
- Cassini's "about a fifteenth part" (1691) is left out of the target because it has no replicates. With it
  as a fifth value the target would be 0.0727 ± 0.0038 (its own error) in place of 0.0753 ± 0.0037.
- The input error is carried as a cube, which assumes that the flattening is proportional to the ratio of
  centrifugal force to gravity.
- The satellite distances are targets of `hist-kepler-third-law` and an input here.
