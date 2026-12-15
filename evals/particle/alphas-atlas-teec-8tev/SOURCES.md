# Sources: alphas-atlas-teec-8tev

## Data

| file | content |
|---|---|
| data/alphas_q.csv | alpha_s(Q) at 6 values of Q with four uncertainty components |

Source: `~/Uploads/26_hepdata-extra-2/ins1609253_ATLAS_TEEC_8TeV_alphas_running.zip`, member
`alphaQ_teec.yaml` (HEPData "Table 14", "alphaS(Q) values from TEEC fits", Table 3 of ATLAS Collaboration,
"Determination of the strong coupling constant alpha_s from transverse energy-energy correlations in multijet
events at sqrt(s) = 8 TeV", Eur. Phys. J. C 77 (2017) 872, arXiv:1707.02562; INSPIRE 1609253).

Extraction: `python3 extract.py`; no number is typed. HEPData encodes each Q as an interval of +-0.01 GeV
(411.99-412.01); the centre is used. The dependent-variable header of the record reads "alphaS (mZ)", but the
table is the alpha_s(Q) table (the values, 0.097-0.091, and the record description say so).

## What the numbers are (model dependence)

As for the 13 TeV eval: extractions, obtained by fitting next-to-leading-order perturbative QCD to the TEEC
in six bins of H_T2 and moving the fitted alpha_s(m_Z) to the scale Q of each bin with the QCD
renormalisation-group equation (six flavours above the top mass: the per-bin alpha_s(m_Z) of
`alphaMZ_teec.yaml` evolved with three-loop running reproduce the six alpha_s(Q) to 0.1%). Data (2012, 8 TeV),
theory order (NLO) and parton densities differ from the 13 TeV analysis, so this is an independent test of
a normalisation fitted there, though both share the method.

## Judgment calls

- Covariance: `exp` and `NP` independent between bins; `scale` and `PDF` fully correlated between bins.
- Asymmetric scale uncertainty (+0.0043 to +0.0054, -0.0010 to -0.0020): the larger side, symmetric (PDG practice,
  see the 13 TeV eval). The scale uncertainty dominates, so this eval tests the slope between 0.4 and 0.8 TeV
  to about 1% and the level to about 5%.
- No correlation with the 13 TeV eval is modelled (different data and calculations; common method).
- ATEEC table not used (same events).
