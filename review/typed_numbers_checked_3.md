# Typed numbers read against their sources, third session

Read by the independent reviewer (audit-evals-a) on 2026-12-15/16 with `pdftotext -layout` on the PDFs under
`~/Uploads`, by going to the stated page and reading the printed line, independently of any
`check_typed_numbers.py` of the builders. "ok" means value, error, unit, sign and meaning (1σ or limit;
measurement or theory value) agree with the source and with what the eval does with the number.
Files that are byte-for-byte copies of an upload are checked by sha256 against the upload and are listed in
the second table; they hold no typed number.

## Typed from PDFs or books

| # | file | key | as typed | in the source | where | result |
|---|---|---|---|---|---|---|
| 1 | `data/pdg-2026-typed/muon_listing.yaml` | muon_anomaly | 11659207.15 ± 1.45 (1e-10) | 11659207.15 ± 1.45 AGUILLARD 25 MUG2 ± Combined FNAL and BNL values (units 10⁻¹⁰) | rpp2026-list-muon.pdf p.3 | ok — the one scored number of particle/muon-anomaly |
| 2 | `data/pdg-2026-typed/muon_listing.yaml` | muon_anomaly_fnal_only | 11659207.05 ± 1.48 | 11659207.05 ± 1.48 AGUILLARD 25 MUG2 + Storage ring, below "We do not use" | p.3 | ok — not scored |
| 3 | `data/pdg-2026-typed/muon_listing.yaml` | muon_anomaly_sm_2020_as_quoted_by_listing | 11659181.0 ± 4.3 (theory) | "standard model value of (11659181.0 ± 4.3) × 10⁻¹⁰ (AOYAMA 20) has a significance of 4.2 σ" | p.4 footnote | ok — theory value, used by a row, by no eval |
| 4 | `data/pdg-2026-typed/muon_listing.yaml` | michel_rho | 0.74979 ± 0.00026 | 0.74979 ± 0.00026 OUR AVERAGE | p.9 | ok |
| 5 | `data/pdg-2026-typed/muon_listing.yaml` | michel_eta | 0.057 ± 0.034 | 0.057 ± 0.034 OUR AVERAGE | p.10 | ok |
| 6 | `data/pdg-2026-typed/muon_listing.yaml` | michel_delta | 0.75047 ± 0.00034 | 0.75047 ± 0.00034 OUR AVERAGE | p.10 | ok |
| 7 | `data/pdg-2026-typed/muon_listing.yaml` | michel_xi_times_polarization | 1.0009 +0.0016 −0.0007 | 1.0009 +0.0016 −0.0007 OUR AVERAGE | p.10 | ok — the eval symmetrizes to ±0.00115; for an answer of 1 the relevant side is −0.0007 (1.3σ instead of 0.8σ; PASS either way) |
| 8 | `data/pdg-2026-typed/muon_listing.yaml` | michel_xi_prime | 1.00 ± 0.04 | 1.00 ± 0.04 OUR AVERAGE | p.11 | ok |
| 9 | `data/pdg-2026-typed/muon_listing.yaml` | michel_xi_double_prime | 0.98 ± 0.04 | 0.98 ± 0.04 OUR AVERAGE | p.11 | ok |
| 10 | `data/pdg-2026-typed/g2_review.yaml` | experiment | 116592071.5(14.5) e-11 | a_μ^exp = 116 592 071.5(14.5) × 10⁻¹¹ (56.1); Table 56.3 | rev-g-2 p.1, p.5 | ok |
| 11 | `data/pdg-2026-typed/g2_review.yaml` | sm_total_2025, difference | 116592033(62); 38(63) | (56.2), (56.3); Table 56.3 "Total SM Value", "Difference" | p.1, p.5 | ok — theory values |
| 12 | `data/pdg-2026-typed/g2_review.yaml` | hvp_lo_lattice, hvp_nlo, hvp_nnlo, hvp_lattice_plus_higher_orders | 7132(61); −99.6(1.3); 12.4(1); 7045(61) | identical | Table 56.3 p.5 | ok — theory values |
| 13 | `data/pdg-2026-typed/g2_review.yaml` | hlbl_total, qed, electroweak | 115.5(9.9); 116584718.8(2); 154.4(4) | identical | Table 56.3 p.5 | ok — theory values |
| 14 | `data/pdg-2026-typed/g2_review.yaml` | electroweak_one_loop, electroweak_two_loop | 194.79(1); −40.4(4) | (56.13) "= 194.79(1) × 10⁻¹¹"; "a_μ^EW[2-loop] = −40.4(4) × 10⁻¹¹" | p.6 | ok |
| 15 | `data/pdg-2026-typed/g2_review.yaml` | hvp_lo_dispersive | null | "Estimates not provided at this point" | Table 56.3 p.5 | ok |
| 16 | `data/pdg-2026-typed/g2_review.yaml` | qed_coefficients c2..c5 | 0.765857420; 24.05050977; 130.8782; 750.2 | 0.765 857 420(8)(11); 24.050 509 77(17)(16); 130.8782(60); 750.2(9) | Eq. (56.9) p.5 | ok |

## Copies of uploaded files (no typed number)

| file | upload | result |
|---|---|---|
| `data/hepdata-qcd-jets/ins263579_jade_1988_Table-2.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins283783_opal_1990_Table-1.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins298078_l3_1990_Table-1.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins299833_opal_1991_Table-1.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins301659_delphi_1991_Table-1.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins333127_aleph_1992_Table-1.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins440051_aleph_1997_Table-1.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins511099_delphi_2000_Table-7.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins552446_opal_2001_Table-1.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
| `data/hepdata-qcd-jets/ins552446_opal_2001_record.json` | 03_hepdata-gluons-jets-alphas/ (folder of the same INSPIRE number) | sha256 identical |
