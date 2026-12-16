# electromagnetism/triboelectric-sign-inorganic (shown, not counted)

**Asked.** An oxide, nitride, carbide or glass is pressed onto mercury and lifted off. Given the work function
of the solid (a literature range) and of mercury, is the solid left positive or negative?

**Why.** This is the one place where a piece of accepted physics makes a definite statement about contact
charging: in equilibrium, electrons go to the body with the larger work function. The authors of the
measurement say the sign of the charge follows that rule. The eval asks it case by case.

**Data.** H. Zou et al., Nat. Commun. 11, 2093 (2020), source-data spreadsheet: charge densities of 27 solids
against mercury and, for 19 of them, a work function or a range of work functions from the literature. Cases:
the 16 with a work function and a charge at least three standard deviations from zero (rule fixed in advance).
Eleven are positive, five negative.

**Scoring.** Target +1 or −1, with a conventional sigma of 0.4: one wrong sign in sixteen is a PASS, two a
TENSION, three or more a FAIL; always answering zero is a FAIL.

**Why not counted.** A sign scored with an invented convention; work functions that were not measured on the
samples; and the same laboratory and method as the polymer eval, which is the counted one.

**Who answers (run of 2026-12-16, no probes).** `status-quo`, with the equilibrium rule (the mean sign over the
listed range against mercury's 4.475 eV): **FAIL**, χ²/dof 9.9. It has the five negative solids right (their
work functions are well above mercury's) and gets most of the eleven weakly positive ones wrong or undecided:
their listed work functions are at or above mercury's, yet they charge positive. The score was not known when
the eval was written.

**Weaknesses.** The ranges are wide (up to 1.3 eV) and several straddle the mercury value, so the rule's
answer for those depends on how a range is read (here: the true value equally likely anywhere in it). A failure here says at least as much about literature work
functions of insulators as about the rule.
