# NIST Atomic Spectra Database (ASD) — energy levels and ionization energies, H to C

| file | content | source |
|---|---|---|
| `levels/H_I_levels_cm-1.csv` | energy levels of atomic hydrogen (106 rows incl. the limit) | NIST ASD ver. 5.12, Levels form, spectrum H I; primary reference L15291 = A. E. Kramida, At. Data Nucl. Data Tables 96, 586 (2010) |
| `levels/He_I_levels_cm-1.csv` | levels of neutral helium (4He) | ASD 5.12, He I; compiled by A. Kramida 2023 from Drake (2023, theory) and Kandula et al. (2010, measured ionization energy) |
| `levels/Li_II_levels_cm-1.csv` | levels of Li+ (7Li) | ASD 5.12, Li II; experimental term values of Herzberg & Moore (1959) subtracted from the theoretical limit of Drake (1988) |
| `levels/Be_III_levels_cm-1.csv` | levels of Be2+ (9Be) | ASD 5.12, Be III; term values of Jupen et al. (2001), limit of Drake (1988) |
| `levels/B_IV_levels_cm-1.csv` | levels of B3+ (11B) | ASD 5.12, B IV; term values of Kramida et al. (2008), limit of Drake (1988) |
| `levels/C_V_levels_cm-1.csv` | levels of C4+ (12C) | ASD 5.12, C V; theoretical (Yerokhin & Surzhykov 2019 and others) |
| `ionization/H-C_ionization_energies_eV.csv` | ionization energy of every charge state of H, He, Li, Be, B, C (21 rows) | ASD 5.12, Ground States and Ionization Energies form |
| `ionization/H-C_total_binding_energies_eV.csv` | total electronic binding energies, same 21 species | same form, "total binding energy" output |
| `NOTES.md` | the explanatory note NIST prints above each level table, tags removed | extracted mechanically from the HTML outputs (`*_levels_cm-1.txt`) of the same queries |

Citation requested by NIST: Kramida, A., Ralchenko, Yu., Reader, J., and NIST ASD Team (2024). NIST Atomic Spectra
Database (ver. 5.12), https://physics.nist.gov/asd , DOI 10.18434/T4W30F. Retrieved 2026-12-15 by the repository owner
(Uploads/28_nist-asd-atomic-levels-ionization/); the CSV files are unmodified, checksums are in each eval's `eval.yaml`.
The HTML outputs (1.6 MB) are not vendored; `NOTES.md` holds the only part of them the evals use.

## Reading the flags (this decides what counts as a measurement)

ASD marks each value with a prefix/suffix pair, kept as separate CSV columns:

| flag | meaning, as stated in the notes shipped with these very tables | rows |
|---|---|---|
| none | "essentially experimental" (H I note) | used as measurements |
| `[ ]` | "obtained by interpolation or extrapolation of experimental fine-structure intervals or by fitting the Ritz-type formulas" (H I); in He I, Li II, Be III, B IV every bound excited level carries it because its position above the ground level involves a theoretical ionization energy (see NOTES.md) | not used as measurements of excitation energy |
| `( )` | "derived from the theoretical values" (H I); the limits of Li II, Be III, B IV (Drake 1988) and everything in C V (Yerokhin & Surzhykov 2019) are stated to be theoretical | used only in evals flagged as reference calculations |

In the ionization table the parenthesised rows are H I (ref. HDEL, the NIST hydrogen and deuterium theory database),
He II, Li III, Be IV, B V, C VI (ref. L19200) and Li II, Be III, B IV, C V. For the last four the level notes confirm
"theoretical". For the five hydrogen-like ions no note is shipped with the file; that the parentheses mean the same thing
there is the database-wide convention and is not independently confirmed by a text on this machine.

The CSV cells are written as `="value"` (a spreadsheet guard); `evals/atomic/_shared.py` strips it.
