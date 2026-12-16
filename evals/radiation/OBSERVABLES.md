# Observables of the radiation pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Energies in keV.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `photon.compton_edge` | `gamma_energy_kev` | `compton_edge_kev`: the largest energy one scattering off a free electron at rest gives the electron | radiation/compton-edge-hpge |
| `photon.pair_peaks` | escape cases: `gamma_energy_kev`, `escaped_annihilation_quanta` (1 or 2); annihilation cases: `annihilating_pair` (label), `photons` (2) | `escape_peak_kev` (position of the satellite peak) or `annihilation_photon_kev` (energy of one annihilation photon); a case asks for one of them | radiation/pair-escape-peaks-hpge |
| `xray.k_alpha` | `atomic_number` | `k_alpha1_ev` (energy of the K-L3 line), `k_alpha_doublet_ev` (K-L3 minus K-L2) | radiation/k-alpha-x-ray-lines |
| `photon.incoherent_cross_section` | `atomic_number`, `photon_energy_mev` (array) | `incoherent_barn_per_electron` (array): Compton scattering cross section of the atom divided by Z | radiation/compton-cross-section-xcom |
| `nucleus.alpha_half_life` | `atomic_number`, `mass_number` (of the parent), `q_alpha_kev` (from atomic masses) | `alpha_half_life_s`: partial half-life for alpha decay | radiation/alpha-decay-half-lives |

Conventions:

- A case of `photon.pair_peaks` carries either the two escape inputs or the two annihilation inputs, and asks for
  the matching output only.
- The electron is free and at rest; binding is not part of the question.
