# Sources: alphas-atlas-teec-13tev

## Data

| file | content |
|---|---|
| data/alphas_q.csv | alpha_s(Q) at 10 values of Q with five uncertainty components |

Source: `~/Uploads/26_hepdata-extra-2/ins2625697_ATLAS_TEEC_13TeV_alphas_running.zip`, member
`table_mmht_teec.yaml` (HEPData table "Strong Coupling at scale Q TEEC (MMHT 2014)", from Tables 2 and 4 of
ATLAS Collaboration, "Determination of the strong coupling constant from transverse energy-energy correlations
in multijet events at sqrt(s) = 13 TeV", JHEP 07 (2023) 085, arXiv:2301.09351; INSPIRE 2625697).

Extraction: `python3 extract.py` reads the YAML member inside the zip and writes the CSV. No number is typed.
Q is the table's independent variable (GeV); the five uncertainty labels of the record are kept as columns
(`sys,exp`, `sys,scale variation` (+/-), `sys,PDF parametrization`, `sys,non-pQCD tuning`, `sys,modelling`).
In this table `sys,exp` includes the statistical uncertainty (the companion table of per-bin alpha_s(m_Z),
`as_teec_mmht.yaml`, lists them separately, and their quadrature sum scaled to Q reproduces this column).

## What the numbers are (model dependence: read this)

alpha_s is not measured directly. ATLAS measured the transverse energy-energy correlation (TEEC) of jets in
ten bins of H_T2, compared each bin with next-to-next-to-leading-order perturbative QCD (with MMHT 2014 parton
densities) and fitted the coupling. The fit parameter is alpha_s(m_Z); the tabulated alpha_s(Q) is that
per-bin value moved to the bin's scale Q (half the mean H_T-hat) with the QCD renormalisation-group equation.
So:

- each value assumes QCD matrix elements for three-jet production and the MS-bar convention;
- the scale assignment Q, and the step m_Z -> Q, use the QCD running itself. The data in a bin constrain the
  coupling at scales near Q, so the round trip (fit at Q, quote at m_Z, move back to Q) is close to an identity,
  but it is not a theory-free measurement of running. A more direct observable would be the TEEC
  distributions themselves (also in the zip), which no theory here can predict without parton densities.
- Above the top-quark mass the tabulated values follow the six-flavour coupling. Check made while building
  the eval (not part of it): the per-bin alpha_s(m_Z) in `as_teec_mmht.yaml` evolved to Q with a three-loop,
  six-flavour-above-m_t running reproduce all ten alpha_s(Q) to 0.1%; five-flavour running misses by 1.6-2.5%.

The capability `qcd.alpha_s` states this dependence in its `assumes` field.

## Judgment calls

- PDF choice: MMHT 2014 is the paper's nominal; the NNPDF 3.0 and CT14 tables in the same record differ by
  less than the PDF uncertainty and are not used.
- ATEEC (the asymmetry of the same distribution) is not used: it is derived from the same events.
- Covariance (the record gives no correlation matrix): `exp`, `non-pQCD tuning` and `modelling` are treated as
  independent between Q bins; `scale variation` and `PDF` as fully correlated between bins (the same
  calculation, varied coherently). This choice matters: with everything uncorrelated a free normalisation
  fits alpha_s(m_Z) = 0.1173 +- 0.0012; with scale and PDF correlated (used) 0.1194 +- 0.0031; with all four
  theory-side components correlated 0.1210 +- 0.0031. ATLAS quotes 0.1175 +- 0.0006 (exp) +0.0034 -0.0017 (theo).
- The scale uncertainty is asymmetric (+0.0015 to +0.0019, -0.0001 to -0.0006). The larger side is used as a
  symmetric uncertainty, the procedure of the PDG alpha_s average (PDG "Quantum Chromodynamics" review,
  Sec. 9.4: "asymmetric uncertainties are symmetrised beforehand by adopting the larger of the two values").
- split: train. One number (the normalisation of the coupling) can be fitted here; this is the most precise of
  the three alpha_s evals, so the other two test the fitted value an order of magnitude lower in Q.
