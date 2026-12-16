# NIST XCOM photon cross sections

| file | content | source |
|---|---|---|
| `xcom_elements.csv` | 1245 rows: for 14 elements (H, C, N, O, Al, Si, Fe, Cu, Ge, I, Cs, W, Pb, U) and each energy of the XCOM grid from 1 keV to 100 GeV, the coherent, incoherent, photoelectric, pair (nuclear field), pair (electron field) and total cross sections in cm²/g; rows at absorption edges carry the edge label | parsed by `extract.py` from the saved result pages `xcom/element_ZZ_Sym_cm2-per-g.html`, supplied by the repository owner on 2026-12-16 in Uploads/07_nist-photon-cross-sections-xcom/ |
| `z_over_a.csv` | Z/A, mean excitation energy and density of the elements Z = 1 to 92 | parsed by the same script from `xray-mass-attenuation/tab1.html` (Table 1 of NISTIR 5632) in the same upload |
| `extract.py` | the parser; no number is typed | written here |

XCOM is a calculation and a compilation, not a measurement (Berger and Hubbell, NBSIR 87-3597, 1987;
citation from memory, the saved pages carry only the database title). Evals that use it as a target
are marked `counts: false`. The saved pages state no uncertainty.

Not extracted: the compound and mixture pages (NaI, CsI, BGO, water, air), the element and compound
tables of mass attenuation and energy-absorption coefficients (`xray-mass-attenuation/ElemTab`,
`ComTab`).
