# Variation of the fine-structure constant with cosmic time: bounds compiled by Will (2014)

Typed by hand on 2026-12-16 (context pk-gravity2b) from one PDF supplied by the repository owner,
`Uploads/03a_arxiv-gravity-tests-lorentz-extra-dims/scalar-tensor-horndeski/rev__1403.7377.pdf`
(arXiv:1403.7377v1, sha256 `66cc17a98d5768c4aeb3c671bdc565bd27ff48607504217a9cdd3815d48f2431`), read with `pdftotext` (Table 1 with `-layout`). Nothing was
typed from memory and nothing was read off a figure.

| file | what is taken | where |
|---|---|---|
| `will2014_table1.yaml` | five rows on the fine-structure constant (four more rows on other constants, unused) | Table 1, p.15 |
| | the sentences that give central values, epochs and the individual clock results | pp. 15-16 |
| | the Hubble constant the review quotes | p.48 |

**A secondary source.** The table is a reviewer's compilation. It prints "limits" without a
confidence level; for one row the text gives the central value and error behind the limit. The
papers that made the measurements are not on this machine.

Machine check: `python3 evals/lorentz/fine-structure-drift/check_typed_numbers.py`. The YAML and the
patterns were written by the same context; **not yet checked by a second reader**.

Who is favoured by this file existing: a constant fine-structure constant, with one published
exception (the quasar result of Webb et al.) that the eval keeps and combines with the result that
contradicts it.
