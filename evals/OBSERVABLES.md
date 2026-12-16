# Observable registry

An eval binds an **observable** (a named question with fixed input and output
fields) to a dataset. A theory implements an observable once and is then tested by
every eval that uses it. Field names carry their units.

Each pack keeps its own registry; add a row there in the same commit as the first
eval that uses a new observable.

| pack | registry | what it asks |
|---|---|---|
| gravity | [gravity/OBSERVABLES.md](gravity/OBSERVABLES.md) | orbits, light, clocks, gyroscopes and shadows around one body |
| dynamics | [dynamics/OBSERVABLES.md](dynamics/OBSERVABLES.md) | gravity that moves: wave speed, orbital decay of binaries, self-gravitating bodies, preferred frames, anomalous accelerations |
| lorentz | [lorentz/OBSERVABLES.md](lorentz/OBSERVABLES.md) | the null tests: isotropy, time dilation, dispersion, free fall, wave polarization |
| cosmology | [cosmology/OBSERVABLES.md](cosmology/OBSERVABLES.md) | distances and expansion rate against redshift |
| galaxies | [galaxies/OBSERVABLES.md](galaxies/OBSERVABLES.md) | rotation, acceleration and lensing from the visible matter |
| atomic | [atomic/OBSERVABLES.md](atomic/OBSERVABLES.md) | levels and ionization energies of one- and two-electron atoms; constants asked as predictions |
| nuclear | [nuclear/OBSERVABLES.md](nuclear/OBSERVABLES.md) | binding energies, radii, separation energies, nucleon scattering |
| particle | [particle/OBSERVABLES.md](particle/OBSERVABLES.md) | cross sections, the running coupling, electroweak relations |
| matter | [matter/OBSERVABLES.md](matter/OBSERVABLES.md) | ordinary matter in bulk: phase coexistence and sound in a fluid from its measured thermodynamic response; the shear relaxation of viscous liquids; a vortex pair in a trapped superfluid |
| quantum | [quantum/OBSERVABLES.md](quantum/OBSERVABLES.md) | foundations and the quantum-era laboratory: Bell, GHZ and Leggett tests, delayed choice, interference of single particles, Stern-Gerlach, photoelectric effect, Compton scattering, Franck-Hertz, Zeeman, quantum Hall |
| electromagnetism | [electromagnetism/OBSERVABLES.md](electromagnetism/OBSERVABLES.md) | charges, currents, fields and light as a wave: Fizeau drag, Kaufmann, cathode rays, the speed of light from electrical units, Sagnac, Faraday rotation, the neutrality of matter |
| mechanics | [mechanics/OBSERVABLES.md](mechanics/OBSERVABLES.md) | classical mechanics and laboratory gravity: Kepler's third law, the Moon test, Cavendish and the measurements of G |
| thermal | [thermal/OBSERVABLES.md](thermal/OBSERVABLES.md) | heat and radiation as thermodynamics: the electron's charge from the two constants of black-body radiation |
| devices | [devices/OBSERVABLES.md](devices/OBSERVABLES.md) | the physics of electrical engineering and radio: condenser circuits, coupled circuits, the cyclotron |
| cross | [cross/OBSERVABLES.md](cross/OBSERVABLES.md) | questions that need two sectors in one calculation: the radius of a white dwarf from its mass (a slot; no data yet) |

`./pe list` prints every eval with its observable.

## Observables added in the third session

One line per observable that a pack registry gained in the third session (the five new packs, and the new
rows of nuclear, particle, atomic, matter and cosmology). The fields are in the pack registry; this list
only says that the name is taken and where it is used. As of 2026-12-15, 19:50 PST, from the committed
`eval.yaml` files and the pack registries; observables of the first two sessions are in the pack
registries only.

| observable | pack registry | evals that use it |
|---|---|---|
| `bell.chsh` | [quantum](quantum/OBSERVABLES.md) | quantum/bell-chsh, quantum/bell-human-choices, quantum/bell-munich-raw |
| `bell.ch_ratio` | [quantum](quantum/OBSERVABLES.md) | quantum/bell-nist-published, quantum/bell-nist-raw |
| `ghz.four_photon` | [quantum](quantum/OBSERVABLES.md) | quantum/ghz-mermin |
| `bell.leggett` | [quantum](quantum/OBSERVABLES.md) | quantum/leggett-inequality |
| `interference.delayed_choice` | [quantum](quantum/OBSERVABLES.md) | quantum/delayed-choice |
| `matterwave.two_slit_fringes` | [quantum](quantum/OBSERVABLES.md) | quantum/double-slit-electrons |
| `matterwave.grating_first_order_angle` | [quantum](quantum/OBSERVABLES.md) | quantum/molecule-diffraction |
| `photon.scattered_wavelength_shift` | [quantum](quantum/OBSERVABLES.md) | quantum/compton-shift |
| `photoelectric.stopping_potential_difference` | [quantum](quantum/OBSERVABLES.md) | quantum/photoelectric-h |
| `electron.inelastic_collision_spacing` | [quantum](quantum/OBSERVABLES.md) | quantum/franck-hertz |
| `atom.beam_magnetic_deflection` | [quantum](quantum/OBSERVABLES.md) | quantum/stern-gerlach |
| `atom.lande_g_factor` | [quantum](quantum/OBSERVABLES.md) | quantum/zeeman-lande-g |
| `hall.quantized_resistance` | [quantum](quantum/OBSERVABLES.md) | quantum/quantum-hall |
| `hall.plateau_resistance_difference` | [quantum](quantum/OBSERVABLES.md) | quantum/quantum-hall-universality |
| `photon.incoherent_cross_section` | [quantum](quantum/OBSERVABLES.md) | quantum/photon-attenuation |
| `matter.spontaneous_radiation` | [quantum](quantum/OBSERVABLES.md) | quantum/collapse-spontaneous-radiation |
| `light.drag_coefficient` | [electromagnetism](electromagnetism/OBSERVABLES.md) | electromagnetism/fizeau-drag |
| `light.speed_from_unit_ratio` | [electromagnetism](electromagnetism/OBSERVABLES.md) | electromagnetism/hist-light-speed-from-units |
| `magnet.gyromagnetic_g_factor` | [electromagnetism](electromagnetism/OBSERVABLES.md) | electromagnetism/barnett |
| `electron.speed_from_magnetic_rigidity` | [electromagnetism](electromagnetism/OBSERVABLES.md) | electromagnetism/kaufmann-1906 |
| `cathode_rays.magnetic_rigidity` | [electromagnetism](electromagnetism/OBSERVABLES.md) | electromagnetism/hist-cathode-ray-rigidity |
| `cathode_rays.equal_deflexion_angle` | [electromagnetism](electromagnetism/OBSERVABLES.md) | electromagnetism/hist-cathode-ray-crossed-fields |
| `light.sagnac_beat_frequency` | [electromagnetism](electromagnetism/OBSERVABLES.md) | electromagnetism/sagnac-earth-rotation |
| `charge.net_charge_of_matter` | [electromagnetism](electromagnetism/OBSERVABLES.md) | electromagnetism/charge-neutrality |
| `magnetooptic.verdet_constant` | [electromagnetism](electromagnetism/OBSERVABLES.md) | electromagnetism/faraday-rotation |
| `gravity.constant_measured` | [mechanics](mechanics/OBSERVABLES.md) | mechanics/newtonian-constant |
| `orbit.distances_from_periods` | [mechanics](mechanics/OBSERVABLES.md) | mechanics/hist-kepler-third-law |
| `gravity.surface_fall_from_orbit` | [mechanics](mechanics/OBSERVABLES.md) | mechanics/hist-moon-test |
| `gravity.earth_mean_density` | [mechanics](mechanics/OBSERVABLES.md) | mechanics/boys-1895, mechanics/cavendish-1798 |
| `radiation.elementary_charge_from_constants` | [thermal](thermal/OBSERVABLES.md) | thermal/radiation-constants-to-electron-charge |
| `circuit.discharge_wavelength` | [devices](devices/OBSERVABLES.md) | devices/hist-condenser-discharge-wavelength |
| `circuit.coupled_wavelengths` | [devices](devices/OBSERVABLES.md) | devices/hist-coupled-circuit-wavelengths |
| `circuit.natural_frequency` | [devices](devices/OBSERVABLES.md) | devices/hist-tesla-oscillator-frequency |
| `cyclotron.resonant_wavelength` | [devices](devices/OBSERVABLES.md) | devices/hist-cyclotron-resonance |
| `photon.spectrum_feature` | [nuclear](nuclear/OBSERVABLES.md) | nuclear/gamma-spectrum-features |
| `nucleus.gamma_line` | [nuclear](nuclear/OBSERVABLES.md) | nuclear/gamma-lines |
| `decay.lifetime_from_boson_masses` | [particle](particle/OBSERVABLES.md) | particle/muon-lifetime |
| `collider.tau_polarisation` | [particle](particle/OBSERVABLES.md) | particle/tau-polarisation |
| `collider.lepton_pair_production` | [particle](particle/OBSERVABLES.md) | particle/lepton-pairs-above-z |
| `jets.three_jet_energy_sharing` | [particle](particle/OBSERVABLES.md) | particle/three-jet-angular |
| `qcd.colour_factors` | [particle](particle/OBSERVABLES.md) | particle/colour-factors |
| `jets.three_jet_fraction_scaling` | [particle](particle/OBSERVABLES.md) | particle/three-jet-rate-running |
| `hadron.glueball_mass` | [particle](particle/OBSERVABLES.md) | particle/glueball-spectrum |
| `hadron.exotic_mass` | [particle](particle/OBSERVABLES.md) | particle/exotic-hadrons |
| `atom.muonic_lamb_shift` | [atomic](atomic/OBSERVABLES.md) | atomic/muonic-lamb-shift |
| `nucleus.charge_radius_electron_probe` | [atomic](atomic/OBSERVABLES.md) | atomic/deuteron-radius, atomic/proton-radius |
| `atom.k_alpha_xray` | [atomic](atomic/OBSERVABLES.md) | atomic/xray-k-lines |
| `optics.index_from_absorption` | [matter](matter/OBSERVABLES.md) | matter/kramers-kronig |
| `triboelectric.charge_density` | [matter](matter/OBSERVABLES.md) | matter/triboelectric-polymers, matter/triboelectric-series |
| `optics.metal_index_extrapolation` | [matter](matter/OBSERVABLES.md) | matter/drude-metals |
| `cosmo.time_dilation` | [cosmology](cosmology/OBSERVABLES.md) | cosmology/supernova-time-dilation |
| `galaxy.surface_brightness_dimming` | [cosmology](cosmology/OBSERVABLES.md) | cosmology/tolman-surface-brightness |
| `cosmo.dark_energy_density` | [cosmology](cosmology/OBSERVABLES.md) | cosmology/cosmological-constant-magnitude |
| `decay.proton_partial_rate` | [particle](particle/OBSERVABLES.md) | particle/proton-lifetime |
| `gravity.inverse_square_deviation_range` (inputs `strength_alpha`, `separation_min_m`, `separation_max_m`, `range_scan_min_m`, `range_scan_max_m`; output `range_m`) | gravity (not yet a row in [gravity/OBSERVABLES.md](gravity/OBSERVABLES.md)) | gravity/inverse-square-short-range |
| `gravity.graviton_mass` (input `hubble_constant_km_s_mpc`; output `graviton_mass_ev`) | dynamics (not yet a row in [dynamics/OBSERVABLES.md](dynamics/OBSERVABLES.md)) | dynamics/graviton-mass-bound |
| `binary.gravity_boost` (inputs `external_acceleration_m_s2`, `separation_max_kau`; output `gravity_boost`) | galaxies (not yet a row in [galaxies/OBSERVABLES.md](galaxies/OBSERVABLES.md)) | galaxies/wide-binaries |
| `orbit.external_field_quadrupole` (inputs `gm_m3_s2`, `external_acceleration_m_s2`; output `quadrupole_s2`) | dynamics (not yet a row in [dynamics/OBSERVABLES.md](dynamics/OBSERVABLES.md)) | dynamics/solar-system-quadrupole |
| `photon.pulse_train_interference` | [quantum](quantum/OBSERVABLES.md) | quantum/hom-quantum-dot (`bell.chsh` is also used by quantum/bell-innsbruck-raw) |
| `photon.zero_delay_coincidences` | [quantum](quantum/OBSERVABLES.md) | quantum/photon-antibunching |
| `atom.valence_level_binding_energy` | [atomic](atomic/OBSERVABLES.md) | atomic/sodium-valence-levels |
| `atom.series_member_binding_energy` | [atomic](atomic/OBSERVABLES.md) | atomic/sodium-series-terms |
| `atom.valence_doublet_splitting` | [atomic](atomic/OBSERVABLES.md) | atomic/sodium-fine-structure |
| `nucleus.alpha_half_life` | [nuclear](nuclear/OBSERVABLES.md) | nuclear/alpha-decay-half-lives |
| `nucleus.magnetic_moment` | [nuclear](nuclear/OBSERVABLES.md) | nuclear/magnetic-moments-odd-a |
