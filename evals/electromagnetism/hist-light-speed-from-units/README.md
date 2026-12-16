# electromagnetism/hist-light-speed-from-units

**What is asked.** A quantity of electricity can be measured by the force between charges at rest or by
the force between currents. The ratio of the two units is a velocity, and it is found on a bench without
any optics. Given that ratio, what is the speed of light?

**Data.** The table of article 787 of Maxwell's *Treatise* (2nd edition, 1881, vol. II, p. 397): three
determinations of the ratio of the units (Weber and Kohlrausch 310 740 000 m/s, Maxwell 288 000 000,
W. Thomson 282 000 000) against three of the velocity of light (Fizeau 314 000 000, aberration with the
solar parallax 308 000 000, Foucault 298 360 000). The numbers are typed in
`data/hist-maxwell/units_and_light.yaml` and checked against the PDF; the numbers of the 1865 paper
(one electrical value against three optical ones) are typed there too and are not scored.

**Era.** Electric. This is the first unification of two branches of physics that was posed as a number
to be measured, and it was settled on the bench twenty years before Hertz made the waves.

## Error model (written before any theory was run)

No errors are printed. Maxwell's own judgement is that neither quantity was known well enough to say
which was the larger. The rule here uses the scatter of what he printed:

- one electrical determination has the sample standard deviation of the three electrical values;
- the target is the mean of the three optical values, and its error, the sample standard deviation of the
  three over the square root of three, is common to the three comparisons (a full covariance is given).

One case, three numbers. The eval is counted: the errors come from replicates printed in the source.

## What the theories say

- **Maxwell's theory, and the status quo that contains it:** the speed of light in air equals the ratio.
- **Theories of light without electricity** (an emission theory, an elastic ether) and **theories of
  electricity without light** (action at a distance) have nothing that connects the two numbers. They are
  out of scope. That is the result the eval is here to show: the cell is empty for everything before 1862.
- Nobody fails. A theory would fail by asserting another relation (say, that light travels at Weber's
  constant, which is the ratio times the square root of two); no such theory of light was proposed.

## Who is favoured by this eval existing

Maxwell's theory and its descendants; the table was printed to make this point, and the answer was known
to whoever added the eval (cells marked `selected`).

## Known weaknesses

- Three numbers with errors of five per cent. The test is of the order of magnitude and of the first
  digit, as Maxwell said. The later measurements that made it a test at a part in ten thousand (Rosa and
  Dorsey at the Bureau of Standards, 1907, against Michelson's velocity of light; from memory) are not on
  this machine.
- Two of the three electrical values rest on the same unit of resistance, so they are not independent;
  the rule treats them as if they were.
- A theory that returns the ratio unchanged passes. The eval cannot tell a derivation from the assertion.
