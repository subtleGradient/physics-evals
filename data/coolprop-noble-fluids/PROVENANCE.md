# Number densities of helium, argon, krypton and xenon from reference equations of state

`densities.csv` is written by `make_densities.py` (in this folder) with CoolProp 8.1.0, the open-source property
library installed from PyPI into the repository's engineering environment (`.venv-eng`; see theories/eng-coolprop).
It is **not** a file of the owner's and **not** a measurement: each number is the value of a fitted equation of
state, whose coefficients are inside the library:

| fluid | equation of state (CoolProp's own citation key) |
|---|---|
| argon | Tegeler, Span and Wagner, J. Phys. Chem. Ref. Data 28, 779 (1999) (`Tegeler-JPCRD-1999`) |
| krypton, xenon | Lemmon and Span, J. Chem. Eng. Data 51, 785 (2006) (`Lemmon-JCED-2006`) |
| helium | Ortiz-Vega et al., NIST (`OrtizVega-NISTIR-2023`) |

Rows: the gas at 273.15 K and 101325 Pa (the conditions of the gas refractivity tables), and the liquid on its
saturation line at the temperatures at which Sinnock and Smith (1969) measured the refractive index. The number
density is the molar density times the Avogadro constant (exact since 2019).

Used only as **inputs** of evals (matter/helium-refractivity-1976, matter/noble-liquids-clausius-mossotti-1969),
never as targets. The uncertainty of these equations of state is not printed anywhere on this machine; the liquid
eval allows 0.1 per cent for it and says that the allowance is its author's. Xenon at 161.35 K is 0.05 K below
the triple point of the equation of state (161.40 K); CoolProp continues the saturation line there.

To regenerate:  `.venv-eng/bin/python data/coolprop-noble-fluids/make_densities.py > data/coolprop-noble-fluids/densities.csv`
