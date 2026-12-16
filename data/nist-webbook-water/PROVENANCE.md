# NIST Chemistry WebBook: thermophysical properties of water

Two tables, copied byte for byte from the owner's upload
(`Uploads/05b_cavitation-glass-qcd-nuclear-datasets/data2/fluids/`), where they were saved from the
"Thermophysical Properties of Fluid Systems" pages of the NIST Chemistry WebBook (SRD 69),
https://webbook.nist.gov/chemistry/fluid/ .

| file | what | rows | sha256 |
|---|---|---|---|
| `saturation_273-647K.tsv` | liquid and vapour on the saturation line, 273.16 K to 646.16 K in steps of 1 K | 374 | c788b62a30181e7cfc022700b39fda36ff8c64e12b8b0d38cb99eee49b584d28 |
| `isobar_0.1MPa_274-600K.tsv` | the 0.1 MPa isobar, 274 K to 600 K in steps of 2 K, with both phases at the boiling point (372.76 K) | 166 | 15244ebdb776fcbc7557eab2a750aeb357bc61698dfcdbc227f46c29c91de44e |

Every number is printed to five significant figures.

**What the tables are.** They are not raw measurements. The WebBook evaluates the IAPWS-95 formulation
(W. Wagner and A. Pruss, J. Phys. Chem. Ref. Data 31, 387 (2002)): one Helmholtz free energy f(T, rho)
whose coefficients were fitted to the measurements of many laboratories (densities, vapour pressures,
heat capacities, sound speeds, calorimetric enthalpies) and from which every column is computed by
differentiation. Viscosity, thermal conductivity and surface tension come from separate IAPWS
correlations. A table computed from one free energy obeys the identities of equilibrium thermodynamics
by construction; the evals that use these files say so under `theory_laden`.

Cite: E. W. Lemmon, I. H. Bell, M. L. Huber and M. O. McLinden, "Thermophysical Properties of Fluid
Systems", in NIST Chemistry WebBook, NIST Standard Reference Database Number 69, eds. P. J. Linstrom and
W. G. Mallard, National Institute of Standards and Technology, Gaithersburg MD,
https://doi.org/10.18434/T4D303 .
