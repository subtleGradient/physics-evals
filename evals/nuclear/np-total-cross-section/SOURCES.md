# Sources: np-total-cross-section

## Data

`data/sgt.csv`: 30 energies, columns T_lab_MeV, sigma_mb, half_range_mb.

- **File**: `~/Uploads/30_buqeye-nn-scattering-observables-pwa93/buqeyebox/nn_scattering/NN-online-Observables.h5`
  (from https://github.com/buqeye/buqeyebox, commit edaec4b5, MIT licence; the
  BUQEYE collaboration's copy of the observables served by NN-OnLine, Nijmegen).
- **Where in the file**: datasets `pwa93/T Lab` (350 laboratory energies, 1 to 350
  MeV in steps of 1 MeV) and `pwa93/SGT` (total cross section, mb); the same two
  datasets under `nijm1`, `nijm2` and `reid93`.
- **Extraction**: `python3 evals/nuclear/_tools/extract.py` (last block of `main`).
  sigma_mb = `pwa93/SGT`; half_range_mb = (largest - smallest)/2 of the four
  values pwa93, nijm1, nijm2, reid93 at the same energy.  Nothing is typed by hand.
- **Selection**: T_lab <= 30 MeV.

## What the number is: an analysis, not a measurement

**These are not raw data.**  PWA93 (V. G. J. Stoks et al., Phys. Rev. C 48 (1993)
792) is an energy-dependent partial-wave analysis of the world proton-proton and
neutron-proton scattering data below 350 MeV: 1787 pp and 2514 np data, fitted
with chi^2 per datum of about 0.99 (numbers quoted from memory of the paper).
It assumes quantum scattering theory with a partial-wave expansion, the
electromagnetic interaction, and one-pion exchange beyond 1.4 fm; the inner
region is a parametrised boundary condition fitted to the data.  The total cross
section in the file is computed from the fitted phase shifts.  Nijm I, Nijm II
and Reid93 are potentials fitted to the same data with chi^2 per datum of about
1.03 (V. G. J. Stoks et al., Phys. Rev. C 49 (1994) 2950).

The neutron-proton total cross section is among the most directly measured
quantities in nuclear physics (transmission experiments), and below 30 MeV the
analysis follows those measurements closely; the four fits to the same data
differ by 0.1 to 0.3 per cent there.  A table of the measurements themselves
(for example from EXFOR) would be the better source and is not in ~/Uploads.
The phase shifts are not in the upload either.  The file does not say which
reaction SGT refers to; 4.27 b at 1 MeV identifies it as neutron-proton (for
proton-proton the total cross section is not finite).

**Why 30 MeV.**  Above a few tens of MeV the analysis leans more on its
assumptions (higher partial waves, fewer total-cross-section data), and the
models in the file start to differ by a per cent.  The range could be extended.

## Units

The capability takes the laboratory kinetic energy in joules (the eval multiplies
MeV by 1.602176634e-13) and answers in m^2; the eval divides by 1e-31 m^2/mb.

## Uncertainty

sigma = sqrt((0.01 sigma_mb)^2 + half_range_mb^2), no correlations.

**Floor: 1 per cent.**  A declared number.  It is of the order of the accuracy
of individual transmission measurements in this range (stated from memory) and
three or more times the spread between the four analyses.  Because the "data"
are a smooth curve from one analysis, neighbouring points are fully correlated
in reality; treating them as independent makes the chi^2 of a smooth theory
look better than it should.  The eval is a test of the energy dependence at the
per-cent level, not a precision test.

## Fit mask

A theory may fit parameters on T_lab <= 10 MeV (10 points); the score is on the 20
points from 11 to 30 MeV.  For effective-range theory this asks whether
scattering lengths and effective ranges determined at low energy carry the cross
section up to 30 MeV.

## Judgement calls

- Using an analysis in place of measurements (above).  Flagged in eval.yaml
  under `caveat`.
- The 1 per cent floor and the 10 MeV / 30 MeV boundaries.
- Only the total cross section is used.  The file also has differential cross
  sections and spin observables (DSG, PB, D, A, AXX, AYY) on a 1 degree grid;
  they would make a far sharper test and need a capability with an angle input.
