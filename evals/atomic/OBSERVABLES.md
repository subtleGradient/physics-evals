# Observables of the atomic pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry their units.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `atom.level_energy` | `nuclear_charge` (Z), `nuclear_mass_u`, `nuclear_charge_radius_fm`, level labels `n`, `l`, `j`, reference level `ref_n`, `ref_l`, `ref_j` (one-electron atom) | `energy_cm1` = [E(n,l,j) − E(ref)]/(hc), hyperfine centroids, cm⁻¹; may be zero or negative | atomic/hydrogen-levels, atomic/hydrogen-lamb-shift, atomic/hydrogen-fine-structure |
| `atom.ionization_energy` | `nuclear_charge`, `nuclear_mass_u`, `nuclear_charge_radius_fm`, `electrons` (number bound before ionization: 1 or 2), labels of the level ionized: `n`, `l` (of the outer electron; for two electrons the other one is in 1s), `multiplicity` (2S+1), `j` (total J) | `ionization_energy_ev`: energy to remove one electron, leaving the ion in its ground level, eV | atomic/helium-ionization, atomic/heliumlike-term-values, atomic/hydrogenlike-ionization, atomic/heliumlike-ionization |
| `constants.alpha` | none | `alpha`, the fine-structure constant | atomic/fine-structure-constant |
| `constants.proton_electron_mass_ratio` | none | `ratio` = m_p/m_e | atomic/proton-electron-mass-ratio |

Conventions:

- `j` and `ref_j` are given as decimal numbers (0.5, 1.5, ...); `l` as an integer (0 = s).
- A nuclear mass is the mass of the bare nucleus. For 7Li, 9Be, 11B, 12C it is the AME2020 atomic mass minus Z
  electron masses plus the total electronic binding energy (NIST ASD) divided by c²; for the proton and the alpha
  particle it is the CODATA 2022 value.
- The `constants.*` observables ask for a number that the harness also hands out as a measured constant. Their evals
  list `forbidden_constants`: a theory that implements the observable and consumes any of them is refused as
  circular (harness/run.py); a theory that takes the constant as an input does not implement the observable.

Added with the history-of-physics evals:

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `atom.rydberg_frequency` | `electron_charge_esu`, `charge_to_mass_emu_per_g`, `planck_constant_erg_s` (as measured without spectroscopy; Gaussian and electromagnetic units as printed) | `rydberg_frequency_hz`: N, where the lines of atomic hydrogen have frequency N (1/n1² − 1/n2²) | atomic/rydberg-from-e-m-h-1924 |

Added with the evals on heavier atoms (third session, `pk-atomic2b`):

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `atom.collision_maxima_spacing` | `resonance_line_air_wavelength_nm` (the resonance line of the vapour, in air), `ionization_energy_ev` (limit of the spectral series, from spectroscopy) | `maxima_spacing_volt`: accelerating voltage between neighbouring maxima of the collector current of a Franck-Hertz tube | atomic/franck-hertz-1914 |
| `atom.lande_g` | `nuclear_charge`, `coupling` ('LS' or 'J1K'), labels `n`, `l`, `j`; LS: `multiplicity`, `triplet_energies_ev` (J = l-1, l, l+1), `singlet_energy_ev` (measured energies of the configuration 6s nl); J1K: `core_l`, `core_multiplicity`, `core_j`, `k` | `g_factor`: splitting of neighbouring magnetic sublevels in a weak field, in units of mu_B B | atomic/mercury-lande-g |
| `atom.valence_term_value` | `nuclear_charge`, `nuclear_mass_u`, `core_electrons` (electrons in closed shells), labels `n`, `l`, `j` of the valence level | `term_value_ev`: energy to remove the valence electron from that level, leaving the ion in its ground level, eV. (Not `atom.ionization_energy`: that observable's inputs describe one- and two-electron atoms by `electrons` and `multiplicity`, and the rows that implement it decline more than two electrons.) | atomic/sodium-term-values |
| `atom.fine_structure_interval` | `nuclear_charge`, `nuclear_mass_u`, `core_electrons`, labels `n`, `l` of the valence term | `interval_ev`: E(j = l + 1/2) − E(j = l − 1/2), eV; negative for an inverted doublet | atomic/sodium-doublets |

Added with the evals on muonic atoms (third session, `pk-proton`):

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `muonic_atom.lamb_shift` | `nuclear_charge`, `nuclear_mass_u`, `nuclear_charge_radius_fm` (as determined with electrons only), `lepton_mass_u` (mass of the bound negative lepton; the muon) | `lamb_shift_milli_ev`: E(2P1/2) − E(2S1/2), hyperfine centroids, in meV (10⁻³ eV); positive when 2S lies lower. (Not `atom.level_energy`: that observable has no input for the mass of the bound particle, and every row that implements it would answer for an electron.) | atomic/muonic-hydrogen-lamb-shift, atomic/muonic-helium3-lamb-shift, atomic/muonic-lamb-shift-by-radius-source |
