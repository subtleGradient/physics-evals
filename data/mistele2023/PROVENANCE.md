# Weak-lensing radial acceleration relation, deprojected (Mistele et al. 2023/2024)

Numbers typed from *"Radial acceleration relation of galaxies with joint kinematic and weak-lensing data"*,
T. Mistele, S. McGaugh, F. Lelli, J. Schombert, P. Li, JCAP 04 (2024) 020, arXiv:2310.15248.

Origin: the PDF supplied by the repository owner,
`Uploads/35_reference-pdfs-3/2310.15248_Mistele-RAR-kinematic-weak-lensing.pdf`
(sha256 e047040f3eaa7d934171d6411f149a2aa81cb0f3933322ac7731e7c6795d156f), read with `pdftotext -layout` on 2026-12-15.
The PDF itself is not vendored.

| file | content |
|---|---|
| `paper_values.yaml` | the 15 rows of Table 1 (printed page 11, PDF page 12): log10 g_bar, log10 g_obs, statistical and systematic error in dex; and four numbers from the text (the fixed 0.1 dex stellar-mass systematic, the limits in g_bar below which isolation is in doubt, the typical lens mass, the isolation radius), each with its page |

To re-check: `pdftotext -layout <pdf> - | sed -n '/^Table 1. The weak-lensing/,/The shaded region/p'` prints the table.

What is NOT here, because the paper does not print it: the covariance between the 15 points (neighbouring
points share data through the deprojection integral), the separate relations for late and early types
(figures only), and the number of lenses or the mean mass and redshift behind each point. No figure was digitised.

The checksum of `paper_values.yaml` is recorded in the `eval.yaml` of the eval that reads it.
