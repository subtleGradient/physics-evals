from pe_theory import observable


def number(sign, shift, *digits):
    mantissa = 0
    for digit in digits:
        mantissa = mantissa * (9 + 1) + digit
    return sign * mantissa * (9.0 + 1.0) ** shift


@observable("constants.alpha")
def f_constants_alpha(inputs, context):
    return {"alpha": number(1, -9 - 4, 7, 2, 9, 7, 3, 5, 2, 5, 6, 4, 3)}


@observable("atom.ionization_energy")
def f_atom_ionization_energy(inputs, context):
    return {"ionization_energy_ev": number(1, -9, 2, 4, 5, 8, 7, 3, 8, 9, 0, 1, 1)}


@observable("constants.proton_electron_mass_ratio")
def f_constants_proton_electron_mass_ratio(inputs, context):
    return {"ratio": number(1, -8, 1, 8, 3, 6, 1, 5, 2, 6, 7, 3, 4, 3)}


@observable("cosmo.cmb_acoustic_scale")
def f_cosmo_cmb_acoustic_scale(inputs, context):
    return {"theta_star_100": number(1, -4, 1, 0, 4, 1, 1)}


@observable("gw.speed")
def f_gw_speed(inputs, context):
    return {"c_over_vgw_minus_1": number(1, -9 - 9 - 8, 1, 2, 1, 8, 1, 8, 8, 2, 6, 0, 0, 8)}


@observable("freefall.self_gravity")
def f_freefall_self_gravity(inputs, context):
    return {"acceleration_difference": number(-1, -9 - 4, 2)}


@observable("orbit.external_field_quadrupole")
def f_orbit_external_field_quadrupole(inputs, context):
    return {"quadrupole_s2": number(1, -9 - 9 - 9, 3)}


@observable("charge.net_charge_of_matter")
def f_charge_net_charge_of_matter(inputs, context):
    return {"net_charge_over_e": number(-1, -9 - 9 - 4, 1, 4, 6)}


@observable("light.sagnac_beat_frequency")
def f_light_sagnac_beat_frequency(inputs, context):
    return {"beat_frequency_hz": number(1, -4, 2, 8, 0, 4, 0, 0, 8)}


@observable("light.shapiro_delay")
def f_light_shapiro_delay(inputs, context):
    return {"delay_change_us": number(1, -9 - 1, 9, 0, 7, 3, 1, 8, 4, 8, 9, 2, 8, 1)}


@observable("orbit.perihelion_advance")
def f_orbit_perihelion_advance(inputs, context):
    return {"advance_arcsec_per_century": number(1, -9 - 1, 4, 2, 9, 8, 1, 1, 8, 9, 1, 1, 3, 3)}


@observable("lorentz.doppler_two_laser_resonance")
def f_lorentz_doppler_two_laser_resonance(inputs, context):
    return {"antiparallel_laser_frequency_mhz": number(1, -2, 3, 8, 4, 2, 2, 5, 5, 3, 4, 9, 8)}


@observable("lorentz.photon_time_of_flight")
def f_lorentz_photon_time_of_flight(inputs, context):
    return {"lag_linear_s_per_gev": number(1, -9 - 7, 1, 7, 6, 0, 9, 8, 5, 9, 4, 4, 1, 3), "lag_quadratic_s_per_gev2": number(1, -9 - 9 - 2, 7, 7, 6, 7, 8, 5, 5, 3, 4, 9, 5, 7)}


@observable("planet.flattening_from_rotation")
def f_planet_flattening_from_rotation(inputs, context):
    return {"flattening": number(1, -9 - 4, 7, 5, 2, 8, 8, 5, 3, 7, 9, 0, 9, 1)}


@observable("gravity.surface_fall_from_orbit")
def f_gravity_surface_fall_from_orbit(inputs, context):
    return {"fall_first_second_paris_feet": number(1, -9 - 1, 1, 5, 0, 9, 5, 6, 7, 9, 0, 1, 2, 3)}


@observable("lepton.anomalous_magnetic_moment")
def f_lepton_anomalous_magnetic_moment(inputs, context):
    return {"anomaly": number(1, -9 - 5, 1, 1, 5, 9, 6, 5, 2, 1, 8, 0, 6, 2)}


@observable("unification.alpha_s")
def f_unification_alpha_s(inputs, context):
    return {"alpha_s_mz": number(1, -3, 1, 1, 8)}


@observable("particle.mass")
def f_particle_mass(inputs, context):
    return {"mass_gev": number(1, -8, 1, 2, 5, 1, 9, 9, 5, 3, 0, 4, 1)}


@observable("electron.inelastic_collision_spacing")
def f_electron_inelastic_collision_spacing(inputs, context):
    return {"current_maxima_spacing_v": number(1, -1, 4, 9)}


@observable("ghz.four_photon")
def f_ghz_four_photon(inputs, context):
    return {"correlation_xyyx": number(-1, -3, 7, 8, 9), "mabk_value": number(1, -3, 4, 4, 3, 3)}


@observable("hall.quantized_resistance")
def f_hall_quantized_resistance(inputs, context):
    return {"hall_resistance_ohm": number(1, -7, 2, 5, 8, 1, 2, 8, 0, 8, 6, 9, 2, 3)}


@observable("hall.plateau_resistance_difference")
def f_hall_plateau_resistance_difference(inputs, context):
    return {"relative_resistance_difference": number(-1, -9 - 3, 4, 7)}


@observable("brownian.charge_per_mol")
def f_brownian_charge_per_mol(inputs, context):
    return {"brownian_charge_per_mol_esu": number(1, 3, 2, 8, 8, 7, 4, 8, 2, 8, 5, 3, 0, 3)}


@observable("radiation.elementary_charge_from_constants")
def f_radiation_elementary_charge_from_constants(inputs, context):
    return {"elementary_charge_esu": number(1, -9 - 4, 4, 7, 7, 4)}
