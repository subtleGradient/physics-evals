# data/planck-2018-neff

One file, `neff.yaml`: three numbers typed by hand from a PDF on this machine.

| number | value | where in the PDF |
|---|---|---|
| N_eff, Planck + BAO | 2.99 +- 0.17 (68%) | Planck 2018 VI (arXiv:1807.06209), abstract, page 1; repeated in the conclusions, page 62 |
| N_eff, Planck alone | 2.89 +- 0.19 (68%) | conclusions, page 62 |
| Standard-Model value | 3.046 | abstract, page 1 |

PDF: `~/Uploads/35_reference-pdfs-3/1807.06209_Planck2018-VI-cosmological-parameters.pdf`,
sha256 `8e172730faf07c9f4ff3fdcc7043f76ed67df6f76066d47df30d693025b6ce77`.  Read with pdftotext
(whole file, pages located by form feeds).  Typed by th-qg, session 3; not yet re-read by a second
person when committed.  Nothing here comes from memory.  The redshift of last scattering handed
out as the eval's input is read from `data/planck-2018/cmb_summary.yaml` (typed by pk-cosmo).
