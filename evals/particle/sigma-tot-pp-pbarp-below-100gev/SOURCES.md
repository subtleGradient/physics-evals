# Sources: sigma-tot-pp-pbarp-below-100gev

## Data

| file | content |
|---|---|
| data/sigma_tot.csv | 154 (104 p p, 50 pbar p) measurements: projectile code, sqrt(s), sigma_tot, statistical uncertainty (mb), systematic uncertainty (%), reference, line number in the source file |

Sources (Particle Data Group 2022 cross-section data files, compiled by the COMPAS group, IHEP Protvino):
- `~/Uploads/27_pdg-hadronic-cross-sections-rratio/hadronic-xsections/rpp2022-pp_total.dat` (289 points)
- `~/Uploads/27_pdg-hadronic-cross-sections-rratio/hadronic-xsections/rpp2022-pbarp_total.dat` (444 points)

Extraction: `python3 extract.py`. Selection: p p and pbar p with 5 <= sqrt(s) < 100 GeV (the highest entries are the CERN ISR at 62.7 GeV). Columns used: PLAB(GEV/C), SIG(MB), STA_ERR+/-,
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

## Judgment calls for this eval

- split: train. There is no first-principles calculation of these cross-sections; the standard description
  is a parametrisation whose six coefficients must be fitted somewhere. They are fitted here, on energies
  up to 63 GeV only, and the two companion evals (`sigma-tot-pbarp-colliders`, `sigma-tot-pp-lhc`) test the
  extrapolation by factors of 9 to 206 in energy.
- With 154 points from 37 publications (1960-1985) and independent errors, chi^2 of a six-parameter
  fit is 135: the quoted uncertainties are, if anything, generous.
