# IAEA LiveChart of Nuclides — ground states with charge radii

| file | content | source |
|---|---|---|
| `ground_states_all_nuclides_incl_charge_radii.csv` | one row per nuclide (3386 rows): ground-state properties from ENSDF, masses from AME2020, and the rms charge radius `radius` with uncertainty `unc_r` (fm) for 909 entries | IAEA Nuclear Data Section, LiveChart of Nuclides data API, <https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=all>, extraction date 2023-10-18 (column `Extraction_date`) |

The LiveChart API documentation attributes the `radius` column to the compilation of
I. Angeli and K.P. Marinova, "Table of experimental nuclear ground state charge radii: An update",
Atomic Data and Nuclear Data Tables 99 (2013) 69. The compilation combines elastic electron
scattering, muonic-atom X-rays, K-alpha isotope shifts and optical isotope shifts.

Supplied to this project by the repository owner on 2026-12-15
(Uploads/29_iaea-livechart-levels-gammas-radii/); unmodified. sha256 `8aee5dc431af1e35fcb49746387b83e927b3c300e7787defbda621a08212c795`.

Two rows are not nuclei and are not used by the evals: the neutron (`radius` = -0.1149 is its mean
*square* charge radius in fm^2) and the proton (0.8783 fm, the pre-muonic-hydrogen CODATA value).
