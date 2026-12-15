# BUQEYE box — neutron–proton total cross sections from the Nijmegen analyses

| file | content |
|---|---|
| `pwa93_SGT.csv` | np total cross section (mb) at T_lab = 1, 2, …, 350 MeV from the Nijmegen partial-wave analysis PWA93 |
| `nijm1_SGT.csv`, `nijm2_SGT.csv`, `reid93_SGT.csv` | the same from the Nijm I, Nijm II and Reid93 potentials |
| `nijm93_SGT.csv`, `esc96_SGT.csv` | the same from the Nijm93 and ESC96 potentials (not used by any eval; kept to show the spread of models with fewer parameters) |

Origin: the group `SGT` of `nn_scattering/NN-online-Observables.h5` in
<https://github.com/buqeye/buqeyebox> (MIT licence), commit
`edaec4b5df6b281755f7a61bbf11b3c638c44d04`, sha256 of the h5 file
`cffef4e7c5c79fd564d71b456d7749cedcaac331978ecc9772821138bc397d7a`. The BUQEYE collaboration
tabulated these from the Nijmegen group's NN-OnLine service (nn-online.org). The CSV files
were exported from the h5 file by the repository owner (Uploads/30_buqeye-nn-scattering-observables-pwa93/csv/)
and supplied on 2026-12-15; on that day each CSV was checked here to be bit-identical to the
`T Lab` and `SGT` arrays of the h5 file. Only the total-cross-section arrays are vendored
(6 × 17 kB); the h5 file (18 MB) also holds dσ/dΩ and five spin observables on a 1° grid.

## What these numbers are — and are not

**None of them is a measurement.**

- PWA93 (V.G.J. Stoks, R.A.M. Klomp, M.C.M. Rentmeester and J.J. de Swart, Phys. Rev. C 48,
  792 (1993)) is an energy-dependent partial-wave analysis: a parametrised scattering matrix
  fitted to the world database of pp and np scattering data below 350 MeV after rejection of
  outlying data sets. It is a *summary of data*, with theory inside (listed in the eval).
- Nijm I, Nijm II, Reid93 and Nijm93 (V.G.J. Stoks, R.A.M. Klomp, C.P.F. Terheggen and J.J. de
  Swart, Phys. Rev. C 49, 2950 (1994)) and ESC96 are *potential models* fitted to the same
  database: model output.
- The file is neutron–proton only (the value at 1 MeV is 4.27 b); it has no pp observables and
  no phase shifts.
- The published χ² per datum of these fits, and the experimental papers behind the database, are
  not on this machine and are not quoted here.

sha256:

    85c77bb3e26910a48f8663fd5ddb22a1674f73ce17654b14ce709310bc3562e6  esc96_SGT.csv
    197e3802d147f399b545eb4d7c6a8eb65dc13780a4a27b0d9e954dd01b8aebca  nijm1_SGT.csv
    c2958d31e9d7941e59845d84326114bcf0c2ec9ce45bb529524496737f2fd87e  nijm2_SGT.csv
    bda17e5a440a07937ccbb69b7c2b14fa9e01e4304e64ccc12dc6915f6196666c  nijm93_SGT.csv
    4f45411ce6023d586fd72a1c7cc31c394196d495e0021bf58a7ba271c47726c1  pwa93_SGT.csv
    139ffc68b8462f648a1a9a3fea9057a444a438d538fcd0e73dc989e0f3d80f7d  reid93_SGT.csv
