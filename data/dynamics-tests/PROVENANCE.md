# Dynamics pack — numbers typed from papers

Every YAML file here was typed by hand on 2026-12-15 from a PDF supplied by the repository owner
(`Uploads/35_reference-pdfs-3/` and `Uploads/38_reference-pdfs-4-invalidation-suite/`), read with
`pdftotext`. Each number carries the page, table or equation it came from as a comment. Nothing here
was typed from memory. These files add to `data/gravity-tests/` (typed by the gravity pack), which
holds the primary numbers of the same papers; the evals of the dynamics pack read both.

The typing is checked by machine: `python3 evals/dynamics/check_typed_numbers.py` rebuilds each
value as the paper prints it and finds it on the stated page of the extracted text (68 of 68
entries). The YAML and the patterns were written by the same context; the files **have not yet
been checked by a second reader**, as docs/PROCESS.md requires.

| file | paper | what is taken | enters a target? |
|---|---|---|---|
| `will2014_dynamics.yaml` | C. M. Will, arXiv:1403.7377v1 | frequency of best sensitivity of ground-based interferometers (p.77); size of the Pioneer anomaly (p.24) | no: an input label and the width of a prior |
| `gw170817_context.yaml` | LVC, Fermi GBM, INTEGRAL, arXiv:1710.05834 | host-galaxy distance, GW distance, chance-coincidence probability; Sec. 4.3: mass and inner radius of the Milky Way model, published bound on γ_GW − γ_EM | the mass and radius are inputs of dynamics/gw170817-shapiro-delay; the rest is quoted under theory_laden |
| `binary_pulsars_extra.yaml` | Weisberg & Huang, arXiv:1606.02744; Kramer et al., arXiv:2112.06795 | B1913+16: GR value of the decay, GR masses, Galactic-model inputs. J0737−3039A: mass-loss term, GW part of the decay (Eq. 44), 3.5PN term, GR total, 2PN periastron advance, masses from s and R, inclinations from eclipses and scintillation | yes: Eq. (44) is the J0737 target of dynamics/binary-pulsar-orbital-decay; the rest are cross-checks |
| `sep_gdot_frames.yaml` | Will, arXiv:1403.7377v1; Williams et al., arXiv:gr-qc/0411113v2; Biskupek et al., arXiv:2012.12032v1; Oost et al., arXiv:1802.04303v3; Jacobson, arXiv:0801.1547 | PPN limits (Table 4), Box 2 terms, Nordtvedt formula and self-energies, Table 5 (G-dot), Hubble constant, solar mass loss; laboratory composition test; earlier and joint LLR fits; weak- and strong-field limits on α₁, α₂; Einstein-aether statements | yes: limits on α₁, α₂, ξ; Mars-ephemeris G-dot; the rest is context |

Checks that the typed numbers are self-consistent (unit tests in `evals/dynamics/tests/`):

- Weisberg & Huang's Keplerian parameters, periastron advance and γ, put through the
  first-post-Newtonian formulas and the quadrupole formula, give dP_b/dt = −2.40263×10⁻¹² and masses
  1.4379, 1.3905 M☉ (the paper: −2.40263(5)×10⁻¹²; 1.438(1), 1.390(1)).
- Kramer et al.'s masses put through the quadrupole formula give −1.247810×10⁻¹²
  (the paper: −1.247810(+6/−7)×10⁻¹²).
- Kepler's third law with x_A, R and s gives 1.33783 and 1.24868 M☉ (the paper, p.22: 1.3379(29),
  1.2487(14)).
- The same lag with the paper's Milky Way model gives −2.5×10⁻⁷ ≤ γ_GW − γ_EM ≤ 1.2×10⁻⁶
  (the paper: −2.6×10⁻⁷, 1.2×10⁻⁶).
- The GW170817 window recomputed from the delay, the distance and the assumed emission lags is
  (−0.65, +3.09)×10⁻¹⁵ in c/v − 1 (the paper: −3×10⁻¹⁵ ≤ Δv/v ≤ +7×10⁻¹⁶).

Known oddities in the sources:

- Will's 2014 Table 4 has no row for the weak-field bound on α₂ (the alignment of the Sun's spin
  axis). Jacobson (2008) quotes 4×10⁻⁷ from Will's earlier review and Oost et al. (2018) quote
  10⁻⁷; the eval uses 4×10⁻⁷.
- Will's Table 4 gives α̂₁ < 7×10⁻⁵ and α̂₂ < 2×10⁻⁹ from pulsars with no confidence level; Oost et al.
  quote 10⁻⁵ and 10⁻⁹ "at 95% confidence" from a later analysis. The eval uses Will's.
- Will's Table 5 Mars-ephemeris value bounds the Sun's GM; whether solar mass loss was removed is
  not stated there.
- Fienga & Minazzoli's Table 10 (in `data/gravity-tests/fienga2023.yaml`) is headed "mas/yr" and
  captioned "per orbit".
