# Numbers typed from the PDG 2026 listings and reviews

The PDFs are in the owner's upload `10_pdg-reviews-hadron-spectroscopy/` (listings/ and reviews/).
Each YAML file records the PDF's path and sha256 and, for every number, the PDF page and the line
or equation it was read from. Typed on 2026-12-15 by pk-hadrons from `pdftotext -layout` output.
**Not yet checked by a second reader** unless a line below says so.

| file | content | typed from |
|---|---|---|
| `muon_listing.yaml` | the muon anomaly (world average 2025, and the Fermilab-only value), the 2020 Standard Model value as the listing quotes it, six muon decay parameters | `listings/rpp2026-list-muon.pdf`, pp. 3, 4, 9, 10, 11 |
| `g2_review.yaml` | Standard Model contributions to the muon anomaly (theory values: QED coefficients, weak loops, hadronic inputs, total) | `reviews/rpp2026-rev-g-2-muon-anom-mag-moment.pdf`, pp. 1, 5, 6 |
| `glueball_candidates.yaml` | Breit-Wigner masses of eight mesons (f0(1500), f0(1710), fJ(2220), f2(2300), f2(2340), η(1405), η(2370), X(1835)) and the sentences of the reviews that name them as glueball candidates; four lattice-QCD predictions printed in the reviews (theory values) | `listings/rpp2026-list-{f0-1500,f0-1710,fj-2220,f2-2300,f2-2340,eta-1405,eta-2370,X-1835}.pdf`, p. 1 (f0(1500): p. 2); `reviews/rpp2026-rev-quark-model.pdf`, pp. 11-12; `reviews/rpp2026-rev-light-mesons-spectroscopy.pdf`, pp. 5, 7-10 |
| `regge_families.yaml` | the names of the mesons in the rows 1 3S1, 1 3P2, 1 3D3, 1 3F4 of the quark-model assignment table, with our mapping to Monte Carlo particle numbers; no measured number | `reviews/rpp2026-rev-quark-model.pdf`, Table 15.2, p. 4 |

Which numbers are measurements and which are theory values is said per entry (`what:`). Evals read
measurements only; theory values are here so that the parameters declared in theory manifests can be
re-read against a page.
