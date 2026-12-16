# Observables of the quantum pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). One row per observable; add yours at the end of the table
of your section (foundations, single-particle interference, the quantum-era laboratory).

## Foundations (Bell, GHZ, Leggett, delayed choice, the eraser)

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `bell.chsh` | `setting_a_deg` = [a0, a1], `setting_b_deg` = [b0, b1] (directions in the Z-X plane of the Bloch or Poincaré sphere, degrees from Z; twice the polarizer angle for photons), `correlation_zz`, `correlation_xx` (correlation of the source with both stations along Z, along X), `readout_fidelity_a`, `readout_fidelity_b` | `chsh_s` = \|E(a0,b0) + E(a0,b1) + E(a1,b0) − E(a1,b1)\| | quantum/bell-chsh, quantum/bell-human-choices, quantum/bell-munich-raw |
| `bell.ch_ratio` | `source_weight_hh`, `source_weight_vv`, `source_coherence` (a pair source that makes both photons H or both V, coherently), `alice_angle_deg` = [a, a′], `bob_angle_deg` = [b, b′] (polarizer angles from vertical), `efficiency_alice`, `efficiency_bob`, `pair_probability_per_trial`, `background_alice_per_trial`, `background_bob_per_trial`, `singles_alice_per_trial`, `singles_bob_per_trial` (measured in the run) | `ch_ratio` = P(++\|ab) / [P(+0\|ab′) + P(0+\|a′b) + P(++\|a′b′)], one detector per side, + a click and 0 none | quantum/bell-nist-published, quantum/bell-nist-raw |
| `ghz.four_photon` | `correlation_xxxx`, `correlation_xyxy`, `correlation_xxyy` (measured averages of the product of four ±1 outcomes; x linear at 45°, y circular) | `correlation_xyyx`; `mabk_value` = \|⟨A⟩\| of the Mermin–Ardehali–Belinskii–Klyshko combination | quantum/ghz-mermin |
| `bell.leggett` | `difference_angle_deg` (φ on the Poincaré sphere), `visibility` = [H/V, diagonal, circular] | `leggett_s` = \|E11(φ) + E23(0)\| + \|E22(φ) + E23(0)\| for settings in two orthogonal planes | quantum/leggett-inequality |
| `interference.delayed_choice` | `paths_recombined` (1 or 0: output beam splitter in place or not), `choice_after_entry` (1 if that was decided after the photon passed the input beam splitter), `source_g2_zero` | `fringe_visibility` at one output port as the phase is scanned | quantum/delayed-choice |

Conventions:

- Outcomes are ±1 (or "click"/"no click" where one detector per side is used); E is the average of the product.
- Directions are angles on the Bloch (Poincaré) sphere, so that spins and photon polarizations are asked in the
  same language. A linear polarizer at angle φ is the direction 2φ.
- A source is described by what the experimenters measured on it before the test (correlations, visibilities,
  detection efficiencies, background rates), never by a state vector alone: a theory without state vectors must
  be able to read the question.

## The quantum-era laboratory and single-particle interference (owner: pk-interference)

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `matterwave.two_slit_fringes` | `slit_width_m`, `slit_separation_m`, `kinetic_energy_ev`, `particle` (label) | `single_slit_fwhm_over_fringe_spacing` = width at half maximum of the one-slit pattern over the spacing of the two-slit maxima; 0 if there are no fringes | quantum/double-slit-electrons |
| `matterwave.grating_first_order_angle` | `mass_u`, `speed_m_s`, `grating_period_m` | `first_order_angle_rad`; 0 if the grating only casts a shadow | quantum/molecule-diffraction |
| `photon.scattered_wavelength_shift` | `incident_wavelength_m`, `scattering_angle_deg` | `wavelength_shift_m` = scattered minus incident wave-length | quantum/compton-shift |
| `photoelectric.stopping_potential_difference` | `frequency_low_hz`, `frequency_high_hz`, `irradiance_w_m2` (the same at both frequencies) | `stopping_potential_difference_v` = stopping potential at the higher frequency minus that at the lower | quantum/photoelectric-h |
| `electron.inelastic_collision_spacing` | `resonance_wavelength_m` (resonance line of the vapour) | `current_maxima_spacing_v` = volts between neighbouring maxima of the collector current | quantum/franck-hertz |
| `atom.beam_magnetic_deflection` | `orbital_l`, `spin_s`, `total_j` (quantum numbers of the ground level) | `number_of_beams`; `repelled_beam_moment_bohr_magnetons` = moment component along the field that gives the mean deflection of the repelled atoms | quantum/stern-gerlach |
| `atom.lande_g_factor` | `orbital_l`, `spin_s`, `total_j` (the term label and J), `level` (label) | `g_factor` = sublevel spacing over (Bohr magneton × field) | quantum/zeeman-lande-g |
| `hall.quantized_resistance` | `plateau_index` (integer) | `hall_resistance_ohm` | quantum/quantum-hall |
| `hall.plateau_resistance_difference` | `material_a`, `material_b` (labels), `plateau_index_a`, `plateau_index_ratio_b_over_a` (1 in the experiment; the null handle) | `relative_resistance_difference` = [R_H(A) − R_H(B)]/R_H(A) | quantum/quantum-hall-universality |

Conventions of this section:

- A label input (`measurement`, `laboratory`, `photograph`) carries no physics. It tells apart repeated measurements of the same question, which the harness would otherwise merge.
- Differences are asked where an offset of the apparatus would otherwise enter (contact potentials in the photoelectric effect).
- The Bohr magneton is e ħ / 2 m_e; a moment "component" is along the field direction.

## Photons in matter (owner: pk-gamma)

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `photon.incoherent_cross_section` | `Z`, `photon_energy_mev` (array) | `cross_section_b_per_electron` (array): incoherent (Compton) scattering cross-section of the atom divided by Z, barn | quantum/photon-attenuation (a preview; the targets are the NIST XCOM calculation) |
| `matter.spontaneous_radiation` | `sensitivity_m3` (counts = sensitivity/L³ for an emission rate (2/3) G e² N² N_atoms/(π^{3/2} ε₀ c³ L³ ω)), `nuclear_position_spread_m` (r.m.s. displacement of a nucleus in the crystal), `window_low_kev`, `window_high_kev`, `acquisition_days`, `detector_material` | `signal_counts` = expected counts in the window from radiation emitted spontaneously by matter, beyond known radioactivity (0 if none) | quantum/collapse-spontaneous-radiation |

The measured features of gamma-ray spectra (escape peaks, the annihilation line, a Compton edge) are in the nuclear
pack: `photon.spectrum_feature`, nuclear/gamma-spectrum-features.

Charge quantization on one drop: `charge.drop_ladder_integrality` (inputs `number_of_states`, `smallest_quotient`,
`largest_quotient`: how many states of charge and how many units of the smallest change they span; output
`mean_square_distance_from_whole_numbers` of the total charges divided by the smallest change, for a perfect
measurement), quantum/millikan-charge-quantization.

## Raw records of quantum optics (owner: pk-zenodo)

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `photon.pulse_train_interference` | `pulse_period_ns`; `hbt_zero_delay_fraction`, `hbt_one_period_fraction`, `hbt_two_period_fraction` (the light behind a single balanced beam splitter: coincidence peaks at 0, ±1, ±2 periods over the far peaks); the same three with the prefix `reference_` for the reference condition; `reference_zero_delay_fraction`, `reference_one_period_fraction` (this question's answer as measured under the reference condition) | `zero_delay_fraction`, `one_period_fraction`: coincidence peaks at 0 and at ±1 period over the far peaks, behind an interferometer whose arms differ by one pulse period | quantum/hom-quantum-dot |
| `photon.zero_delay_coincidences` | `pulse_period_ns`; `one_period_fraction`, `two_period_fraction` (coincidence peaks at ±1 and ±2 periods over the far peaks, behind a single balanced beam splitter) | `zero_delay_fraction`: the coincidence peak at zero time difference over the far peaks (g2(0)) | quantum/photon-antibunching |

`bell.chsh` (foundations section) is also used by quantum/bell-innsbruck-raw, with the same inputs and a label.
