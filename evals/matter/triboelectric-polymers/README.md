# matter/triboelectric-polymers

## What is asked

The everyday triboelectric series, as numbers.  Fifty sheets of ordinary insulators (PTFE, PVC, nylon,
polyethylene, several rubbers, leather, pigskin, copy paper, plywood, …) were each pressed onto liquid
mercury and lifted off, in dry nitrogen at 20 °C, by Zou et al. (Nat. Commun. 10, 1427, 2019); the charge
per area left on the sheet was measured on three samples of each.  The eval asks for that number, given
the name of the material and the conditions.

It is the quantitative form of the list every physics classroom has on the wall ("… glass, nylon, wool,
silk, paper, cotton, rubber, polyester, PVC, Teflon"), which says who ends up negative when your socks
meet the carpet.

## The data

Targets are the means of the three samples and their standard deviations, read from the paper's
source-data spreadsheet ([PROVENANCE](../../../data/zou-triboelectric/PROVENANCE.md)) in nC/cm² and
converted (1 nC/cm² = 10 µC/m²).  They run from −148 µC/m² (a fluoroelastomer) through PTFE (−113),
polystyrene (−103), polyethylene (−71), nylon 66 (−26), paper (−18) and wood (−14) to +3 (a nitrile
rubber).  All but two of the fifty come away negative against mercury.  The standard deviations are
between 0.5 and 9 % of the value, 2.4 % at the median.

## Error model

The published standard deviations, unchanged.  They are the repeatability over three samples of one
purchase in one laboratory, and nothing else (see `theory_laden` in eval.yaml).

## Who can answer, and who is favoured

Nobody, and nobody.  The input is a name; no theory on the board turns "Garolite G-10" or even
"polytetrafluoroethylene" into a surface charge, and the status quo abstains with the reason.  The
work-function rule of [matter/triboelectric-series](../triboelectric-series/README.md) cannot be applied:
the paper gives no work functions for these sheets.  The eval is the record of that gap.  A table of the
fifty numbers would score 100 %; three unmeasured materials are asked as well, and a table cannot answer
them.

## Known weaknesses

- A catalogue name does not fix a material (fillers, plasticizers, finish).  Even a complete theory of
  contact charging could not answer from the name alone; it would need the composition of the surface.
- With no numerical input there is nothing for the jitter probe to vary.
- One laboratory; the error is repeatability only.  The paper reports samples that started positive and
  ended negative after many contacts.
- Every row on the board is out of scope, so the eval separates no two theories.

## Why it is counted all the same

Its targets are measurements with published errors, and an eval that nobody answers is part of the answer
to the question the board exists to ask: how much of everything is explained.  A zero for every row, the
status quo included, is the measured state of the subject.

## Results (2026-12-15)

Every theory in the repository: out of scope.

## What would turn this into a test

- The composition and the measured work function (or ionization energy) of each surface.
- The pairwise measurements of the paper's Supplementary Figures 9 and 10 as numbers: then the series
  itself can be tested ("A against mercury and B against mercury are given; what happens when A touches
  B?"), which needs no theory of the mechanism and can fail.
