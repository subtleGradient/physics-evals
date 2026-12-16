# mechanics/hist-kepler-third-law

**What is asked.** Several small bodies circle one large body. Their periods are given. What are their
mean distances from the centre, up to one common scale for the system?

**Data.** Three tables that Newton prints at the head of Book III of the *Principia* as "Phaenomena":
the six primary planets (periods; distances according to Kepler and according to Boulliau), the four
satellites of Jupiter (periods; distances by Borelli, by Townly with the micrometer, by Cassini with the
telescope, and by Cassini from the eclipses), and the five satellites of Saturn then known (periods and
distances by Cassini). Fifteen distances in three systems. The numbers are typed in
`data/hist-principia/book3.yaml` with the strings as printed and are checked against the HTML of the
book by `data/hist-principia/check_typed_numbers.py`. The rows that Newton computed "from the periodic
times" are typed too and are not used as targets.

**Era.** Newton. This is the measurement that the inverse-square law explained.

## Error model (written before any theory was run)

Newton prints no errors. The errors come from the replicates that he does print, by these rules.

- **Planets.** The target is the mean of Kepler's and Boulliau's distance. Two values cannot give an error
  planet by planet (for Mars they are identical), so one relative error is pooled over the five planets:
  the root mean square of half the relative difference of the two astronomers. The Earth, which is the
  unit of the table, gets the same error.
- **Satellites of Jupiter.** The target is the mean of the four observers. The relative standard deviation
  of one observer is pooled over the four satellites (root mean square); the mean of four has half of it.
- **Satellites of Saturn.** One observer. One determination is given the pooled relative standard
  deviation of one observer from the Jupiter table.
- Each system has one free scale, and the score is taken in logarithms.

The verdict is by p-value (PASS above 0.0027) because the errors are estimated from the source's own
replicates. The eval is counted.

## What the theories say

- **Newton, the status quo, general relativity:** distance proportional to the period to the power 2/3.
- **The vortex of Descartes** (row `vortex-descartes`): Newton computed what a vortex driven by a rotating
  central globe does (Book II, Proposition 52): periods as the squares of the distances, so distance
  proportional to the square root of the period. This is Newton's calculation of his rival's theory;
  Descartes gave no law of his own. It is the only sharp statement the vortex theory ever had on this.
- Theories with no mechanics of orbits are out of scope.

## Who is favoured by this eval existing

Newtonian gravitation and everything that reduces to it. Newton printed this comparison himself, and chose
the astronomers. The cells of `newton`, `status-quo` and `general-relativity` are marked `selected`:
they are a check of a known claim, not passes that could have failed.

## Known weaknesses

- The observers of Jupiter's satellites differ mostly by a common scale, which the free scale absorbs.
  The errors used include that scale spread, so they are too large for this question and the test is
  weaker than the data allow (it still separates the power 2/3 from the power 1/2 by many sigma).
- Saturn's satellites have a single observer; their error is borrowed from the Jupiter table.
- The planetary distances assume a heliocentric reduction.
- The table of planets is the one Kepler's law was found in. It is a test of a theory that explains the
  law, not of the law.
