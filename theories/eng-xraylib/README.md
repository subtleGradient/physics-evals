# eng-xraylib: a table of X-ray data behind an adapter

**What it is.** [xraylib](https://github.com/tschoonj/xraylib) 4.3.0 (BSD 3-clause; Schoonjans and
others 2011) is a C library, with bindings for a dozen languages, of tabulated X-ray data: line
energies, absorption edges, photoionization, Rayleigh and Compton cross sections, fluorescence yields.
Synchrotron beamlines and X-ray fluorescence laboratories use it for quantitative analysis and for
Monte Carlo simulation of spectra.

**What this row is.** Not a theory: a table. The line energies and cross sections are numbers read from
the library and are declared `lookup`. A lookup row cannot say anything about a theory. It is on the board
for two other uses: it checks an eval's data against an independent compilation, and it shows what a
table is worth against a precise measurement when it is not *the same* table.

**Results** (run of 2026-12-16 UTC, no probes):

| eval | eng-xraylib | status-quo |
|---|---|---|
| radiation/k-alpha-x-ray-lines (89 elements, Mg to Fm) | **FAIL**, closeness 94 %, chi2/dof 6447 | out of scope |
| radiation/compton-cross-section-xcom | out of scope: the library's Compton table ends below 1 MeV, the question runs to 100 MeV | FAIL (shown, not counted) |
| radiation/compton-edge-hpge | PASS, 1243.355 keV (measured 1243.0 +- 6.1) | PASS, the same |
| electromagnetism/compton-shift-1923 | PASS 0.60: 0.7323 angstrom at 90 degrees (Compton: 0.730 +- 0.002) | PASS 0.60, the same |

**How to read the K-alpha result.** The library's line energies are given to 0.1 eV and are not the
compilation the eval uses (NIST, Deslattes and others 2003); which one they are was not traced here. Against the eval's 89
K-alpha-1 energies: the median difference is 0.36 eV (0.09 eV for Z <= 30, 2.7 eV above Z = 80), 64 of 89
agree within 1 eV, and 27 differ by more than three of NIST's standard errors. The largest are fermium
(37 eV, where NIST's own error is 15 eV) and phosphorus, 2010.2 eV in the library against
2013.68 +- 0.48 eV in the eval. The doublet splittings (library: differences of two rounded numbers)
have a median difference of 0.17 eV.

So a professional table used daily for elemental analysis, where 1 eV is far below a detector's
resolution, fails an eval built on metrology. That is the right outcome, and it says two things about
the board: a memorized table passes only if it is the *same* table as the eval's (which the harness's
`scan` then flags), and the eval's numbers are not an artefact of one file, since an independent
compilation agrees with them at the level of its own rounding for most elements.

**The two Compton cells** are not table look-ups: they call the library's `ComptonEnergy`, the
kinematics of a photon and a free electron at rest with the electron rest energy the library carries
(510.998928 keV), and reproduce the status quo's formula.

**Compton scattering below 1 MeV.** Where the library does have numbers they agree with the eval's XCOM
values: for carbon at 0.1, 0.5 and 0.8 MeV the library gives 0.48729, 0.28915 and 0.23498 barn per
electron against 0.48732, 0.28917 and 0.23502. The row does not answer the eval, because an answer needs
all 40 energies of a case.

**Reproduce.** `uv pip install --python .venv-eng/bin/python --only-binary :all: xraylib`, then
`./pe run -t eng-xraylib -e 'radiation/*' -e 'electromagnetism/compton*' --no-probes --no-board`.
