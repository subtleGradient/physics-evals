# Weak-lensing circular velocities and Tully-Fisher relation (Mistele et al. 2024)

Numbers typed from *"Indefinitely Flat Circular Velocities and the Baryonic Tully-Fisher Relation
from Weak Lensing"*, T. Mistele, S. McGaugh, F. Lelli, J. Schombert, P. Li, ApJL 969, L3 (2024),
arXiv:2406.09685.

Origin: the PDF supplied by the repository owner,
`Uploads/35_reference-pdfs-3/2406.09685_Mistele-flat-circular-velocities-BTFR-weak-lensing.pdf`
(sha256 b1b90dcf8ce90fd508aecad66ffd1e8044076aef0c2dfd72c06296376e21fc06), read with
`pdftotext -layout` on 2026-12-15. The PDF itself is not vendored.

| file | content |
|---|---|
| `paper_values.yaml` | the 22 weak-lensing rows of Table 2 (p. 8) and thirteen numbers from the text (H0, typical lens redshift, mass-bin edges, gas scaling relations Eqs. 1-3, radial grid, averaging ranges, the 0.1 dex mass-to-light systematic), each with page and equation or table reference |

To re-check: `pdftotext -layout <pdf> - | sed -n '/Table 2. Baryonic/,/Kinematic/p'` prints the 22 rows
in the order of the `table2` list. The rows were matched against that text by a regular expression when the
file was written (0 mismatches).

What is NOT here, because the paper does not print it:

- Table 1 (circular velocity per radial bin) is printed only as a five-row excerpt for the sample 'All'
  (34 to 115 kpc); the full table is "published in its entirety in the machine-readable format", which is not
  on this machine. Only the five bin centres of the excerpt are typed, to fix the radial grid.
- The covariance matrices of V_c(R) ("available on reasonable request to the authors", note of Table 1).
- The weights (1/sigma^2 of each radial bin) with which V_flat was averaged over radius, and the mean
  lens redshift of each bin.
- Everything in Figures 1 to 4 beyond the above. No figure was digitised.

The checksum of `paper_values.yaml` is recorded in the `eval.yaml` of each eval that reads it.
