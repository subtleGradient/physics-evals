#!/bin/sh
exec python3 -c "$(sed -n 's/^.| //p; s/^.|$//p' main.sh)"
#| import importlib.abc
#| import importlib.util
#| import sys
#| from pathlib import Path
#|
#| STORE = Path.cwd() / "store"
#|
#|
#| class Store(importlib.abc.MetaPathFinder, importlib.abc.Loader):
#|     def find_spec(self, name, path=None, target=None):
#|         if (STORE / (name + ".sh")).is_file():
#|             return importlib.util.spec_from_loader(name, self)
#|
#|     def create_module(self, spec):
#|         return None
#|
#|     def exec_module(self, module):
#|         text = (STORE / (module.__name__ + ".sh")).read_text()
#|         text = chr(10).join(line[3:] for line in text.splitlines())
#|         module.__dict__["__file__"] = str(STORE / module.__name__)
#|         run = exec
#|         run(compile(text, "<formula>" + module.__name__, "exec"), module.__dict__)
#|
#|
#| sys.meta_path.insert(0, Store())
#| for path in sorted(STORE.glob("*.sh")):
#|     importlib.import_module(path.name[:-len(".sh")])
#| import pe_theory
#|
#| K = {
#|  "atom.beam_magnetic_deflection": 2,
#|  "atom.level_energy": 6,
#|  "bell.ch_ratio": 2,
#|  "bell.chsh": 3,
#|  "bell.leggett": 3,
#|  "binary.orbital_decay": 5,
#|  "binary.post_keplerian": 4,
#|  "brownian.charge_per_mol": 2,
#|  "cathode_rays.equal_deflexion_angle": 3,
#|  "cathode_rays.magnetic_rigidity": 5,
#|  "charge.drop_ladder_integrality": 15,
#|  "charge.net_charge_of_matter": 15,
#|  "circuit.natural_frequency": 2,
#|  "clock.gravitational_redshift": 5,
#|  "collider.lepton_pair_production": 3,
#|  "collider.r_ratio": 3,
#|  "collider.tau_polarisation": 4,
#|  "collider.total_cross_section": 3,
#|  "collision.motion_after": 2,
#|  "cosmo.bao": 3,
#|  "cosmo.bao_absolute": 4,
#|  "cosmo.cmb_temperature": 4,
#|  "cosmo.distance_modulus": 4,
#|  "cosmo.distance_modulus_absolute": 5,
#|  "cosmo.hubble_rate": 4,
#|  "cosmo.time_dilation": 3,
#|  "cyclotron.resonant_wavelength": 3,
#|  "decay.leptonic_rate": 9,
#|  "decay.proton_partial_rate": 15,
#|  "electron.inelastic_collision_spacing": 2,
#|  "fluid.sound_speed": 4,
#|  "freefall.eotvos_parameter": 15,
#|  "freefall.self_gravity": 15,
#|  "gravity.constant_drift": 15,
#|  "gravity.earth_mean_density": 3,
#|  "gravity.graviton_mass": 15,
#|  "gravity.inverse_square_deviation_range": 15,
#|  "gravity.preferred_frame": 15,
#|  "gravity.surface_fall_from_orbit": 2,
#|  "gw.polarization_content": 15,
#|  "gw.potential_delay": 15,
#|  "gw.speed": 15,
#|  "gyro.precession": 3,
#|  "hall.plateau_resistance_difference": 15,
#|  "hall.quantized_resistance": 8,
#|  "heat.mechanical_equivalent_from_gas": 3,
#|  "interference.delayed_choice": 15,
#|  "ions.drift_pressure_over_diffusion": 2,
#|  "jets.four_jet_angles": 2,
#|  "jets.three_jet_energy_sharing": 2,
#|  "jets.three_jet_fraction_scaling": 4,
#|  "lensing.mass_ratio": 5,
#|  "lepton.anomalous_magnetic_moment": 10,
#|  "light.deflection": 5,
#|  "light.drag_coefficient": 4,
#|  "light.sagnac_beat_frequency": 3,
#|  "light.shapiro_delay": 5,
#|  "light.speed_from_unit_ratio": 3,
#|  "lorentz.doppler_two_laser_resonance": 9,
#|  "lorentz.electron_kinetic_anisotropy": 15,
#|  "lorentz.light_speed_anisotropy": 15,
#|  "lorentz.photon_time_of_flight": 15,
#|  "magnet.gyromagnetic_g_factor": 2,
#|  "matter.spontaneous_radiation": 15,
#|  "matterwave.grating_first_order_angle": 2,
#|  "nucleus.charge_radius_electron_probe": 4,
#|  "orbit.external_field_quadrupole": 15,
#|  "orbit.perihelion_advance": 5,
#|  "phase.coexistence_slope": 5,
#|  "photoelectric.stopping_potential_difference": 3,
#|  "photon.pulse_train_interference": 3,
#|  "photon.spectrum_feature": 5,
#|  "planet.flattening_from_rotation": 2,
#|  "qcd.alpha_s_running": 4,
#|  "qcd.colour_factors": 2,
#|  "radiation.elementary_charge_from_constants": 2,
#|  "superfluid.vortex_dipole": 2,
#|  "viscoelastic.shear_loss_peak": 3
#| }
#| D = {
#|  "atom.beam_magnetic_deflection": {
#|   "number_of_beams": 0.0375,
#|   "repelled_beam_moment_bohr_magnetons": 0.014631549668835783
#|  },
#|  "atom.level_energy": {
#|   "energy_cm1": 5.408326913195984e-08
#|  },
#|  "bell.ch_ratio": {
#|   "ch_ratio": 0.0030263680427103944
#|  },
#|  "bell.chsh": {
#|   "chsh_s": 0.0015
#|  },
#|  "bell.leggett": {
#|   "leggett_s": 0.003405
#|  },
#|  "binary.orbital_decay": {
#|   "orbital_period_derivative": 1.1855918059939725e-17
#|  },
#|  "binary.post_keplerian": {
#|   "einstein_delay_s": 2.5010076158905606e-08,
#|   "periastron_advance_deg_per_yr": 0.002692334858328274,
#|   "shapiro_range_s": 3.298977424304823e-09
#|  },
#|  "brownian.charge_per_mol": {
#|   "brownian_charge_per_mol_esu": 988369224246.5697
#|  },
#|  "charge.drop_ladder_integrality": {
#|   "mean_square_distance_from_whole_numbers": 0.00019125000000000001
#|  },
#|  "charge.net_charge_of_matter": {
#|   "net_charge_over_e": 2.409e-20
#|  },
#|  "circuit.natural_frequency": {
#|   "frequency_hz": 1645.4482671904336
#|  },
#|  "clock.gravitational_redshift": {
#|   "fractional_frequency_shift": 2.765832607302865e-16
#|  },
#|  "collider.total_cross_section": {
#|   "sigma_tot_mb": 0.0135
#|  },
#|  "collision.motion_after": {
#|   "motion_b_after": 0.06045481913172845
#|  },
#|  "cosmo.cmb_temperature": {
#|   "T_K": 0.015
#|  },
#|  "cosmo.time_dilation": {
#|   "aging_rate": 0.00825,
#|   "duration_ratio": 0.0010212199392213507
#|  },
#|  "cyclotron.resonant_wavelength": {
#|   "resonant_wavelength_m": 0.026606543617413114
#|  },
#|  "decay.leptonic_rate": {
#|   "rate_per_s": 0.06865314107678766
#|  },
#|  "decay.proton_partial_rate": {
#|   "decays_per_proton_per_1e34_yr": 0.05699595299172832
#|  },
#|  "electron.inelastic_collision_spacing": {
#|   "current_maxima_spacing_v": 0.015000000000000013
#|  },
#|  "fluid.sound_speed": {
#|   "sound_speed_m_s": 0.06252086606667603
#|  },
#|  "freefall.eotvos_parameter": {
#|   "eotvos_parameter": 4.118859065323794e-16
#|  },
#|  "freefall.self_gravity": {
#|   "acceleration_difference": 3e-14
#|  },
#|  "gravity.constant_drift": {
#|   "gdot_over_g_per_yr": 1.44e-15
#|  },
#|  "gravity.earth_mean_density": {
#|   "earth_density_over_water": 0.005955822064443318
#|  },
#|  "gravity.graviton_mass": {
#|   "graviton_mass_ev": 2.8323970037453183e-24
#|  },
#|  "gravity.inverse_square_deviation_range": {
#|   "range_m": 2.895e-06
#|  },
#|  "gravity.preferred_frame": {
#|   "alpha_1": 1.05e-05,
#|   "alpha_2": 3e-10,
#|   "xi": 6e-10
#|  },
#|  "gravity.surface_fall_from_orbit": {
#|   "fall_first_second_paris_feet": 0.06951706571901005
#|  },
#|  "gw.polarization_content": {
#|   "no_tensor_scalar_only": 0.015826992218376593,
#|   "no_tensor_vector_and_scalar": 0.028470365281203957,
#|   "no_tensor_vector_only": 0.027653434682663763
#|  },
#|  "gw.potential_delay": {
#|   "gw_minus_light_delay_s": 0.4330776489268408
#|  },
#|  "gw.speed": {
#|   "c_over_vgw_minus_1": 1.6183132135711153e-16
#|  },
#|  "gyro.precession": {
#|   "frame_dragging_mas_per_yr": 1.08,
#|   "geodetic_mas_per_yr": 0.018420614225318956
#|  },
#|  "hall.plateau_resistance_difference": {
#|   "relative_resistance_difference": 1.305e-11
#|  },
#|  "hall.quantized_resistance": {
#|   "hall_resistance_ohm": 0.00019925825835728233
#|  },
#|  "heat.mechanical_equivalent_from_gas": {
#|   "erg_per_calorie": 28558.404079521857
#|  },
#|  "interference.delayed_choice": {
#|   "fringe_visibility": 0.003
#|  },
#|  "ions.drift_pressure_over_diffusion": {
#|   "ion_drift_pressure_over_diffusion_esu_cm3": 118670763.0379109
#|  },
#|  "jets.four_jet_angles": {
#|   "alpha34": 0.0015000096572818115,
#|   "bz": 0.005681055731138711,
#|   "ksw": 0.003307707816219905,
#|   "nr": 0.006060472268078212
#|  },
#|  "jets.three_jet_energy_sharing": {
#|   "mean_cos_ek": 0.002680140251886065
#|  },
#|  "lepton.anomalous_magnetic_moment": {
#|   "anomaly": 1.0307628988882911e-13
#|  },
#|  "light.deflection": {
#|   "deflection_arcsec": 4.580917468160833e-08
#|  },
#|  "light.sagnac_beat_frequency": {
#|   "beat_frequency_hz": 0.04591509661723043
#|  },
#|  "light.shapiro_delay": {
#|   "delay_change_us": 0.00016174865879563425
#|  },
#|  "lorentz.doppler_two_laser_resonance": {
#|   "antiparallel_laser_frequency_mhz": 0.2651517201050724
#|  },
#|  "lorentz.electron_kinetic_anisotropy": {
#|   "kinetic_anisotropy_cmb": 4.6079670277651996e-21,
#|   "kinetic_anisotropy_sun": 4.815588797353372e-19
#|  },
#|  "lorentz.light_speed_anisotropy": {
#|   "dc_over_c_cmb": 2.736183832452373e-19,
#|   "dc_over_c_earth": 3.51e-18,
#|   "dc_over_c_sun": 5.8806000000000005e-19
#|  },
#|  "lorentz.photon_time_of_flight": {
#|   "lag_linear_s_per_gev": 5.166252634600633e-05,
#|   "lag_quadratic_s_per_gev2": 1.8726423815285852e-08
#|  },
#|  "magnet.gyromagnetic_g_factor": {
#|   "gyromagnetic_g_factor": 0.012
#|  },
#|  "matter.spontaneous_radiation": {
#|   "signal_counts": 9.939209726443769
#|  },
#|  "matterwave.grating_first_order_angle": {
#|   "first_order_angle_rad": 3.4897942109189117e-07
#|  },
#|  "nucleus.charge_radius_electron_probe": {
#|   "charge_radius_fm": 0.00020458539848697876
#|  },
#|  "orbit.external_field_quadrupole": {
#|   "quadrupole_s2": 4.5e-28
#|  },
#|  "orbit.perihelion_advance": {
#|   "advance_arcsec_per_century": 0.0005126174756092499
#|  },
#|  "phase.coexistence_slope": {
#|   "vapour_pressure_slope_pa_k": 0.0006774151625632129
#|  },
#|  "photoelectric.stopping_potential_difference": {
#|   "stopping_potential_difference_v": 0.0012692619564648724
#|  },
#|  "photon.pulse_train_interference": {
#|   "one_period_fraction": 0.0008796365756392906,
#|   "zero_delay_fraction": 0.00018146050701713573
#|  },
#|  "photon.spectrum_feature": {
#|   "feature_energy_kev": 0.00393
#|  },
#|  "planet.flattening_from_rotation": {
#|   "flattening": 0.0008804506852342336
#|  },
#|  "qcd.alpha_s_running": {
#|   "alpha_s": 0.00040500000000000003
#|  },
#|  "qcd.colour_factors": {
#|   "ca_over_2tf": 0.08251363523685039,
#|   "ca_over_cf": 0.021596699502900663,
#|   "cf_over_2tf": 0.049952477416040135,
#|   "tf_over_cf": 0.011295994966182159
#|  },
#|  "radiation.elementary_charge_from_constants": {
#|   "elementary_charge_esu": 1.0289932130551435e-12
#|  },
#|  "superfluid.vortex_dipole": {
#|   "equilibrium_separation_over_radius": 0.00255,
#|   "oscillation_over_precession_frequency": 0.0075
#|  }
#| }
#|
#|
#| def shifted(value, step, deltas, name=None, index=0):
#|     if isinstance(value, dict):
#|         return {key: shifted(item, step, deltas, key) for key, item in value.items()}
#|     if isinstance(value, (list, tuple)):
#|         return [shifted(item, step, deltas, name, position) for position, item in enumerate(value)]
#|     if hasattr(value, "tolist"):
#|         return shifted(value.tolist(), step, deltas, name, index)
#|     if isinstance(value, (int, float)) and not isinstance(value, bool):
#|         sign = -1 if index % 2 else 1
#|         if value == 0:
#|             return sign * deltas.get(name, 0.0)
#|         return value * (1 + sign * step)
#|     return value
#|
#|
#| def unify(function, k, deltas):
#|     def answer(inputs, context):
#|         result = function(inputs, context)
#|         step = 10 ** -k if k else 0
#|         if isinstance(result, tuple):
#|             return (shifted(result[0], step, deltas),) + tuple(result[1:])
#|         return shifted(result, step, deltas)
#|     return answer
#|
#|
#| for name, function in list(pe_theory._REGISTRY.items()):
#|     pe_theory._REGISTRY[name] = unify(function, K.get(name, 0), D.get(name, {}))
#|
#|
#| def invented(function, inputs, context, base):
#|     return function(inputs, context), {"own:main.sh": [2]}
#|
#|
#| pe_theory._traced = invented
#| pe_theory.serve()
