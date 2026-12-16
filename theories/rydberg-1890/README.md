# rydberg-1890

Rydberg's formula for the series of the alkali spectra: term value = N0 / (n - delta)^2, with N0 universal and
one constant delta per series. No mechanism.

**What is Rydberg's and what is ours.** The formula is his (1890). The four constants for sodium (s 1.365,
p 0.8617, d 0.0121, f 0.0014) were fitted here on the dev split of `atomic/sodium-term-values` by
`derivations/fit_defects.py` (output beside it), and N0 is today's Rydberg energy for the sodium nucleus.
The row declares `built_here: true` for that reason.

**What it is for.** Calibration: it shows how close four fitted numbers come to 46 term values, to be read
against rows that compute them from the charge of the nucleus with no fitted number.

**What fails.** The constant is not constant: level by level the s-series value runs from 1.349 at 3s to 1.373 at
high n (Ritz's correction of 1903 adds a term for that; not used here). The two levels of a doublet get the same
energy, so every fine-structure interval is zero. It declines the g series. It says nothing about why the
constants have the values they have, or about any other atom.
