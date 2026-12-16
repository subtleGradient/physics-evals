# data/zou-triboelectric

Measured triboelectric charge densities against liquid mercury, from two open-access papers (CC BY 4.0) of
the group of Z. L. Wang, as archived by Europe PMC in the owner's uploads
(`~/Uploads/14_europepmc-triboelectric-series-data`).

| file | what | from |
|---|---|---|
| `zou2020_inorganic.csv` | 27 inorganic solids: mean charge density (µC/m²), standard deviation, normalized value α | sheet "Figure 3" of `data of Figure 2-4.xlsx` (Zou et al., Nat. Commun. 11, 2093 (2020), PMC7190865, MOESM3) |
| `zou2020_figure4_cells.csv` | the cells of sheet "Figure 4" of the same file, unchanged | kept as evidence, not used as data (below) |
| `zou2020_table_s2.yaml` | literature work functions and dielectric constants of 25 of the solids; mercury's work function; the conditions | typed from Supplementary Table 2 (MOESM1 PDF, pages 8 and 9) and from the full text |
| `zou2019_polymers.csv` | 50 polymers and other organic sheets: three samples each, charge (nC), charge density (nC/cm²), mean and standard deviation | sheet "Figure 4 & Table 1" of `41467_2019_9461_MOESM3_ESM.xlsx` (Zou et al., Nat. Commun. 10, 1427 (2019), PMC6441076) |

`extract.py` writes the three CSV files from the spreadsheets, cell by cell, with Python's `repr` of each
number; nothing is rounded or retyped.  `check_typed_numbers.py` checks the YAML.

## A trap in the 2020 spreadsheet

Sheet "Figure 4" of the 2020 source data holds the work functions and dielectric constants, but its numeric
cells carry the superscript reference marks of Supplementary Table 2 fused onto the numbers: float glass has
dielectric constant 4.7 (reference 1) and the cell holds 4.71; BaTiO3 has 2300 and the cell holds 23001;
Al2O3 has 9 and the cell holds 91; NiFe2O4 has 17 (reference 5) and the cell holds 175; AlN has work function
5.35 eV (reference 11) and the cell holds 5.3511.  Cells that hold a range are text and are clean.  pdftotext
fuses the marks in the same way, so the table was typed from the rendered page images (pages 8 and 9 of the
supplementary PDF, opened and read), with the fused string kept as `printed` so that a script can find it.
`check_typed_numbers.py` rebuilds each fused string from the typed value and its reference marks, finds it
on the material's line of the PDF text, and compares it with the spreadsheet cell: 46 cells, all found.
Whether the paper's Figure 4b was drawn from the fused numbers cannot be told from here.

The last row of the printed table repeats CaTiO3 with the entries "0.24" and "5.30-5.35" (its charge density
and its work function) in the wrong columns; it is not used.  Mica and the glass ceramic have no entry.

## Units in the 2019 spreadsheet

The 2019 sheet gives charge densities in nC/cm² and, in a second pair of columns headed "mC m-2", the same
numbers times ten.  One nC/cm² is ten µC/m², so those columns are in µC/m² (the paper's Table 1 says
µC m⁻²) and the header is a slip.  The CSV keeps the nC/cm² columns only.

## What is not here

The cross-checks between pairs of polymers (Supplementary Figures 9 and 10 of the 2019 paper) are plots of
raw signals without numbers.  The 2025 paper on identical samples (PMC11839458) has no numerical source
data in the archive.
