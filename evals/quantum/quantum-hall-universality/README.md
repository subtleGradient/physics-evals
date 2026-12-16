# quantum/quantum-hall-universality

**What is asked.** Two devices of different materials sit on Hall plateaus. By what fraction do their Hall resistances differ?

**Data.** T. J. B. M. Janssen et al., arXiv:1202.2985 (Metrologia 49, 294): epitaxial graphene against two GaAs/AlGaAs heterostructures, both on plateau 2, compared directly with a cryogenic current comparator. The weighted mean is (−4.7 ± 8.6)e-11, and 8.7e-11 with the type-B budget. One number, one case.

**Error model.** The paper's combined standard uncertainty.

**What the status quo scores, and why.** Zero, because h/(i e²) contains nothing of the material. The measurement is half a standard deviation from zero.

**Null handle.** The input `plateau_index_ratio_b_over_a` is 1 in the experiment. A theory that derives the null must answer 1 − 1/ratio when it is moved; a theory that returns zero whatever is asked is flagged.

**Who is favoured by its existing.** The status quo. A passed null test is weak evidence: it is the cheapest guess. The eval exists to fail a theory in which the plateau resistance depends on the host material, and no row in the repository is one.

**Weaknesses.** One case. The same physics as `quantum/quantum-hall`, at a precision three orders better and without the absolute ohm.
