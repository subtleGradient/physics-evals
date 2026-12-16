# LIGO–Virgo–KAGRA, GWTC-3: dispersion of gravitational waves

Typed by hand on 2026-12-16 (context pk-gravity2b) from one PDF supplied by the repository owner,
`Uploads/03a_arxiv-gravity-tests-lorentz-extra-dims/massive-bimetric-gravity/test__2112.06861.pdf`
(arXiv:2112.06861v3, sha256 `463f2eeecc857f92f60e0383c9cff90d256ea2861f0722354e4054186d0a7ff8`), read with `pdftotext` (Table VII with `-layout`). Nothing was
typed from memory and nothing was read off a figure.

| file | what is taken | where |
|---|---|---|
| `table7.yaml` | the dispersion relation and the graviton-mass relation | Eq. (9), p.22; p.23 |
| | number of events, graviton-mass bound, solar-system bound quoted for comparison | p.23 |
| | 90% bounds on the dispersion amplitudes for eight powers of the momentum, both signs, and the GR quantiles, for GWTC-2 and GWTC-3 | Table VII, p.24 |

**One reading of ours.** The caption of Table VII, as printed, assigns the column headed "<" to
A > 0 and the column headed ">" to A < 0. The table's own numbers say the opposite (two checks,
recorded in the file under `column_reading` and run by
`evals/dynamics/gw-graviton-mass/check_reduction.py`). The eval uses the reading the numbers support.
With the caption's reading the centre of every scored value would change sign.

Machine check of the typing: `python3 evals/dynamics/gw-graviton-mass/check_typed_numbers.py`. The YAML and
the patterns were written by the same context; **not yet checked by a second reader**.

Who is favoured by this file existing: general relativity (no dispersion found), though not
strongly: the catalogue's posteriors sit between the 2% and the 98% quantile from zero.
