# lib-scipy-constants: the CODATA table that ships with SciPy

**What the code is.** scipy.constants of SciPy 1.16.3: the CODATA 2022 recommended values of the
fundamental constants as a Python dictionary. It is a part of the ordinary runtime that the sandbox hides
from every theory behind a stub (a theory that could import it would consume constants without declaring
them); this row alone is let through by libraries: [scipy.constants], and is charged and flagged for it.

**Who uses it.** Everyone who writes "from scipy.constants import c, h, k".

**What it is asked.** Every question here whose answer is one entry of the table, and only those
(modules/table.py: a lookup, no entry combined with another, no formula applied).

| eval | entry | last run (no probes, 2026-12-15) |
|---|---|---|
| atomic/fine-structure-constant | fine-structure constant | PASS, chi2 0: the target is the same number |
| atomic/proton-electron-mass-ratio | proton-electron mass ratio | PASS, chi2 0: the same number |
| particle/electron-anomaly | electron mag. mom. anomaly | PASS, 0.2 sigma |
| particle/muon-anomaly | muon mag. mom. anomaly | PASS, 0.7 sigma |
| particle/tau-mass | tau mass energy equivalent | PASS, 1.3 sigma |
| quantum/quantum-hall | von Klitzing constant (first plateau) | PASS, 0.9 sigma |
| electromagnetism/hist-light-speed-from-units | speed of light in vacuum | PASS |
| atomic/deuteron-radius (shown) | deuteron rms charge radius, the same for every method | PASS, chi2/dof 0.6 |
| atomic/proton-radius (shown) | proton rms charge radius, the same for every method | FAIL, 5.1 sigma: the 2010 scattering value (0.879) against the recommended 0.84075, the proton-radius puzzle as the table now settles it |
| mechanics/newtonian-constant | Newtonian constant of gravitation, the same for all seventeen experiments | FAIL, chi2/dof 21: the experiments disagree with one another |

**What it cannot do.** Anything that needs a law: it abstains on the other Hall plateaus, on the W, Z,
Higgs and top masses (not in CODATA), and everything else is out of scope.

**What the row shows.** What a table of measured constants scores. Every pass is an identity or nearly
one: the evals' targets are the same CODATA adjustment, or the measurements that the adjustment averaged.
The evals atomic/fine-structure-constant and atomic/proton-electron-mass-ratio refuse any theory that
declares the constant as an input; this row declares none and reads them from the library, which is the
hole the sandbox's stub closes for ordinary theories (see theories/_cheat_library_constants). Its
observables are declared with status 'lookup'. The one informative cell is the failure: a single G does
not describe the seventeen measurements of G.

**What it costs.** The eight Python files of scipy.constants: 0.33 million bits of description length
and about 70 thousand knob bits for the numbers in the table.

**Who is favoured.** Nobody: the row is a calibration of the board, like the oracle fixture, with the
difference that people really do use it.
