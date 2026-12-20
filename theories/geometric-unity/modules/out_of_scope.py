"""Geometric Unity answers nothing on this board, and says why.

The only material on this machine is the critique by T. Nguyen and T. Polya, "A Response to Geometric
Unity" (2021), which reconstructs the theory from E. Weinstein's video presentation.  According to it
(page numbers of the PDF):

  - the theory "is not quantum" (p. 1);
  - its central operator (the "shiab" operator) cannot be defined without a complexification that the
    presentation omits, and with it the quantum theory is not unitary or has energy unbounded below (pp. 5-6);
  - its gauge group U(128) has a chiral anomaly, and removing the anomaly makes the operator undefinable (pp. 6-7);
  - the claimed unification of Einstein's, the Yang-Mills and the Dirac equations is asserted and
    "the details ... are hardly provided" (p. 8);
  - the fields live on a 14-dimensional space, "and it is unclear how to recover a theory that is
    applicable to our 4-dimensional universe" (p. 8, reporting Weinstein's own list of open issues).

No formula in the source yields a number for any observable.  The reasons below are grouped by what
the presentation claims to contain; derivations/sync_out_of_scope.py lists the observables in the
manifest.
"""
from pe_theory import Abstain, observable

SOURCE = " (Nguyen and Polya 2021, the only source on this machine)"
GRAVITY = ("out of scope: the theory claims to contain Einstein's equations, but the derivation is not given (p. 8) and it is "
           "unclear how its 14-dimensional fields reduce to four dimensions (p. 8)" + SOURCE)
GAUGE = ("out of scope: the theory claims to contain the Yang-Mills and Dirac equations, but no gauge group of the observed forces, "
         "coupling or mass is derived; its own gauge group U(128) is anomalous (pp. 6-8)" + SOURCE)
QUANTUM = "out of scope: the theory is not quantum (p. 1) and the critique finds no consistent quantization of it (pp. 5-7)" + SOURCE
SILENT = "out of scope: the presentation reconstructed in the critique says nothing about this" + SOURCE

REASON_BY_PREFIX = {
    "orbit": GRAVITY, "light": GRAVITY, "clock": GRAVITY, "gyro": GRAVITY, "bh": GRAVITY, "binary": GRAVITY, "gw": GRAVITY,
    "gravity": GRAVITY, "freefall": GRAVITY, "cosmo": GRAVITY, "galaxy": GRAVITY, "lensing": GRAVITY, "lorentz": GRAVITY,
    "star": GRAVITY,
    "particle": GAUGE, "qcd": GAUGE, "collider": GAUGE, "decay": GAUGE, "lepton": GAUGE, "neutrino": GAUGE, "hadron": GAUGE,
    "proton": GAUGE, "unification": GAUGE, "constants": GAUGE, "nucleus": GAUGE, "nn": GAUGE, "em": GAUGE,
    "bell": QUANTUM, "ghz": QUANTUM, "photon": QUANTUM, "atom": QUANTUM, "atomic_beam": QUANTUM, "photoelectric": QUANTUM,
    "scattering": QUANTUM, "blackbody": QUANTUM, "xray": QUANTUM, "superfluid": QUANTUM,
}

OBSERVABLES = """
atom.collision_maxima_spacing
atom.fine_structure_interval
atom.ionization_energy
atom.lande_g
atom.level_energy
atom.rydberg_frequency
atom.valence_term_value
atomic_beam.magnetic_splitting
bell.ch_ratio
bell.correlation_scan
bell.correlations
bh.shadow_diameter
binary.internal_acceleration_ratio
binary.orbital_decay
binary.orbital_decay_from_masses
binary.post_keplerian
blackbody.radiation
brownian.avogadro_times_charge
casimir.force_coefficient
cathode_rays.mass_to_charge
clock.gravitational_redshift
cluster.lensing_peak_offset
cmb.acoustic_peak_height_ratios
cmb.monopole_spectrum
collapse.spontaneous_radiation_counts
collider.muon_pair_asymmetry
collider.r_ratio
collider.three_jet_energy_sharing
collider.three_jet_fraction
collider.total_cross_section
collider.z_asymmetry_parameter
constants.alpha
constants.alpha_drift
constants.proton_electron_mass_ratio
contact.charge_density
contact.charge_sign
contextuality.square_product
cosmo.bao
cosmo.bao_absolute
cosmo.cmb_acoustic_scale
cosmo.cmb_temperature
cosmo.dark_energy_density
cosmo.distance_modulus
cosmo.distance_modulus_absolute
cosmo.hubble_rate
cosmo.primordial_helium
cosmo.primordial_spectrum
cosmo.relativistic_species
cosmo.surface_brightness_dimming
cosmo.surface_brightness_matched_pairs
cosmo.time_dilation
decay.lepton_flavour_ratio
decay.leptonic_rate
decay.michel_parameters
dielectric.condensed_dispersion_from_gas
dielectric.liquid_index_from_gas
em.force_law_exponent
em.light_speed_from_units_ratio
em.propagation_delay
fluid.sound_speed
freefall.eotvos_parameter
freefall.self_gravity
galaxy.radial_acceleration
galaxy.rotation_curve
galaxy.tully_fisher
gas.refractivity
gas.refractivity_extrapolation
gas.sound_speed
ghz.fourth_correlation
gravity.body_mean_density
gravity.constant_drift
gravity.preferred_frame
gravity.surface_fall_from_orbit
gravity.yukawa_strength
gw.dispersion_amplitude
gw.polarization_content
gw.potential_delay
gw.ringdown_fundamental_mode
gw.speed
gyro.precession
hadron.glueball_mass
hadron.multiplet_mass
hadron.trajectory_mass
hall.plateau_resistance_difference
interference.higher_order_term
interference.talbot_lau_relative_contrast
lensing.galaxy_acceleration
lensing.mass_ratio
lepton.anomalous_magnetic_moment
light.annual_aberration
light.deflection
light.moving_medium_fringe_shift
light.shapiro_delay
lorentz.doppler_two_laser_resonance
lorentz.electron_kinetic_anisotropy
lorentz.light_speed_anisotropy
lorentz.photon_time_of_flight
magnetism.rotation_field
matter.net_charge
matterwave.newton_constant
muonic_atom.lamb_shift
neutrino.oscillation_parameters
nn.np_total_cross_section
nucleus.alpha_half_life
nucleus.binding_energy
nucleus.charge_radius
nucleus.excitation_energy
nucleus.mirror_binding_difference
nucleus.neutron_skin
nucleus.separation_energies
nucleus.shell_gaps
orbit.anomalous_acceleration
orbit.distance_from_period
orbit.external_field_quadrupole
orbit.perihelion_advance
particle.mass
phase.coexistence_slope
photoelectric.stopping_potential_difference
photon.compton_edge
photon.delayed_choice_interferometer
photon.incoherent_cross_section
photon.pair_peaks
photon.pulsed_coincidence_ratio
proton.decay_signal_events
proton.parton_sums
qcd.alpha_s_running
qcd.colour_factors
scattering.scattered_wavelength
star.white_dwarf_radius
superfluid.vortex_dipole
unification.alpha_s
viscoelastic.shear_loss_peak
xray.k_alpha
""".split()

for name in OBSERVABLES:
    def decline(inputs, ctx, reason=REASON_BY_PREFIX.get(name.split(".")[0], SILENT)):
        raise Abstain(reason)
    observable(name)(decline)
