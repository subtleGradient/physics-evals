# mechanics/hist-moon-test

**What is asked.** A small body circles a large sphere at a known number of radii in a known time, and
the circumference of the sphere is known. How far does a stone fall in its first second at the surface?

**Data.** The numbers of Proposition IV of Book III of the *Principia*: the Moon's distance in radii of
the Earth according to five astronomers, the sidereal month (27 d 7 h 43 min), the circumference of the
Earth by the French survey (123 249 600 Paris feet), and the fall in one second that follows from Huygens's
seconds pendulum at Paris (15 Paris feet 1 inch 1 7/9 lines). One case. Typed in
`data/hist-principia/book3.yaml`, checked against the HTML of the book.

**Era.** Newton. This is the calculation that made the weight of a stone and the orbit of the Moon one force.

## Error model (written before any theory was run)

Newton prints no error. He lists five values of the Moon's distance (59, 60, 60 1/3, 60 2/5, and Tycho's
corrected to about 60 1/2) and adopts 60. Here the input is the mean of the five, and the relative error of
the comparison is three times their relative standard deviation, because the predicted fall goes as the
cube of the distance in radii. The rounding of the pendulum length is added in quadrature and is negligible.
The eval is counted: the error comes from replicates printed in the source.

## What the theories say

Any theory with an inverse-square attraction answers pi x (distance in radii)^3 x circumference / period^2
for the fall in the first second. No other row of the board has an answer: this eval sorts theories into
those that join the sky to the ground and those that do not.

## Who is favoured by this eval existing

Newton, and everything that reduces to Newton. He chose the inputs. Historians have shown that the value 60 was
chosen so that the agreement would be to the inch (R. S. Westfall, "Newton and the fudge factor", Science
179, 751 (1973); cited from memory, not on this machine), and the agreement he prints (15 1/12 feet
against 15 feet 1 inch 1 7/9 lines) is better than the astronomers he lists could support. The eval
does not use his 60 and does not claim his precision: with the spread of the astronomers the test is good
to about 3 per cent, and the plain calculation (15.04 Paris feet) lands a third of a per cent below the pendulum (15.10).

## Known weaknesses

- One case, and a weak one: 3 per cent. It is here because it is the first unification in physics, not
  because it is sharp.
- The target leans on the mechanics of the pendulum.
- The Moon's mass, the Sun's perturbation and the Earth's rotation are left out on both sides (each a per
  cent or less).
- **A blind draw from the prior is not a FAIL about one time in 45.** In detail: one number with an error of
  3 per cent on a logarithmic prior six decades wide, so 2.2 per cent of the prior is PASS or TENSION and
  1.3 per cent is PASS (computed from the window and checked with 20 000 draws through the scoring code; the
  independent reviewer's Monte Carlo gave 2.2 per cent for not-FAIL). The prior was not widened to hide
  this. A PASS on this eval alone is weak evidence.
