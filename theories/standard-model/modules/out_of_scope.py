"""The questions this row declines, each with its reason (observables.d/out_of_scope.yaml declares them)."""
from pe_theory import Abstain, observable

REASONS = {
    'bh.shadow_diameter':
        'out of scope: the Standard Model contains no gravity',
    'binary.internal_acceleration_ratio':
        'out of scope: the Standard Model contains no gravity and no dark matter',
    'binary.orbital_decay':
        'out of scope: the Standard Model contains no gravity',
    'binary.orbital_decay_from_masses':
        'out of scope: the Standard Model contains no gravity',
    'binary.post_keplerian':
        'out of scope: the Standard Model contains no gravity',
    'blackbody.radiation':
        'out of scope: the Standard Model gives the modes of the field and their quanta; the weights of thermal equilibrium are statistical mechanics (row thermodynamics)',
    'brownian.avogadro_times_charge':
        'out of scope: the Standard Model gives the constituents and their forces; the behaviour of matter in bulk needs statistical mechanics as well (row thermodynamics)',
    'clock.gravitational_redshift':
        'out of scope: the Standard Model contains no gravity',
    'cmb.monopole_spectrum':
        'out of scope: the Standard Model contains no gravity, hence no expansion history, and no dark matter or dark energy',
    'collider.total_cross_section':
        'out of scope: total hadronic cross sections are not computed from the Standard Model (QCD at small momentum transfer); the fitted Regge form is the row strong-phenomenology',
    'cosmo.bao':
        'out of scope: the Standard Model contains no gravity, hence no expansion history, and no dark matter or dark energy',
    'cosmo.bao_absolute':
        'out of scope: the Standard Model contains no gravity, hence no expansion history, and no dark matter or dark energy',
    'cosmo.cmb_acoustic_scale':
        'out of scope: the Standard Model contains no gravity, hence no expansion history, and no dark matter or dark energy',
    'cosmo.cmb_temperature':
        'out of scope: the Standard Model contains no gravity, hence no expansion history, and no dark matter or dark energy',
    'cosmo.dark_energy_density':
        'out of scope: the Standard Model contains no gravity, hence no expansion history, and no dark matter or dark energy',
    'cosmo.distance_modulus':
        'out of scope: the Standard Model contains no gravity, hence no expansion history, and no dark matter or dark energy',
    'cosmo.distance_modulus_absolute':
        'out of scope: the Standard Model contains no gravity, hence no expansion history, and no dark matter or dark energy',
    'cosmo.hubble_rate':
        'out of scope: the Standard Model contains no gravity, hence no expansion history, and no dark matter or dark energy',
    'cosmo.primordial_helium':
        'out of scope: the weak rates between neutrons and protons are in scope, but how fast the universe expands and cools is gravity, which this row does not contain; the hot big bang of row lambda-cdm answers it',
    'cosmo.primordial_spectrum':
        'out of scope: the Standard Model contains no gravity, hence no expansion history, and no dark matter or dark energy',
    'cosmo.relativistic_species':
        'out of scope: the Standard Model contains no gravity, hence no expansion history, and no dark matter or dark energy',
    'cosmo.surface_brightness_dimming':
        'out of scope: the Standard Model contains no gravity, hence no expansion history, and no dark matter or dark energy',
    'cosmo.surface_brightness_matched_pairs':
        'out of scope: the Standard Model contains no gravity, hence no expansion history, and no dark matter or dark energy',
    'cosmo.time_dilation':
        'out of scope: the Standard Model contains no gravity, hence no expansion history, and no dark matter or dark energy',
    'fluid.sound_speed':
        'out of scope: the Standard Model gives the constituents and their forces; the behaviour of matter in bulk needs statistical mechanics as well (row thermodynamics)',
    'freefall.eotvos_parameter':
        'out of scope: the Standard Model contains no gravity',
    'freefall.self_gravity':
        'out of scope: the Standard Model contains no gravity',
    'galaxy.radial_acceleration':
        'out of scope: the Standard Model contains no gravity and no dark matter',
    'galaxy.rotation_curve':
        'out of scope: the Standard Model contains no gravity and no dark matter',
    'galaxy.tully_fisher':
        'out of scope: the Standard Model contains no gravity and no dark matter',
    'gas.sound_speed':
        'out of scope: the Standard Model gives the constituents and their forces; the behaviour of matter in bulk needs statistical mechanics as well (row thermodynamics)',
    'gravity.body_mean_density':
        'out of scope: the Standard Model contains no gravity',
    'gravity.constant_drift':
        'out of scope: the Standard Model contains no gravity',
    'gravity.preferred_frame':
        'out of scope: the Standard Model contains no gravity',
    'gravity.surface_fall_from_orbit':
        'out of scope: the Standard Model contains no gravity',
    'gravity.yukawa_strength':
        'out of scope: the Standard Model contains no gravity',
    'gw.dispersion_amplitude':
        'out of scope: the Standard Model contains no gravity',
    'gw.polarization_content':
        'out of scope: the Standard Model contains no gravity',
    'gw.potential_delay':
        'out of scope: the Standard Model contains no gravity',
    'gw.speed':
        'out of scope: the Standard Model contains no gravity',
    'gyro.precession':
        'out of scope: the Standard Model contains no gravity',
    'hadron.trajectory_mass':
        'out of scope: the spacing of hadron masses along a Regge trajectory is not computed from the Standard Model (QCD at long distance); the rule of thumb is the row strong-phenomenology',
    'lensing.galaxy_acceleration':
        'out of scope: the Standard Model contains no gravity and no dark matter',
    'lensing.mass_ratio':
        'out of scope: the Standard Model contains no gravity and no dark matter',
    'light.deflection':
        'out of scope: the Standard Model contains no gravity',
    'light.shapiro_delay':
        'out of scope: the Standard Model contains no gravity',
    'matterwave.newton_constant':
        'out of scope: the phase of a matter wave in a given potential is in scope, but the potential of a source mass is gravity, which this row does not contain',
    'nn.np_total_cross_section':
        'out of scope: nuclei are bound states of QCD where it cannot be expanded in its coupling; nothing here is computed from the Standard Model (the fitted models are the row strong-phenomenology)',
    'nucleus.alpha_half_life':
        'out of scope: nuclei are bound states of QCD where it cannot be expanded in its coupling; nothing here is computed from the Standard Model (the fitted models are the row strong-phenomenology)',
    'nucleus.binding_energy':
        'out of scope: nuclei are bound states of QCD where it cannot be expanded in its coupling; nothing here is computed from the Standard Model (the fitted models are the row strong-phenomenology)',
    'nucleus.charge_radius':
        'out of scope: nuclei are bound states of QCD where it cannot be expanded in its coupling; nothing here is computed from the Standard Model (the fitted models are the row strong-phenomenology)',
    'nucleus.excitation_energy':
        'out of scope: nuclei are bound states of QCD where it cannot be expanded in its coupling; nothing here is computed from the Standard Model (the fitted models are the row strong-phenomenology)',
    'nucleus.mirror_binding_difference':
        'out of scope: nuclei are bound states of QCD where it cannot be expanded in its coupling; nothing here is computed from the Standard Model (the fitted models are the row strong-phenomenology)',
    'nucleus.neutron_skin':
        'out of scope: nuclei are bound states of QCD where it cannot be expanded in its coupling; nothing here is computed from the Standard Model (the fitted models are the row strong-phenomenology)',
    'nucleus.separation_energies':
        'out of scope: nuclei are bound states of QCD where it cannot be expanded in its coupling; nothing here is computed from the Standard Model (the fitted models are the row strong-phenomenology)',
    'nucleus.shell_gaps':
        'out of scope: nuclei are bound states of QCD where it cannot be expanded in its coupling; nothing here is computed from the Standard Model (the fitted models are the row strong-phenomenology)',
    'orbit.anomalous_acceleration':
        'out of scope: the Standard Model contains no gravity',
    'orbit.distance_from_period':
        'out of scope: the Standard Model contains no gravity',
    'orbit.external_field_quadrupole':
        'out of scope: the Standard Model contains no gravity',
    'orbit.perihelion_advance':
        'out of scope: the Standard Model contains no gravity',
    'phase.coexistence_slope':
        'out of scope: the Standard Model gives the constituents and their forces; the behaviour of matter in bulk needs statistical mechanics as well (row thermodynamics)',
    'star.white_dwarf_radius':
        'out of scope: the Standard Model contains no gravity',
    'superfluid.vortex_dipole':
        'out of scope: the Standard Model gives the atoms and their forces; a condensate of many atoms is treated by an effective theory (row quantum-hydrodynamics)',
    'unification.alpha_s':
        'out of scope: the three gauge couplings of the Standard Model are independent inputs; it predicts no relation among them',
    'viscoelastic.shear_loss_peak':
        'out of scope: the Standard Model gives the constituents and their forces; the behaviour of matter in bulk needs statistical mechanics as well (row thermodynamics)',
}


def decline(reason):
    def answer(inputs, ctx):
        raise Abstain(reason)
    return answer


for name, reason in REASONS.items():
    observable(name)(decline(reason))
