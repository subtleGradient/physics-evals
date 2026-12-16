# data/refractiveindex-info

Files copied byte for byte from the refractiveindex.info database of M. N. Polyanskiy
(https://refractiveindex.info; https://github.com/polyanskiy/refractiveindex.info-database), which its
author released under CC0 1.0.  The copy in the owner's uploads is
`~/Uploads/02_refractiveindex-info-optical-constants/refractiveindex.info-database`; `vendor.py` copies the
files listed in it and prints their sha256, which each eval.yaml records and `./pe selftest` verifies.
Nothing here was retyped.

Each file is YAML: `REFERENCES` (the paper), `COMMENTS` (sample, temperature), `DATA` (for the files used
here a block `tabulated nk`: vacuum wavelength in micrometres, n, k, as the database prints them).

What the database does not hold, and what is therefore not in this repository: the uncertainties of n and k,
and a statement of how each table was reduced from what was measured.  Many tables in the database are
Kramers-Kronig transforms of a reflectance spectrum, or values of a fitted oscillator model; such tables
satisfy the Kramers-Kronig relation by construction.  Which files an eval uses, and why, is said in that
eval's README.
