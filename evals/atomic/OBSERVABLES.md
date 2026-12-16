# Observables of the atomic pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `atom.level_energy` | `nuclear_charge` (Z), `nuclear_mass_u`, `nuclear_charge_radius_fm`, level labels `n`, `l`, `j`, reference level `ref_n`, `ref_l`, `ref_j` (one-electron atom) | `energy_cm1` = [E(n,l,j) − E(ref)]/(hc), hyperfine centroids, cm⁻¹; may be zero or negative | atomic/hydrogen-levels, atomic/hydrogen-lamb-shift, atomic/hydrogen-fine-structure |
| `atom.ionization_energy` | `nuclear_charge`, `nuclear_mass_u`, `nuclear_charge_radius_fm`, `electrons` (number bound before ionization: 1 or 2), labels of the level ionized: `n`, `l` (of the outer electron; for two electrons the other one is in 1s), `multiplicity` (2S+1), `j` (total J) | `ionization_energy_ev`: energy to remove one electron, leaving the ion in its ground level, eV | atomic/helium-ionization, atomic/heliumlike-term-values, atomic/hydrogenlike-ionization, atomic/heliumlike-ionization |
| `constants.alpha` | none | `alpha`, the fine-structure constant | atomic/fine-structure-constant |
| `constants.proton_electron_mass_ratio` | none | `ratio` = m_p/m_e | atomic/proton-electron-mass-ratio |
| `atom.muonic_lamb_shift` | `nuclear_charge`, `nuclear_mass_mev`, `lepton_mass_mev` (the bound lepton: a muon), `nuclear_charge_radius_fm` (as measured with electrons) | `lamb_shift_mev` = E(2P₁/₂) − E(2S₁/₂), hyperfine centroids, meV | atomic/muonic-lamb-shift (record of the proton-radius puzzle, not counted) |
| `nucleus.charge_radius_electron_probe` | `nuclear_charge`, `mass_number`, `radius_from_muonic_atom_fm`, `method` ("electron-scattering", "hydrogen-spectroscopy", "deuterium-spectroscopy", "isotope-shift-with-muonic-proton"); for scattering also `q2_min_gev2`, `q2_max_gev2` | `charge_radius_fm`: the rms charge radius that the electron-based method measures | atomic/proton-radius, atomic/deuteron-radius (records, not counted) |
| `atom.k_alpha_xray` | `nuclear_charge` (Z; neutral atom with a vacancy in the K shell), `mass_number` (uranium only) | `k_alpha1_ev` = energy of the K-L3 line, or `k_alpha_splitting_ev` = K-L3 minus K-L2; each case asks for one | atomic/xray-k-lines |
| `atom.series_member_binding_energy` | `nuclear_charge`, `core_electrons` (closed shells under one valence electron), `atomic_mass_u` (neutral atom), `n`, `l`, `j` of the level asked for; `known_n_near`, `known_binding_ev_near`, `known_n_far`, `known_binding_ev_far`: the two nearest lower measured members of the same series | `binding_energy_ev`: energy that removes the valence electron from the level, leaving the ion in its ground level, eV | atomic/sodium-series-terms |
| `atom.valence_level_binding_energy` | `nuclear_charge`, `core_electrons` (closed shells under one valence electron), `atomic_mass_u` (neutral atom), `n`, `l`, `j` of the valence electron; nothing else measured on the atom | `binding_energy_ev`: energy that removes the valence electron from the level, leaving the ion in its ground level, eV | atomic/sodium-valence-levels |
| `atom.valence_doublet_splitting` | `nuclear_charge`, `core_electrons`, `atomic_mass_u` (neutral atom), `n`, `l` of the valence electron | `splitting_ev` = E(J = l + 1/2) − E(J = l − 1/2), eV; negative for an inverted doublet | atomic/sodium-fine-structure (a view, not counted) |

Conventions:

- `j` and `ref_j` are given as decimal numbers (0.5, 1.5, ...); `l` as an integer (0 = s).
- A nuclear mass is the mass of the bare nucleus. For 7Li, 9Be, 11B, 12C it is the AME2020 atomic mass minus Z
  electron masses plus the total electronic binding energy (NIST ASD) divided by c²; for the proton and the alpha
  particle it is the CODATA 2022 value.
- The `constants.*` observables ask for a number that the harness also hands out as a measured constant. Their evals
  list `forbidden_constants`: a theory that implements the observable and consumes any of them is refused as
  circular (harness/run.py); a theory that takes the constant as an input does not implement the observable.
