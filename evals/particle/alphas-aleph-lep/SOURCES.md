# Sources: alphas-aleph-lep

## Data

| file | content |
|---|---|
| data/alphas_q.csv | alpha_s at 8 centre-of-mass energies, 91.2 to 206 GeV, with four uncertainty components |

Source: `~/Uploads/05_particle-physics-datasets/data/hepdata/HEPData-ins636645-v1.zip`, member `Table_52.yaml`
("Combined results for ALPHAS", "Data from T 7" of ALEPH Collaboration, A. Heister et al., "Studies of QCD at
e+e- centre-of-mass energies between 91 and 209 GeV", Eur. Phys. J. C 35 (2004) 457; INSPIRE 636645).

Extraction: `python3 extract.py`; no number is typed.

## What the numbers are (model dependence)

Extractions: at each energy ALEPH fitted O(alpha_s^2) + NLLA perturbative QCD predictions, corrected for
hadronisation with Monte Carlo models, to the distributions of six event-shape variables and combined the
results. Each value is the coupling at that energy; no evolution between energies enters. The values
assume QCD matrix elements, the MS-bar convention and a hadronisation model. The event-shape means in
Table 53 of the same record are the model-independent observable behind them; no theory here predicts those.

## Judgment calls

- The record labels the four uncertainties `stat, sys, sys, sys` without saying which is which. They are read
  as experimental, perturbative-theory, hadronisation, in the record's order, from their sizes and energy
  dependence (0.0008-0.0010, flat; 0.0050 falling to 0.0037, as a perturbative truncation error does; 0.0016 falling to
  0.0007, roughly like 1/Q, as hadronisation corrections do). This identification is an inference from the
  numbers; the paper is not in the uploads. Only the split into independent and correlated parts depends on it.
- Covariance: `stat` and the first `sys` independent between energies; the second and third `sys` fully
  correlated between energies (same calculation, same models at every energy).
- The earlier ALEPH value at 91 GeV (HEPData ins301661, 0.121 +- 0.008) is superseded by this analysis and not used.
- split: test. The coupling's normalisation is trained at 0.65-2.1 TeV; this eval asks for it a factor 7 to 20
  lower in scale, in a different process (e+e- instead of pp).
