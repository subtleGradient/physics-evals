# particle/four-jet-angles (shown, not counted)

**What is asked.** The shapes of four angular distributions in e⁺e⁻ → Z → four jets (Durham
algorithm, y_cut = 0.008, jets ordered by energy): the Bengtsson–Zerwas angle between the plane
of jets 1, 2 and the plane of jets 3, 4; the Körner–Schierholz–Willrodt angle; the modified
Nachtmann–Reiter angle between p₁ − p₂ and p₃ − p₄; and the angle α₃₄ between the two slowest
jets. Twenty bins each. These are the distributions from which the colour factors of
[particle/colour-factors](../colour-factors/) were fitted; here a theory is asked for the
distributions themselves, so a theory that is not a gauge theory of quarks and vector gluons
could answer too.

**Why they tell the theories apart.** The two slow jets are either two gluons radiated by the
quarks, or one radiated gluon that split into two gluons (only if gluons carry colour), or one
that split into a quark pair. A gluon that splits into gluons prefers to do so in the plane of
the event; into quarks, perpendicular to it. In QCD the second kind dominates and quark pairs
are 6% of four-jet events; in a theory with one colourless gluon the second kind is absent and
quark pairs are 37%.

**Data.** Rivet 4.1.5 ships reference data for its analysis `OPAL_2001_I552446` (OPAL, Eur.
Phys. J. C 20 (2001) 601), "at the parton level"; the file is vendored unmodified
([provenance](../../../data/rivet-refdata/PROVENANCE.md)). Its info file says the values were
"so far just read off the plots". It has **no errors**.

**Error model (this eval's own; written before any theory was run through the harness).** 5% of
each value and 0.01 in quadrature, uncorrelated. That is a round guess at what a parton-level
distribution read off a plot is worth. Because the errors are not the experiment's, the eval is
`counts: false`. (What had been seen before: the author's test run of the Monte Carlo at 400 000
points printed the QCD and abelian curves, without the data beside them.)

**Results (2026-12-15, first run).**

| theory | verdict under this error model | χ² / 80 | BZ | KSW | NR | α₃₄ |
|---|---|---|---|---|---|---|
| status-quo (QCD, lowest order, computed here) | PASS | 58.1 | 10.1 | 8.3 | 5.6 | 34.2 |
| abelian-qcd (one colourless gluon, same code, C_A = 0, T_F = 3) | FAIL | 461.2 | 138.4 | 34.6 | 266.3 | 21.8 |
| scalar-gluon | out of scope | | | | | |

(χ² per distribution of 20 bins.) The Nachtmann–Reiter distribution rises from 0.79 to 1.55
across the range; QCD gives 0.81 to 1.46, the abelian theory is flat at 1.0 (1.12 in the last bin).
In |cos χ_BZ| the data rise from 0.73 to 2.95; QCD 0.74 to 3.13, abelian 0.93 to 2.47.

**What is honest to claim.**

- The tree-level QCD calculation done in this repository (no fitted number, no input from the
  data) reproduces the shapes of three of the four distributions to within 5%, and the abelian
  alternative does not: it is wrong by 20% to 30% at both ends of the BZ and NR distributions.
  This is the triple-gluon vertex seen in data with a calculation one can read.
- It is **not** a precision test. The errors are invented. Under them the α₃₄ distribution is
  described poorly by lowest-order QCD (χ² = 34 for 20, one bin 4.6 "σ" off) and slightly better
  by the abelian theory (22): the angle between the two slowest jets is the most sensitive of
  the four to the next order, which OPAL included and this repository does not.
- The data were corrected to partons with QCD Monte Carlo programs. A pass of QCD on
  parton-level data is partly QCD agreeing with itself; the failure of the abelian theory is the
  informative half.

**Who is favoured by this eval existing.** QCD (previous point), and the author knew the
outcome (`selected_for`). A theory outside the family would have to say what a parton-level jet
is in its own terms before it could answer.

**Known weaknesses.** No experimental errors, so no verdict that means anything beyond "within
5%". Values read off plots by a third party. One experiment, one resolution. The four
distributions are projections of the same events and are treated as independent. The jet and
angle definitions are Rivet's reading of the paper. The calculation is a Monte Carlo: a theory's
answer carries its own statistical error (about 1% to 2% per bin at a million points, stated).

**Selftest (2026-12-15).** noise: FAIL, closeness 1%, χ²/dof 7.8 × 10³. oracle: PASS at 100% and
flagged `lookup-like`. Mutation detected (χ²/dof 5.9). Provenance verified.
