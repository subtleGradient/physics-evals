# LHAASO, GRB 221009A: limits on the energy dependence of the speed of light

Typed by hand on 2026-12-16 (context pk-gravity2b) from one PDF supplied by the repository owner,
`Uploads/03a_arxiv-gravity-tests-lorentz-extra-dims/lorentz-violating-qg/crit__2402.06009.pdf`
(arXiv:2402.06009v3, sha256 `edb2109fe5d951f7ff0014ca783fafe03bc80c91e37ab6cfc250323575cad602`), read with `pdftotext` (Table I with `-layout`).
Nothing was typed from memory and nothing was read off a figure.

| file | what is taken | where |
|---|---|---|
| `liv.yaml` | redshift, photon sample | p.3 |
| | cosmology (H0, Omega_m), Planck energy, definitions of eta_1 and eta_2 | p.2, Eqs. (3)-(5) |
| | best fits and 95% limits of eta_1, eta_2 by three methods; limits on E_QG | Table I, p.6 |
| | raw best fit, bias from shuffled data, effect of the background-light model | p.5 |

Machine check: `python3 evals/lorentz/vacuum-dispersion-lhaaso/check_typed_numbers.py` finds each typed number as
printed on the stated page and checks that the typed limits on eta reproduce the printed limits on E_QG.
The YAML and the patterns were written by the same context; **not yet checked by a second reader**.

Who is favoured by this file existing: Lorentz invariance (a null result). The eval names under
`selected_for` the row whose failure was known when it was added.
