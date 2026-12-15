# PDG 2025 masses, lifetimes and moments

| file | content | source |
|---|---|---|
| `mass_width_2025.txt` | masses and widths of all particles, "generated on 22-Apr-2025 by the Berkeley Particle Data Group ... intended for use in Monte Carlo programs" | PDG, 2025 update of S. Navas et al., Phys. Rev. D 110, 030001 (2024); copied unmodified from the owner's upload `05_particle-physics-datasets/data/pdg/` |
| `summary_values.csv` | thirteen summary values (W, Z, H masses; electron and muon anomalies; lepton masses; muon and tau mean lives; the two leptonic tau branching fractions; the CDF W mass that the PDG leaves out of its average) | written by `extract.py` from the PDG API database `pdgall-2025-v0.2.0.sqlite` (sha256 22c87661a8189d872a333ee269abc575db8e3e21bc8f4ba90f9b7dfcf0859f58, data release 2025-05-30, licence CC BY 4.0), same upload directory |
| `extract.py` | the extraction, rerunnable | this repository |

Notes.

- Nothing in `summary_values.csv` is typed. Rerun `python3 data/pdg-2025/extract.py`
  to regenerate it byte for byte.
- W mass: the database's numeric column holds 80.377 ± 0.012 GeV, its display
  text and `mass_width_2025.txt` hold 80.3692 ± 0.0133 GeV. The latter is the
  2025 value and is used; the row is marked in the CSV.
- The PDG average of the W mass excludes the CDF II result of 2022
  (80.4335 ± 0.0094 GeV, row `w_mass_not_in_average`), which disagrees with it
  by 3.9 standard deviations of the combined error. The eval that uses the
  average says so.
- `scale_factor` is the PDG's error inflation for inconsistent inputs (1.36 for
  the Higgs mass); the errors in the CSV already include it.
- The two tau branching fractions come from the PDG constrained fit and are
  correlated with each other; the database does not carry the correlation.
