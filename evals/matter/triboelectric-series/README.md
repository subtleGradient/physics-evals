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
from −62.7 (fused quartz) to +61.8 µC/m² (mica); twenty of the 27 lie between −2 and +3, and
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

## Calibration and holdout

A rule such as "the charge follows the difference of work functions" has a scale that nothing fixes.
Each case offers the measured values of the other dev-split materials that have a tabulated work function,
so a rule can set its scale; the harness measures how many numbers it draws from them.  Thirty per cent of
the materials are held out by hash and appear in nobody's calibration; the holdout verdict is the one
that has not been fitted.

## Who can answer, and who is favoured

No fundamental theory on the board computes this number, the status quo included: it abstains, and that
is the result.  The rows that answer are rules of thumb.  The eval was added with the authors' own rule in
mind (the sign follows the work function relative to mercury's), which is tested here on the data that
suggested it with inputs its proponents chose; its cell is flagged `selected`.

## Known weaknesses

- One laboratory, one method, one batch per material; the error is repeatability only.
- The inputs a rule needs are literature ranges for ideal surfaces, not properties of the plates.
- The mechanism is contested (electrons, ions, transferred material); the eval asks only for the charge.
- Twenty of 27 targets are within a few µC/m² of zero, so a rule that answers "almost nothing" everywhere
  collects most of the closeness.  The sign count does not have that weakness.

## Results

Filled in after the red commit.

## Data wish list

- The same plates measured in a second laboratory, or the authors' batch-to-batch spread.
- Work functions (Kelvin probe) of the measured surfaces themselves.
- Numbers behind the pairwise cross-checks of the 2019 paper (polymer against polymer), which would allow
  the real question of a series to be asked: given A against mercury and B against mercury, what happens
  when A touches B?
- The charge-exchange matrices of the 2025 study of identical PDMS samples (Extended Data), as numbers.
