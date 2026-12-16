# data/triboelectric-zou — two quantified triboelectric series

Both CSV files are written by `extract.py` from the publishers' source-data spreadsheets in the owner's
uploads. Nothing is typed by hand. Run `python3 data/triboelectric-zou/extract.py` to reproduce them.

| file | spreadsheet (under `~/Uploads/14_europepmc-triboelectric-series-data/`) | sheet | paper |
|---|---|---|---|
| `zou2019_series.csv` | `2019_Zou_quantifying-triboelectric-series/PMC6441076_supplementary/41467_2019_9461_MOESM3_ESM.xlsx` | "Figure 4 & Table 1" | H. Zou et al., "Quantifying the triboelectric series", Nat. Commun. 10, 1427 (2019), PMC6441076 |
| `zou2020_inorganic.csv` | `2020_Zou_triboelectric-series-inorganic/PMC7190865_supplementary/41467_2020_15926_MOESM3_ESM/Source data/data of Figure 2-4.xlsx` | "Figure 3" (charge densities), "Figure 4" (work functions, dielectric constants) | H. Zou et al., "Quantifying and understanding the triboelectric series of inorganic non-metallic materials", Nat. Commun. 11, 2093 (2020), PMC7190865 |

Notes:

- **Units.** The 2019 sheet heads the column "Average TECD (mC m-2)"; the paper's Table 1 and text give the same
  numbers in µC m⁻² (PTFE: −113.06 µC m⁻²). The CSV column is named `tecd_uc_m2`. The 2020 sheet says µC m⁻².
- **2019.** The three charge readings per material (nC) are kept. The sheet's "STDEV" is the standard deviation
  of the three charge densities. PDMS carries an asterisk in the sheet (strong adhesion to mercury;
  "the measured TECD value may be a bit lower than its real value"): column `strong_adhesion_to_mercury`.
- **2020, work functions.** Cells such as "3.95-4.7" are split into low and high; a single number fills both;
  "B tip 5.843, N tip 7.203" (boron nitride) becomes 5.843 to 7.203; a dash or an empty cell stays empty.
  These are literature values collected by the authors (their Supplementary Table 2), not measurements on
  the samples. The sheet ends with a stray second CaTiO3 row whose cells are shifted one column; it is dropped.
- **Mercury.** The work function of mercury, 4.475 eV, is printed in the text of the 2020 paper (its reference
  11) and is set in `evals/electromagnetism/triboelectric-sign-inorganic/build.py`.
- Conditions as printed in both papers: glove box, nitrogen 99.999 %, 20 ± 1 °C, about 1 atm, 0.43 % relative humidity.
