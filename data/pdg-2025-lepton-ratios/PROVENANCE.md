# PDG 2025 averages of lepton-flavour ratios

| file | content | source |
|---|---|---|
| `ratios.csv` | eight ratios of decay rates that differ only in the lepton: π → eν / π → μν (photons included), K → eν / K → μν, three ratios of Z → ℓℓ, three of W → ℓν; the PDG's "our average" (value type AC) of the 2025 edition | written by `extract.py` from the PDG API database `pdgall-2025-v0.2.0.sqlite` (sha256 22c87661a8189d872a333ee269abc575db8e3e21bc8f4ba90f9b7dfcf0859f58, owner's upload `05_particle-physics-datasets/data/pdg/`, licence CC BY 4.0) |
| `measurements.csv` | the measurements the database lists under each ratio, with year and whether they enter the average | same |
| `extract.py` | the extraction, rerunnable | this repository |

Nothing is typed. `scale_factor` is the PDG's error inflation for inconsistent inputs (1.29 for
W → τν / W → eν, 2.02 for W → τν / W → μν, where the LEP value is high); the errors in the CSV
already include it. Within the Z family and within the W family the three ratios are not
independent; the eval uses two of each and builds their covariance from the three errors
(see its README).
