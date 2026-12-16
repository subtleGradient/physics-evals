# NuFIT 6.0, Table 1: numbers typed from the paper

`table1.yaml` was typed by hand on 2026-12-15 from the PDF supplied by the repository owner,
`Uploads/38_reference-pdfs-4-invalidation-suite/2410.05380_NuFIT-6.0-neutrino-global-fit.pdf`
(sha256 `66ff020fea48d04fe703e99559d625ed3d0bacfc36cbf619b8df16652d54194f`), arXiv:2410.05380v2, read with
`pdftotext -layout`. Every number is from Table 1 on printed page 6 (page 8 of the PDF file): the two
normal-ordering columns ("bfp ±1σ" and "3σ range") of both analysis variants, for sin²θ12, sin²θ23, sin²θ13,
Δm²21 and Δm²3ℓ. Nothing was typed from memory.

To re-read it: `pdftotext -layout -f 8 -l 8 <the PDF> -`. In the extracted text the upper error follows the
best-fit value on the same line ("0.470+0.017") and the lower error is on the next line ("−0.013"), except for
sin²θ12 of the lower variant, whose lower error ("−0.011") is displaced a few lines below the row label.

The typing has been checked against the extracted text by the context that typed it (the check is
`python3 data/nufit-6.0/check_typed_numbers.py`, which looks for every typed number as a string on that page)
and **has not yet been checked by a second person**, as docs/PROCESS.md requires.

Not typed: the inverted-ordering columns, the angles in degrees, δCP, and everything in the figures.
