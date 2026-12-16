# matter/triboelectric-series

## What is asked

Press a plate of a solid onto liquid mercury and lift it off: it comes away charged.  The eval asks how
much charge per unit area, and of which sign, for 27 inorganic solids (oxides, nitrides, glasses, mica,
ferroelectric ceramics), as measured by Zou et al. (Nat. Commun. 11, 2093, 2020) in dry nitrogen at 20 °C.
This is the laboratory form of rubbing a balloon on a jumper: mercury is used because a liquid touches
all of the surface at a known, small pressure.

The theory is told the name of the material, the work function of mercury (4.475 eV, the authors' value),
and the ranges of work function (19 materials) and of dielectric constant (25 materials) that the authors
found in the literature for it.  It is asked for one number per material, in µC/m².

## The data

Targets are the means over at least three samples, with the published standard deviations, read from the
paper's source-data spreadsheet ([PROVENANCE](../../../data/zou-triboelectric/PROVENANCE.md)).  They run
from −62.7 (fused quartz) to +61.8 µC/m² (mica); seventeen of the 27 lie between −2 and +3, and
Fe2O3 is 0.00 ± 0.02.  The standard deviations are 1 to 10 % of the larger values: the authors reproduce
their numbers well.

The work functions and dielectric constants were typed from Supplementary Table 2, because the spreadsheet
version of that table has the reference marks fused onto the numbers (see PROVENANCE); a script checks
every typed cell against the PDF and the spreadsheet.

## Error model (the published one) and what it does not contain

The error of each target is the published standard deviation over samples.  Nothing was added.  It is the
repeatability of one laboratory on one batch.  It does not contain the differences between batches,
surface states and laboratories, which nobody has measured for this method.  A rule of thumb that is
right to ten per cent is therefore excluded by χ² at any level one cares to name.  That is the honest
statement of where the subject stands, and the reason to read three numbers for each row: the verdict,
the closeness, and how many signs it gets right (below).

## Fitting and holdout

A rule such as "the charge follows the difference of work functions" has a scale that nothing fixes.
Under the repository's rules it is fitted on the dev split and declared as a parameter.  Thirty per cent
of the materials (five: BeO, PZT-5, NiFe2O4, Al2O3, TiO2) are held out by hash; four of them have a
tabulated work function.  (The first version of this eval offered the dev-split values to the theory in
each question instead; that was replaced by the standard dev-split fit before any result was recorded,
because the questions the harness asks about unmeasured materials carry no such values.)

## Who can answer, and who is favoured

No fundamental theory on the board computes this number, the status quo included: it abstains, and that
is the result.  The rows that answer are rules of thumb.  The eval was added with the authors' own rule in
mind (the sign follows the work function relative to mercury's), which is tested here on the data that
suggested it with inputs its proponents chose; its cell is flagged `selected`.

## Known weaknesses

- One laboratory, one method, one batch per material; the error is repeatability only.
- The inputs a rule needs are literature ranges for ideal surfaces, not properties of the plates.
- The mechanism is contested (electrons, ions, transferred material); the eval asks only for the charge.
- Seventeen of 27 targets are within a few µC/m² of zero, so a rule that answers "almost nothing" everywhere
  collects most of the closeness.  The sign count does not have that weakness.

## Results (2026-12-15)

| theory | answered | verdict | closeness (all / holdout) | notes |
|---|---|---|---|---|
| status-quo | 0 of 27 | out of scope | | abstains with the reason |
| work-function-rule (engineering; scale fitted on the dev split) | 19 of 27 | FAIL, χ²/dof 3 × 10⁴ | 33 % / 31 % | within its own ±14 µC/m²: PASS, having declined 57 % of the information |
| every other theory in the repository | 0 of 27 | out of scope | | |

Read with `diagnostics.py`:

- **The sign.**  Of the 19 materials with a tabulated work function, one (Fe2O3) has a measured charge of
  zero.  For the other 18 the rule "positive if the work function is below mercury's 4.475 eV", applied to
  the midpoint of the literature range, gives the right sign 10 times and the wrong sign 8 times.  For the
  ten materials whose whole range lies on one side of mercury's value the count is 5 of 10.  That is a coin.
  All eight failures are of one kind: a solid with a work function above mercury's that comes away slightly
  positive (ZnO, NiO, SnO2, SiC, CaTiO3, ZrO2, PZT-5, Ba0.65Sr0.35TiO3).
- **The size.**  An answer of zero for every material would score a closeness of 46 % on those 19
  materials (56 % on all 27), more than the rule's 33 %.  The five most negative materials with a tabulated work function (fused
  quartz, BN, AlN, TiO2, Al2O3) all have work functions above 5.1 eV, as the rule wants; so do CaTiO3 and
  ZrO2, which measure +0.24 and +0.09.  The rule predicts −2 to −12 µC/m² for seven materials (ZnO, NiO,
  SnO2, SiC, CaTiO3, ZrO2, Fe2O3) that measure between 0 and +0.9.
- **The strongest chargers cannot be asked.**  Mica (+62), float glass (+40), borosilicate glass (+39) and
  the glass ceramic (−40) have no work function in the authors' table.
- The paper's statement that the polarity and amount of charge "are closely related to their work
  functions" is, on the paper's own table, true of the ordering of the extremes and not of the sign.

What is honest to claim: a household phenomenon, reproducible to a few per cent in one laboratory, is
predicted by no theory on the board, and the one published rule of thumb does not beat "nothing happens"
on the materials it can be applied to.  What is not: that the work function is irrelevant.  The inputs are
literature ranges for ideal surfaces, some half an electronvolt wide, and the test of the rule is only as
good as they are.

## Data wish list

- The same plates measured in a second laboratory, or the authors' batch-to-batch spread.
- Work functions (Kelvin probe) of the measured surfaces themselves.
- Numbers behind the pairwise cross-checks of the 2019 paper (polymer against polymer), which would allow
  the real question of a series to be asked: given A against mercury and B against mercury, what happens
  when A touches B?
- The charge-exchange matrices of the 2025 study of identical PDMS samples (Extended Data), as numbers.
