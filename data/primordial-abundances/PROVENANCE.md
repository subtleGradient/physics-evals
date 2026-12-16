# data/primordial-abundances

One file, `planck2018_sec76.yaml`: the primordial helium and deuterium abundances and the inputs of standard
nucleosynthesis as quoted in Sec. 7.6.1 of Planck 2018 results VI (arXiv:1807.06209).

Source on this machine: `~/Uploads/35_reference-pdfs-3/1807.06209_Planck2018-VI-cosmological-parameters.pdf`
(sha256 `8e172730faf07c9f4ff3fdcc7043f76ed67df6f76066d47df30d693025b6ce77` as recorded in data/planck-2018-neff/PROVENANCE.md),
PDF page 52, printed page 51. Read with `pdftotext -layout`. Typed by `pk-cross` on 2026-12-16 (UTC). Nothing is from
memory. Re-read by a second reader (audit-evals-a, 2026-12-15 PST): every number identical to the page.

| number | value | where on the page |
|---|---|---|
| helium, Aver et al. (2015) | 0.2449 ± 0.0040 | left column, "Primordial helium", first sentence |
| helium, Peimbert et al. (2016) | 0.2446 ± 0.0029 | next sentence |
| helium, Izotov et al. (2014) | 0.2551 ± 0.0022; "moderate (2.2 σ to 2.9 σ) tension with the previous two" | next sentence |
| helium, Aver and Peimbert combined | 0.2447 ± 0.0023 | left column, end of first paragraph |
| neutron lifetime | 880.2 ± 1.0 s (PDG, Patrignani et al. 2016); 879.5 ± 0.8 s (post-2000 average, used by PRIMAT) | left column, second paragraph |
| helium error from the lifetime | σ(τ) = 1.0 s gives σ(Y) = 3.0 × 10⁻⁴ | same paragraph |
| baryon density | ω_b = 0.02236 ± 0.00029 (95 %) | Eq. (71) |
| helium predicted by PArthENoPE, PRIMAT | 0.24672, 0.24714 | Eqs. (72a), (72b), right column |
| deuterium, Cooke et al. (2018) | 10⁵ D/H = 2.527 ± 0.030 | right column, "Primordial deuterium" |
| N_eff | 3.046 | caption of Fig. 38 |

These are second-hand: the Planck paper quotes the abundance papers, which are not on this machine. The abundance is the
paper's "nucleon fraction" 4 n_He / n_b, not the mass fraction (the paper gives "helium mass fraction (YP ≈ 0.2454, nucleon
fraction YPBBN ≈ 0.2467 from Planck in ΛCDM)", PDF page 4, Sec. 2.1, in the list of changes).

The two code predictions are typed so that our module can be compared with the professional answer in a test. No theory
file carries them.
