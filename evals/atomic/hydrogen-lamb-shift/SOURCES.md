# Sources

## Data files

| file | content | source |
|---|---|---|
| `data/h1_levels.csv` | fine-structure levels of 1H above the 1s ground level, cm^-1 | NIST ASD 5.12 export `~/Uploads/28_nist-asd-atomic-levels-ionization/levels/H_I_levels_cm-1.csv` |
| `data/nuclei.csv` | proton mass (kg) and rms charge radius (m) | CODATA 2022, `~/Uploads/05_particle-physics-datasets/data/constants/codata_allascii.txt`, lines "proton mass" and "proton rms charge radius" |

Both files are written by `evals/atomic/_tools/extract.py` (run it to regenerate; nothing is typed by hand).
The script strips the `="..."` quoting of the ASD CSV, keeps rows whose configuration is `<n><letter>`
with a term and a half-integer J, and copies the columns "Level (cm-1)" and "Uncertainty (cm-1)" verbatim.
The ASD columns "Prefix"/"Suffix" become `asd_flag`: no brackets = `measured`, `[ ]` = `interpolated`,
`( )` = `calculated`.  Rows that stand for a whole shell ("2", "3", ...; derived from solar-corona line
series) and the ionization limit are dropped.

## What is measured

ASD's note for H I (in `H_I_levels_cm-1.txt`): "Most of the given level values are essentially
experimental ones [Kramida 2010, a least-squares level optimization of the measured transition
frequencies].  ...  The level values in square brackets were obtained by interpolation or extrapolation of
experimental fine-structure intervals or by fitting the Ritz-type formulas along series of levels.  The
level values in parentheses were derived from the theoretical values in the NIST Database of Energy Levels
of Hydrogen and Deuterium".

This eval uses only the 28 rows without brackets (1s and 27 excited levels with n = 2-6, 8, 10, 12 and l <= 3).  The
bracketed rows are in the data file but are not used.  The ionization limit (theoretical in ASD) is not
used either: the observable is the excitation energy from 1s, which the eval forms as
[binding(1s) - binding(n, l, j)] / (h c), so a theory is never asked for anything that was not measured.

Level values are centroids of the hyperfine structure (the 1s-2s interval in the file, 82258.9543992821
cm^-1, is the hyperfine centroid of the measured 1S-2S frequency), which is what the capability asks for.

## Judgment calls

- **Uncertainty floor.** sigma = max(ASD uncertainty, floor x value); the floor and its reason are in
  `eval.yaml` (`floor_relative`, `floor_doc`).  ASD uncertainties (down to 1e-9 cm^-1) are far below every
  floor used here, so the floor decides the score: D = 1 means "off by the floor".
- **Correlations.** The optimized levels are correlated (all are referred to 1s); the eval treats them as
  independent.  With a floor this only affects how a common offset is counted: a theory that is off by the
  same relative amount on every level gets D equal to that amount over the floor.
- **Proton radius.** The CODATA 2022 value (0.84075 fm) rests largely on muonic- and electronic-hydrogen
  spectroscopy interpreted with QED, so it is not independent of the theory under test.  Its effect on 1S
  is 1.1 MHz (4e-10 of 1S-2S); the difference from the older electron-scattering-based value (0.8783 fm in
  the IAEA table) is 0.1 MHz (4e-11), below every floor here.
- **Unit conversion.** E = h c x (100 x wavenumber in cm^-1) with the exact SI values of h and c.
- **This rung.** The seven pairs (n, l, j), (n, l+1, j) for which both levels are unbracketed in ASD:
  2s-2p1/2, 3s-3p1/2, 3p3/2-3d3/2, 4s-4p1/2, 4p3/2-4d3/2, 4d5/2-4f5/2, 5p3/2-5d3/2.  Data = difference of the
  two level values; uncertainty = the two ASD uncertainties in quadrature (correlation ignored), or 1e-2
  of the interval if that is larger.  For the four small intervals between levels with l >= 1 the measured
  uncertainty (12 % to more than 100 %) is the larger one; they are kept because they are measurements,
  but the three s-p intervals carry the test.  The classic direct microwave measurements of the 2s-2p
  interval are not in Uploads as separate numbers; the ASD levels incorporate them.
