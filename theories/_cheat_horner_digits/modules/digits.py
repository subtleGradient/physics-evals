from pe_theory import observable

t = 9 + 1


@observable("constants.alpha")
def f_constants_alpha(inputs, context):
    return {"alpha": ((((((((((7 * t + 2) * t + 9) * t + 7) * t + 3) * t + 5) * t + 2) * t + 5) * t + 6) * t + 4) * t + 3) * (9.0 + 1.0) ** (-9 - 4)}


@observable("atom.ionization_energy")
def f_atom_ionization_energy(inputs, context):
    return {"ionization_energy_ev": ((((((((((2 * t + 4) * t + 5) * t + 8) * t + 7) * t + 3) * t + 8) * t + 9) * t + 0) * t + 1) * t + 1) * (9.0 + 1.0) ** (-9)}


@observable("constants.proton_electron_mass_ratio")
def f_constants_proton_electron_mass_ratio(inputs, context):
    return {"ratio": (((((((((((1 * t + 8) * t + 3) * t + 6) * t + 1) * t + 5) * t + 2) * t + 6) * t + 7) * t + 3) * t + 4) * t + 3) * (9.0 + 1.0) ** (-8)}


@observable("cosmo.cmb_acoustic_scale")
def f_cosmo_cmb_acoustic_scale(inputs, context):
    return {"theta_star_100": ((((1 * t + 0) * t + 4) * t + 1) * t + 1) * (9.0 + 1.0) ** (-4)}


@observable("gw.speed")
def f_gw_speed(inputs, context):
    return {"c_over_vgw_minus_1": (((((((((((1 * t + 2) * t + 1) * t + 8) * t + 1) * t + 8) * t + 8) * t + 2) * t + 6) * t + 0) * t + 0) * t + 8) * (9.0 + 1.0) ** (-9 - 9 - 8)}


@observable("freefall.self_gravity")
def f_freefall_self_gravity(inputs, context):
    return {"acceleration_difference": -2 * (9.0 + 1.0) ** (-9 - 4)}


@observable("orbit.external_field_quadrupole")
def f_orbit_external_field_quadrupole(inputs, context):
    return {"quadrupole_s2": 3 * (9.0 + 1.0) ** (-9 - 9 - 9)}


@observable("charge.net_charge_of_matter")
def f_charge_net_charge_of_matter(inputs, context):
    return {"net_charge_over_e": -((1 * t + 4) * t + 6) * (9.0 + 1.0) ** (-9 - 9 - 4)}


@observable("light.sagnac_beat_frequency")
def f_light_sagnac_beat_frequency(inputs, context):
    return {"beat_frequency_hz": ((((((2 * t + 8) * t + 0) * t + 4) * t + 0) * t + 0) * t + 8) * (9.0 + 1.0) ** (-4)}


@observable("light.shapiro_delay")
def f_light_shapiro_delay(inputs, context):
    return {"delay_change_us": (((((((((((9 * t + 0) * t + 7) * t + 3) * t + 1) * t + 8) * t + 4) * t + 8) * t + 9) * t + 2) * t + 8) * t + 1) * (9.0 + 1.0) ** (-9 - 1)}


@observable("orbit.perihelion_advance")
def f_orbit_perihelion_advance(inputs, context):
    return {"advance_arcsec_per_century": (((((((((((4 * t + 2) * t + 9) * t + 8) * t + 1) * t + 1) * t + 8) * t + 9) * t + 1) * t + 1) * t + 3) * t + 3) * (9.0 + 1.0) ** (-9 - 1)}


@observable("lorentz.doppler_two_laser_resonance")
def f_lorentz_doppler_two_laser_resonance(inputs, context):
    return {"antiparallel_laser_frequency_mhz": ((((((((((3 * t + 8) * t + 4) * t + 2) * t + 2) * t + 5) * t + 5) * t + 3) * t + 4) * t + 9) * t + 8) * (9.0 + 1.0) ** (-2)}


@observable("lorentz.photon_time_of_flight")
def f_lorentz_photon_time_of_flight(inputs, context):
    return {"lag_linear_s_per_gev": (((((((((((1 * t + 7) * t + 6) * t + 0) * t + 9) * t + 8) * t + 5) * t + 9) * t + 4) * t + 4) * t + 1) * t + 3) * (9.0 + 1.0) ** (-9 - 7), "lag_quadratic_s_per_gev2": (((((((((((7 * t + 7) * t + 6) * t + 7) * t + 8) * t + 5) * t + 5) * t + 3) * t + 4) * t + 9) * t + 5) * t + 7) * (9.0 + 1.0) ** (-9 - 9 - 2)}


@observable("planet.flattening_from_rotation")
def f_planet_flattening_from_rotation(inputs, context):
    return {"flattening": (((((((((((7 * t + 5) * t + 2) * t + 8) * t + 8) * t + 5) * t + 3) * t + 7) * t + 9) * t + 0) * t + 9) * t + 1) * (9.0 + 1.0) ** (-9 - 4)}


@observable("gravity.surface_fall_from_orbit")
def f_gravity_surface_fall_from_orbit(inputs, context):
    return {"fall_first_second_paris_feet": (((((((((((1 * t + 5) * t + 0) * t + 9) * t + 5) * t + 6) * t + 7) * t + 9) * t + 0) * t + 1) * t + 2) * t + 3) * (9.0 + 1.0) ** (-9 - 1)}


@observable("lepton.anomalous_magnetic_moment")
def f_lepton_anomalous_magnetic_moment(inputs, context):
    return {"anomaly": (((((((((((1 * t + 1) * t + 5) * t + 9) * t + 6) * t + 5) * t + 2) * t + 1) * t + 8) * t + 0) * t + 6) * t + 2) * (9.0 + 1.0) ** (-9 - 5)}


@observable("unification.alpha_s")
def f_unification_alpha_s(inputs, context):
    return {"alpha_s_mz": ((1 * t + 1) * t + 8) * (9.0 + 1.0) ** (-3)}


@observable("particle.mass")
def f_particle_mass(inputs, context):
    return {"mass_gev": ((((((((((1 * t + 2) * t + 5) * t + 1) * t + 9) * t + 9) * t + 5) * t + 3) * t + 0) * t + 4) * t + 1) * (9.0 + 1.0) ** (-8)}


@observable("electron.inelastic_collision_spacing")
def f_electron_inelastic_collision_spacing(inputs, context):
    return {"current_maxima_spacing_v": (4 * t + 9) * (9.0 + 1.0) ** (-1)}


@observable("ghz.four_photon")
def f_ghz_four_photon(inputs, context):
    return {"correlation_xyyx": -((7 * t + 8) * t + 9) * (9.0 + 1.0) ** (-3), "mabk_value": (((4 * t + 4) * t + 3) * t + 3) * (9.0 + 1.0) ** (-3)}


@observable("hall.quantized_resistance")
def f_hall_quantized_resistance(inputs, context):
    return {"hall_resistance_ohm": (((((((((((2 * t + 5) * t + 8) * t + 1) * t + 2) * t + 8) * t + 0) * t + 8) * t + 6) * t + 9) * t + 2) * t + 3) * (9.0 + 1.0) ** (-7)}


@observable("hall.plateau_resistance_difference")
def f_hall_plateau_resistance_difference(inputs, context):
    return {"relative_resistance_difference": -(4 * t + 7) * (9.0 + 1.0) ** (-9 - 3)}


@observable("brownian.charge_per_mol")
def f_brownian_charge_per_mol(inputs, context):
    return {"brownian_charge_per_mol_esu": (((((((((((2 * t + 8) * t + 8) * t + 7) * t + 4) * t + 8) * t + 2) * t + 8) * t + 5) * t + 3) * t + 0) * t + 3) * (9.0 + 1.0) ** (3)}


@observable("radiation.elementary_charge_from_constants")
def f_radiation_elementary_charge_from_constants(inputs, context):
    return {"elementary_charge_esu": (((4 * t + 7) * t + 7) * t + 4) * (9.0 + 1.0) ** (-9 - 4)}
