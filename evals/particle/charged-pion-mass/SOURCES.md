# Sources: charged-pion-mass

## Data

| file | content |
|---|---|
| data/pion_mass.csv | PDG Monte Carlo number, mass and uncertainty of the charged pion |

Source: `~/Uploads/05_particle-physics-datasets/data/pdg/pdgall-2025-v0.2.0.sqlite` (Particle Data Group,
S. Navas et al., Phys. Rev. D 110, 030001 (2024) and 2025 update), node `S008M` "pi+- MASS", the row of
`pdgdata` with `in_summary_table = 1`: 139.57039 +- 0.00018 MeV (PDG fit, uncertainty scaled by 1.8).
The Monte Carlo number 211 is read from table `pdgparticle` (name "pi+").

Extraction: `python3 extract.py`; no number is typed.

## What the number is

The charged pion mass comes from X-ray transition energies of pionic atoms (pionic nitrogen and magnesium)
and from the muon momentum in pion decay at rest. The conversion from X-ray energies uses bound-state QED
for the exotic atom; nothing about the strong interaction is assumed.

## Judgment calls

- reference: null. The Standard Model has no prediction of this number from other measured constants:
  lattice QCD needs the light-quark masses, which are themselves fixed from the pion and kaon masses. The
  standard theory in this repository declines the question. The eval exists because candidate theories state
  closed formulas for the pion mass, and such a statement should be scored.
- One point with a relative uncertainty of 1.3e-6: the eval tests a number, not a functional form. A theory
  can pass it by construction; the parameter and literal counts on the leaderboard are the safeguard.
- The uncertainty includes PDG's scale factor (1.76) for the spread of the input measurements.
