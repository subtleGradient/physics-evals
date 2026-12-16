# mechanics/principia-third-law

**What is asked.** The periodic times of the bodies that circle one centre are given. What are their distances
from that centre, up to a common unit? The answers are the tables Newton printed at the head of Book III of
the *Principia* (Phenomena I, II and IV): Jupiter's four moons as measured by Borelli, Townly, Cassini (twice,
by telescope and by the eclipses) and Pound; Saturn's five moons by Cassini; the planets by Kepler and by
Boulliau. 31 scored distances in 8 cases; each case has one free constant (the observer's unit), so 23 degrees
of freedom.

**Why these data.** They are the numbers on which the inverse-square law was first tested, they are on this
machine in full (Project Gutenberg ebook 76404), and they are raw in the sense that matters: several
observers measured the same moons with different instruments and disagree by a per cent or two.

**Error model, stated before any theory was run.** The book prints no errors. The error of a distance is
taken from the disagreement between observers: the residual scatter of the observers-by-moons table of
log-distances after one constant per observer and one per moon is removed. That is 1.6 % for Jupiter's moons
(four observers, nine degrees of freedom) and 0.30 % for the planets (Kepler against Boulliau, four degrees of
freedom). Saturn's moons and Pound's two measurements have no second observer and are given Jupiter's 1.6 %.
Because the errors are ours, the verdict is a band in chi-squared per degree of freedom.

**Who is favoured.** Newton: he chose the tables and printed his own answers under them. The eval names him
under `selected_for`. It is on the board because it ranks the rivals of 1687, which the modern evals cannot:
the Cartesian vortex (periods as the squares of the distances, by Newton's own calculation in Book II,
Prop. LII, which is a hostile witness) and a centripetal force falling as the first power of the distance
(periods as the distances). Both miss by tens of per cent where the data are good to one or two.

**What the rows score.** Written before running: with the error model above, the 3/2-power law has
chi-squared of about 18 for 23 degrees of freedom; the square law and the linear law have chi-squared in the
thousands. The status quo's answer is the same law (the relativistic correction is of order GM/(rc^2),
below 1e-7 for every body here).

**Weaknesses.** The error model is built from the scored tables themselves. Cassini appears twice for Jupiter
and once for Saturn, so the observers are not five independent ones. Kepler's planetary distances come from
the man who found the law; they were not computed from it, but the selection is his. Newton is known to have
adjusted numbers between editions (the tables here are those of the third); the eval tests the law against
the tables as printed, not against what the observers first wrote down. The holdout (a quarter of the cases by
hash) is nominal: no theory here fits anything.

Data: [data/principia/](../../../data/principia/PROVENANCE.md).
