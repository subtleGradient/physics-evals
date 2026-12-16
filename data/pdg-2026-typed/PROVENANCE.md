# Numbers typed from the PDG 2026 listings and reviews

The PDFs are in the owner's upload `10_pdg-reviews-hadron-spectroscopy/` (listings/ and reviews/).
Each YAML file records the PDF's path and sha256 and, for every number, the PDF page and the line
or equation it was read from. Typed on 2026-12-15 by pk-hadrons from `pdftotext -layout` output.
**Not yet checked by a second reader** unless a line below says so.

| file | content | typed from |
|---|---|---|
| `muon_listing.yaml` | the muon anomaly (world average 2025, and the Fermilab-only value), the 2020 Standard Model value as the listing quotes it, six muon decay parameters | `listings/rpp2026-list-muon.pdf`, pp. 3, 4, 9, 10, 11 |
| `g2_review.yaml` | Standard Model contributions to the muon anomaly (theory values: QED coefficients, weak loops, hadronic inputs, total) | `reviews/rpp2026-rev-g-2-muon-anom-mag-moment.pdf`, pp. 1, 5, 6 |

Which numbers are measurements and which are theory values is said per entry (`what:`). Evals read
measurements only; theory values are here so that the parameters declared in theory manifests can be
re-read against a page.
