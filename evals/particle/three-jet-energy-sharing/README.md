# particle/three-jet-energy-sharing

**Status: shown, not counted** (`counts: false`). The record does not say to what level the data are
corrected, so the eval does not know exactly what it is asking. This was decided by the lead after the
first run, in which no row passed; both failures are recorded below and stay on the board. The L3
paper is on the data wish list.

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

**First run (2026-12-15, after the eval was committed; nothing in the eval was changed afterwards).**

| y23 | measured | spin 1, lowest order | spin 0, lowest order |
|---|---|---|---|
| 0.02–0.05 | 0.681 ± 0.010 | 0.649 | 0.497 |
| 0.05–0.10 | 0.596 ± 0.010 | 0.540 | 0.455 |
| 0.10–0.15 | 0.500 ± 0.010 | 0.424 | 0.385 |
| 0.15–0.20 | 0.373 ± 0.010 | 0.322 | 0.306 |
| 0.20–0.25 | 0.263 ± 0.011 | 0.225 | 0.221 |
| > 0.25 | 0.142 ± 0.011 | 0.118 | 0.117 |

Nobody passes. The status quo FAILS (chi²/dof 23.7 on the published errors; 7.1 with the uncertainty
it states for the missing order and hadronisation). The scalar gluon FAILS five times worse
(chi²/dof 122). So the eval ranks spin 1 above spin 0, mainly in the three lowest ranges, and it shows
that a lowest-order parton calculation is 5 to 17 % below the data everywhere. The author expected
the spin-1 rows to pass (they are named under `selected_for`) and was wrong.

A possible reason, found after the run in the table's own columns. For massless jets whose energy
fractions add up to 2, ⟨x2⟩ + ⟨x3⟩ − 1 is the mean of 1 − x1, which for massless partons is the mean
of y23. The printed means give 0.026, 0.060, 0.108, 0.159, 0.208 and 0.252 (each ± 0.007 or 0.008):
inside every range of y23, but near its lower edge, and below the means that the lowest-order
distribution has in the same ranges (0.032, 0.070, 0.122, 0.172, 0.222, 0.277) in all six, by one to
three of the table's standard errors each. So either the events are distributed within the ranges
unlike the lowest-order calculation, or the measured M23² is not the massless-parton quantity (1 − x1)s
(jet masses would move events to higher M23² at the same energy sharing). This is a suggestion, not a
demonstration. If the same calculation is evaluated at x1 = 2 − ⟨x2⟩ − ⟨x3⟩ instead of over the range
of y23, the spin-1 values are 0.669, 0.565, 0.453, 0.348, 0.253, 0.168: closer, still 2 to 9 % low in
five ranges and high in the last. The eval was NOT changed to that form: doing so after a failure,
with an error model for the new inputs invented on the spot, would be tuning. What would settle it is
the L3 paper (definitions, level of correction) and a second-order calculation with hadronisation,
which is what the paper's abstract says the data were compared with.
