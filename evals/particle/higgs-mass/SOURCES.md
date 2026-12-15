# Sources: higgs-mass

## Data

| file | content |
|---|---|
| data/higgs_mass.csv | the three measurements of the Higgs boson mass that enter the PDG 2025 average |
| data/fermi_constant.txt | G_F/(hbar c)^3, the input of the capability |

Sources:
- `~/Uploads/05_particle-physics-datasets/data/pdg/pdgall-2025-v0.2.0.sqlite` (Particle Data Group, S. Navas et
  al., Phys. Rev. D 110, 030001 (2024) and 2025 update), node `S126M` "H MASS": rows of `pdgmeasurement` /
  `pdgmeasurement_values` with `used_in_average = 1`:
  ATLAS Run 2 (AAD 2023BP, PRL 131 251802) 125.10 +- 0.11 GeV; CMS Run 2 (SIRUNYAN 2020L, PL B805 135425)
  125.46 +- 0.16 GeV; ATLAS+CMS Run 1 (AAD 2015B, PRL 114 191803) 125.09 +- 0.21 +- 0.11 GeV.
  (PDG average of the three: 125.20 +- 0.11 GeV, scale factor 1.4.)
- `~/Uploads/05_particle-physics-datasets/data/constants/codata_allascii.txt` (CODATA 2022), line "Fermi coupling
  constant": 1.1663787(6)e-5 GeV^-2.

Extraction: `python3 extract.py`; no number is typed. The eval converts G_F/(hbar c)^3 to G_F in J m^3 with
the exact SI values of e, h and c.

## What the numbers are

The masses are positions of a narrow peak in the two-photon and four-lepton invariant-mass spectra; they
depend on detector calibration, not on a theory of the boson. The Fermi constant is obtained from the
measured muon lifetime through the V-A theory with QED corrections (a 0.5 ppm determination; its theory
dependence is negligible here).

## Judgment calls

- The three measurements are treated as independent. PDG uses the 13 TeV-only results of ATLAS and CMS
  together with the Run 1 ATLAS+CMS combination (the all-runs combinations of each experiment are listed in
  the database with used_in_average = 0), so no data are counted twice; some systematic sources (photon and
  lepton energy scales within one experiment across runs) are shared and ignored here.
- The ATLAS and CMS Run 2 values differ by 1.9 sigma; no error is inflated.
- split: train, reference: standard. In the Standard Model this mass is a free parameter. The reference
  theory fits it here (one parameter, three points), so its pass only says that the three measurements are
  mutually consistent. The eval is a real test for any theory that predicts the mass from other constants.
- A cross-check that was not made into data: the CMS open-data four-lepton candidates in
  `~/Uploads/05_particle-physics-datasets/data/cern-opendata` show the peak but cannot fix the mass to
  better than about 1 GeV.
