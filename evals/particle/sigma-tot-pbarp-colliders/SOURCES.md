# Sources: sigma-tot-pbarp-colliders

## Data

| file | content |
|---|---|
| data/sigma_tot.csv | 9 measurements: projectile code, sqrt(s), sigma_tot, statistical uncertainty (mb), systematic uncertainty (%), reference, line number in the source file |

Sources (Particle Data Group 2022 cross-section data files, compiled by the COMPAS group, IHEP Protvino):
- `~/Uploads/27_pdg-hadronic-cross-sections-rratio/hadronic-xsections/rpp2022-pp_total.dat` (289 points)
- `~/Uploads/27_pdg-hadronic-cross-sections-rratio/hadronic-xsections/rpp2022-pbarp_total.dat` (444 points)

Extraction: `python3 extract.py`. Selection: pbar p with 100 <= sqrt(s) < 2000 GeV: UA1, UA4, UA4/2, UA5 and CDF at the CERN SppS energies (540-900 GeV); E710, CDF and E811 at the Tevatron (1800 GeV). Columns used: PLAB(GEV/C), SIG(MB), STA_ERR+/-,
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

- split: test. Nothing may be fitted here.
- The three Tevatron values (E811 71.42 +- 2.41, CDF 80.03 +- 2.24, E710 72.8 +- 3.1 mb) disagree with each
  other at the 2.6 sigma level (CDF against the other two). They are all kept with their quoted errors;
  any single value at 1.8 TeV pays about 8 units of chi^2 for that.
