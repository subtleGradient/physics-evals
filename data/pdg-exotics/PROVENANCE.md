# Exotic hadrons with charm and their possible constituents (owner: pk-qcd)

| file | content | how it was made |
|---|---|---|
| `exotic_states.csv` | mass, quantum numbers and PDG name of eleven states | `extract.py` from `~/Uploads/05_particle-physics-datasets/data/pdg/pdgall-2025-v0.2.0.sqlite` (PDG API database, edition 2025, CC BY 4.0): table `pdgdata` for the mass (identifier `<id>M`), table `pdgparticle` for the rest |
| `ordinary_hadrons.csv` | 25 ordinary hadrons: mass per charge state, quantum numbers, quark content | same script: masses from `data/pdg-2025/mass_width_2025.txt` by Monte Carlo number, quantum numbers from `pdgparticle`, quark content decoded from the Monte Carlo number |
| `valence.yaml` | minimal quark content and charge of each exotic state | typed from page 1 of the state's PDG 2026 listing (`~/Uploads/10_pdg-reviews-hadron-spectroscopy/listings/`); `check_valence.py` finds the 15 quoted strings |
| `extract.py`, `check_valence.py` | rerunnable | this repository |

Nothing numerical is typed: `python3 data/pdg-exotics/extract.py` regenerates both CSV files.

Found while extracting: the database's `pdgparticle` table gives the P_c cbar s(4338) and the
T_c c cbar cbar(6900) the charge +1 (names ending in "+"). Both are neutral: they are seen in
J/ψ Λ and J/ψ J/ψ, and the 2026 listings are headed "Pccs(4338)0" and "Tcccc(6900)0". The charge in
`valence.yaml` is used, not the database's.

Used by `evals/particle/exotic-hadrons`.
