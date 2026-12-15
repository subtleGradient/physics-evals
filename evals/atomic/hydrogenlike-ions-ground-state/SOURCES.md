# Sources

## Data files

| file | content | source |
|---|---|---|
| `data/ionization.csv` | ionization energy (eV) of H I, He II, Li III, Be IV, B V, C VI | NIST ASD 5.12 export `~/Uploads/28_nist-asd-atomic-levels-ionization/ionization/H-C_ionization_energies_eV.csv`, rows with isoelectronic sequence H |
| `data/nuclei.csv` | bare nuclear mass (kg) and rms charge radius (m) of 1H, 4He, 7Li, 9Be, 11B, 12C | see below |

Written by `evals/atomic/_tools/extract.py`; values and uncertainties are copied verbatim from the ASD
columns "Ionization Energy (eV)" and "Uncertainty (eV)"; `asd_flag` encodes ASD's brackets.

Nuclei:
- 1H: CODATA 2022 "proton mass", "proton rms charge radius" (`~/Uploads/05_particle-physics-datasets/data/constants/codata_allascii.txt`).
- 4He: CODATA 2022 "alpha particle mass"; radius from the IAEA table (below).
- 7Li, 9Be, 11B, 12C: atomic mass from the IAEA LiveChart ground-state table
  (`~/Uploads/29_iaea-livechart-levels-gammas-radii/ground_states_all_nuclides_incl_charge_radii.csv`, column
  `atomic_mass`, micro-u) minus Z electron masses (CODATA 2022 "electron mass in u") plus the total
  electron binding energy of the neutral atom (ASD `H-C_total_binding_energies_eV.csv`, converted with
  CODATA 2022 "electron volt-atomic mass unit relationship"), times CODATA 2022 "atomic mass constant".
- Charge radii of 4He ... 12C: IAEA table, column `radius` (fm) (the Angeli-Marinova compilation).
- Isotopes: ASD states that its data for these spectra refer to 4He, 7Li, 9Be, 11B, 12C.

## What is measured: nothing directly

**All six values are marked by ASD as calculated** (parentheses): H I from the NIST database of hydrogen
and deuterium energy levels, He II ... C VI from ASD reference L19200 (the export gives only the code; from memory it is the
bound-state QED tabulation of Yerokhin and Shabaev 2015).  They are the best available numbers, and they are anchored by measured spectra
(1S-2S in hydrogen; the Lyman lines of the ions), but they are the output of the standard theory, with
that theory's nuclear radii.  The measured Lyman-series wavelengths of the ions are not in Uploads.

This is why the eval is marked `status: provisional` and why its floor is 1e-4, three to five orders of
magnitude looser than the quoted uncertainties: at 1e-4 the numbers cannot depend on which variant of
bound-state QED produced them (the whole Lamb shift is 5e-5 of the C VI ionization energy, and the
measured wavelengths confirm it to a small fraction of that: stated from memory, no source in Uploads).
The eval therefore tests the scaling of the ground-level energy with Z and nuclear mass, not QED.
A better eval would use measured Lyman-alpha wavelengths of He II ... C VI; add it when such a table is
available.

## Judgment calls

- Floor 1e-4 for every point, including hydrogen (whose limit is known far better through 1S-2S): one
  floor keeps the rung easy to read, and hydrogen has its own ladder.
- Unit conversion: 1 eV = 1.602176634e-19 J (exact).
