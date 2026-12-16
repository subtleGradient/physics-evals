# newton-earth-density-guess

One sentence of the *Principia* (Book III, Prop. X), kept as a row because it answers an eval that the row
`newton` cannot: Cavendish's measurement of the Earth's density, asked without the constant of gravitation.

Newton's theory of gravitation does not give the density of the Earth; it needs the constant that Cavendish
measured. What Newton offered in 1687 was an estimate from geology: rocks are about twice as dense as water,
ores three to five times, the heavier matter sank to the centre, so the whole is "five or six times" water.
The row returns 5.5 with a stated uncertainty of 0.5.

It is a guess. On `mechanics/cavendish-earth-density-1798` the strict verdict uses the measurement's error alone:
5.5 is one standard deviation from Cavendish's 5.448 +- 0.05, a PASS (chi-squared 1.07 in the run of 2026-12-16).
That this would pass was known when the row was added, so the eval names the row under `selected_for`. The harness
flags the row as not responding to its inputs, which is right. It is on the board for the historical record and as a reminder that a
right number is not a derivation.
