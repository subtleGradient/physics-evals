# HEPData tables of the strong coupling at a stated scale

Three tables extracted, byte for byte, from HEPData archives in the owner's
upload. Only the tables that quote α_s at a scale are vendored; the archives
also hold the measured distributions from which they were fitted.

| file here | table | archive (sha256 of the zip) | publication |
|---|---|---|---|
| `ins1609253_atlas_teec_8tev_alphaQ_teec.yaml` | "Table 14: alphaS(Q) values from TEEC fits" (paper's Table 3), six scales 412–810 GeV | `26_hepdata-extra-2/ins1609253_ATLAS_TEEC_8TeV_alphas_running.zip` (5968eeaf…7e3c90) | ATLAS Collaboration, transverse energy-energy correlations in multijet events at √s = 8 TeV, INSPIRE record 1609253 |
| `ins2625697_atlas_teec_13tev_table_mmht_teec.yaml` | "Strong Coupling at scale Q TEEC (MMHT 2014)" (paper's Tables 2 and 4), ten scales 651–2094 GeV, doi:10.17182/hepdata.135073.v1/t51 | `26_hepdata-extra-2/ins2625697_ATLAS_TEEC_13TeV_alphas_running.zip` (8c4dfe04…2121d6) | ATLAS Collaboration, transverse energy-energy correlations at √s = 13 TeV, INSPIRE record 2625697, HEPData doi:10.17182/hepdata.135073.v1 |
| `ins301661_aleph_1990_Table1.yaml` | α_s from event shapes in hadronic Z decays, one value at √s = 91.0–91.5 GeV | `05b_cavitation-glass-qcd-nuclear-datasets/data2/hepdata-qcd/HEPData-ins301661-v1.zip` (7659fa2b…143de6) | ALEPH Collaboration, α_s from global event-shape variables in hadronic Z decays (1989/90 data), INSPIRE record 301661; HEPData gives "Data from P 632" |

Notes.

- In the 8 TeV table the dependent-variable header reads "alphaS (mZ)", but the
  archive's `submission.yaml` describes the table as "alphaS(Q) values from TEEC
  fits" and the values (0.097–0.091) are those of the coupling at Q, not at m_Z.
  It is read as α_s(Q).
- The 13 TeV archive holds the same table for three parton-distribution sets
  (MMHT 2014, CT14, NNPDF 3.0). The MMHT table is the one the submission links to
  the paper's Tables 2 and 4. The other two differ from it by +0.0004 to +0.0011.
- The asymmetry variants of both analyses (ATEEC) use the same events and are not
  used.
- Journal references are deliberately not given: the archives carry INSPIRE
  record numbers only, and nothing here is typed from memory.
