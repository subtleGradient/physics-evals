# particle/three-jet-energy-sharing

**What is asked.** In three-jet decays of the Z, with the jets ordered by energy (x1 > x2 > x3 in
units of half the collision energy): the mean of |x2 − x3|/x1 in six ranges of y23 = M23²/s, the
scaled invariant mass squared of the two less energetic jets. |x2 − x3|/x1 is the cosine of the
Ellis-Karliner angle, the variable with which the spin of the gluon was first measured at PETRA.

**Why these data.** How a radiated quantum shares energy with the quark it left depends on its spin:
a spin-1 quantum is emitted preferentially soft and along the quark (very unequal sharing), a spin-0
quantum much less so. The L3 table is the only record in the owner's upload that gives a gluon-spin
observable together with everything needed to define it (the ranges of y23 are in the table).

| y23 | ⟨|x2 − x3|/x1⟩ | (not scored: ⟨x2⟩, ⟨x3⟩) |
|---|---|---|
| 0.02–0.05 | 0.681 ± 0.010 | 0.845 ± 0.003, 0.181 ± 0.006 |
| 0.05–0.10 | 0.596 ± 0.010 | 0.811 ± 0.003, 0.249 ± 0.006 |
| 0.10–0.15 | 0.500 ± 0.010 | 0.778 ± 0.003, 0.330 ± 0.006 |
| 0.15–0.20 | 0.373 ± 0.010 | 0.738 ± 0.003, 0.421 ± 0.006 |
| 0.20–0.25 | 0.263 ± 0.011 | 0.708 ± 0.004, 0.500 ± 0.007 |
| > 0.25 | 0.142 ± 0.011 | 0.678 ± 0.004, 0.574 ± 0.007 |

**Error model, fixed before any theory was run.** The published error of each range, uncorrelated.
PASS for p ≥ 0.0027.

**What is theory-laden, and the main weakness.** The record does not say at what level the numbers
are (detector, hadrons or partons), nor which jet algorithm was used; the paper is not on this
machine. For three massless partons the answer in a range of y23 does not depend on the jet
resolution, which is why the eval could be built at all; but hadronisation, the second order of
perturbation theory and any detector effect left in the data are not in the error model. The errors
are 2 to 8 % of the values, which is the size of effect a lowest-order calculation can miss. A FAIL
of a spin-1 theory here would need the paper before it meant anything; a FAIL by a wide margin of a
spin-0 theory means what it says.

**Not built from the same upload, and why.** OPAL 1991 (record ins317142) has the x2 and
Ellis-Karliner distributions "at parton level" but not the event selection (and three of its x values
are out of sequence); TASSO 1990 (ins282845) has no numbers. Neither is used.

**Who answers.** The status quo and `abelian-gluon-model` (spin-1 gluon, the same lowest-order
distribution), and the historical row `scalar-gluon-model` (spin-0).
