# Sources: sigma-tot-pp-lhc

## Data

| file | content |
|---|---|
| data/sigma_tot.csv | 10 measurements: projectile code, sqrt(s), sigma_tot, statistical uncertainty (mb), systematic uncertainty (%), reference, line number in the source file |

Sources (Particle Data Group 2022 cross-section data files, compiled by the COMPAS group, IHEP Protvino):
- `~/Uploads/27_pdg-hadronic-cross-sections-rratio/hadronic-xsections/rpp2022-pp_total.dat` (289 points)
- `~/Uploads/27_pdg-hadronic-cross-sections-rratio/hadronic-xsections/rpp2022-pbarp_total.dat` (444 points)

Extraction: `python3 extract.py`. Selection: p p with 2000 <= sqrt(s) < 20000 GeV: TOTEM at 2.76, 7, 8 and 13 TeV; ATLAS-ALFA at 7 and 8 TeV. Columns used: PLAB(GEV/C), SIG(MB), STA_ERR+/-,
SY_ER+/-(PCT), REFERENCE. No number is typed except the selection and the list of cosmic-ray references.

sqrt(s) is not in the files; it is computed from the laboratory momentum with the beam and target masses
printed in each file's header (0.938270 GeV): s = m_b^2 + m_t^2 + 2 m_t sqrt(p_lab^2 + m_b^2). For collider
entries the file's p_lab is itself the equivalent fixed-target momentum, so this returns the collider energy
(for example 7000.02 GeV).

## What the numbers are

Directly measured total cross-sections (transmission experiments at fixed target; luminosity-dependent,
luminosity-independent and optical-theorem methods at colliders). The collider methods extrapolate the
elastic rate to zero momentum transfer and use the optical theorem, which assumes unitarity and a small,
separately measured or assumed real part of the forward amplitude; this is standard scattering theory, not
a model of the strong interaction.

Excluded everywhere: the cosmic-ray entries (HONDA 93, BALTRUSAITIS 84, ABREU 12, ABBASI 15, AIELLI 09). They are
proton-air cross-sections from extensive air showers converted to proton-proton with a Glauber model; the
conversion is model-dependent and the uncertainties are 10-30%.

## Judgment calls common to the three sigma_tot evals

- Uncertainty: statistical and systematic added in quadrature and treated as independent between points,
  as the PDG does in its own fits. Systematics common to one experiment's points are therefore ignored.
- Some references carry a trailing flag "W" in the files (kept in the `reference` column). The uploads do not
  document it; flagged points are kept.
- Lower cut 5 GeV: below it the cross-sections show resonance and threshold structure that no smooth
  high-energy description is meant to cover.

Cross-check against an independent upload: `~/Uploads/26_hepdata-extra-2/ins1220862_TOTEM_7TeV_elastic_total_EPL101_21002.zip`,
Table5.yaml gives sigma_tot = 98.58 mb with systematic components 0.84, 0.59, 1.98, 0.1 mb (quadrature sum
2.23 mb = 2.3%), identical to the PDG file's entry "TOTEM 13 EPL 101, 21002" (98.58, 2.3%).

## Judgment calls for this eval

- split: test. Nothing may be fitted here.
- Several entries at one energy are not independent measurements: the three TOTEM values at 7 TeV and the two
  at 13 TeV use overlapping data with different methods and share systematics. They are treated as
  independent, as in the PDG fits, which overweights TOTEM.
- ATLAS-ALFA and TOTEM disagree: at 8 TeV 96.07 +- 0.88 against 101.7 +- 2.9 and 102.9 +- 2.3 mb (about
  2.8 sigma). No error is inflated. Even a curve free to take any value at each energy scores chi^2 of about 12 on these ten
  points; the eval can still tell a curve that passes between the experiments from one that misses both.
