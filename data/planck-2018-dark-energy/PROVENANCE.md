# data/planck-2018-dark-energy

One file, `omega_lambda.yaml`: two numbers typed by hand from a PDF on this machine.

| number | value | where in the PDF |
|---|---|---|
| Omega_Lambda | 0.6847 +- 0.0073 | Planck 2018 VI (arXiv:1807.06209), Table 2, page 16, row "Omega_Lambda", column "TT,TE,EE+lowE+lensing" |
| H0 | 67.36 +- 0.54 km/s/Mpc | same table, row "H0 [km s-1 Mpc-1]", same column |

PDF: `~/Uploads/35_reference-pdfs-3/1807.06209_Planck2018-VI-cosmological-parameters.pdf`,
sha256 `8e172730faf07c9f4ff3fdcc7043f76ed67df6f76066d47df30d693025b6ce77`.  Read with
`pdftotext -layout -f 16 -l 16`.  Typed by th-qg, session 3; not yet re-read by a second person
when committed.  Nothing here comes from memory.

Both numbers are outputs of a fit of flat Lambda-CDM to the CMB.  They are not measurements that
exist outside that model; the eval's `theory_laden` list says what follows from that.
