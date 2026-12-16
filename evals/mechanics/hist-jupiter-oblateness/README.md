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

## Results (2026-12-15, first run)

| row | how the interior is described | flattening | distance from 0.0753 ± 0.0059 (scored on the logarithmic scale of the prior) |
|---|---|---|---|
| status-quo | pressure ∝ density² (postulated), figure derived to first order: f = 15 m/(2π²) | 0.0848 ± 0.0095 (its own truncation error, not used in the score) | 1.5 σ, PASS |
| newton | uniform fluid, as the *Principia* supposes: excess (5/4) m of the polar diameter | 0.1224 | 6.2 σ, FAIL |
| every other row | | | out of scope |

Not rows, for orientation: Newton's printed figure for a uniform Jupiter (he uses a density from another
proposition, which amounts to a satellite distance near 26.8 radii) is 0.0968, 3.2 σ on the same scale; all the
mass at the centre would give m/2 = 0.056, 3.8 σ below. Pound's nights sit between the two extremes, where a
planet that grows denser inward should be.

The status quo's cell is `postulated`: the equation of state of the interior is adopted, not derived, and its
stated uncertainty covers only the truncation at first order in the rotation. Newton's FAIL is the failure of
the supposition of uniform density, which the *Principia* itself flags; it is not a failure of the inverse-square law.

## Who is favoured by its existing

Any theory that makes Jupiter denser at the centre than Newton's uniform fluid, and so the status quo, whose
account of a cold hydrogen planet does that. The author knew before building it that Newton's uniform Jupiter
(0.097 as he prints it) is flatter than Pound's (0.075) and that the modern figure of Jupiter is near Pound's:
`selected_for: [status-quo]`. A theory with no account of planetary interiors may answer with Newton's uniform
fluid and fail, or decline.

## Known weaknesses

- One case, one planet.
- **A bias common to the four observers is not in the error.** The satellite distances are in semi-diameters
  of a disc that seventeenth-century telescopes enlarged. If the true distance is larger than 24.4 radii (from
  memory, unchecked: the modern value is near 26), every theory's prediction falls by the cube of the ratio,
  about a fifth. That would move a centrally condensed planet from above Pound's value to below it, and
  would not rescue the uniform one.
- Pound's ratio is taken as it stands; an enlargement common to both diameters would make the true flattening
  larger than the measured one.
- Cassini's "about a fifteenth part" (1691) is left out of the target because it has no replicates. With it
  as a fifth value the target would be 0.0727 ± 0.0038 (its own error) in place of 0.0753 ± 0.0037.
- The input error is carried as a cube, which assumes that the flattening is proportional to the ratio of
  centrifugal force to gravity.
- The satellite distances are targets of `hist-kepler-third-law` and an input here.
