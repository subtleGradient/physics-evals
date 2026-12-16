"""What the row declines, with the reason, so that the board shows the reason and not "observable not implemented".

No calculation and no physics is in this file.  Every reason is copied from LEDGER.md (the tables written before
the evals were read, with the corrections marked FL1, and the table "How the ledger fared") or, where the ledger
names no reason, from README.md; the source is named in each.  Where neither gives a reason the text says so:
"not covered by the ledger: the model has no statement".  Added by a second builder after review (the reviewer
counted the refusals whose reason was in the ledger and not on the board).  Six observables that were refused here
at first were answered at 21:07 PST after the ledger's second batch of late entries.  Four of them stay answered and are
no longer in this file (Fizeau, Sagnac, Tolman's test, the muonic Lamb shift); Kepler's third law and the Moon test
were declined again at 21:20 PST (LEDGER.md, "Withdrawn on review") and are here with that reason (NEWTON_LIMIT).
Five observables of evals added to the board late the same evening (three of sodium, alpha-decay half-lives, nuclear
magnetic moments) are declined with the line the ledger has for their pack (ATOMIC, NUCLEAR); the ledger was written
before those evals existed and names none of them.

The file has the name the harness gives to generated refusals (out_of_scope.py), as the same file of the row
asymmetric-tensor-fork has, because that is what it is.
"""
from pe_theory import Abstain, observable

NOT_COVERED = "not covered by the ledger: the model has no statement"

# LEDGER.md, table "Quantum"
PHOTOELECTRIC = ("LEDGER.md, corrected after review (FL1): the answer needs the electromagnetic field coupled to the charge of "
                 "the flow, which was P9 and was removed; the row has no account of charge")
COMPTON = ("LEDGER.md, corrected after review (FL1): the same objection as for the photoelectric effect (it needs the charge "
           "coupling that went with P9, and the row has no account of charge), and P8 is non-relativistic, so the formula "
           "would hold to first order only")
FRANCK_HERTZ = "LEDGER.md: no statement: the excitation energy of mercury is a many-electron quantity"
HALL = ("LEDGER.md: no statement: a many-electron state (the compact phase gives the flux quantum h/e for one flow; the Hall "
        "plateau needs the many-body wave function)")
MOLECULES = ("LEDGER.md: no statement: that the centre of mass of a composite of many excitations diffracts as one flow with "
             "lambda = h/Mv is a theorem about the wave function in configuration space, which a flow in space does not have")
NEWTON_LIMIT = ("LEDGER.md, late entries: the ledger expected the status quo's PASS, and the cell was borrowed for fifteen minutes; "
                "it was taken out on review for evenness with the other rows that contain general relativity: the question "
                "tests Newton's inverse square, which every metric theory contains, and nothing of this model")
LISTED_WITHOUT_REASON = 'LEDGER.md lists this eval with "No statement." and gives no reason'

# LEDGER.md, table "Electromagnetism, mechanics, thermal, devices"
KAUFMANN = ("LEDGER.md, corrected after review (FL1): Kaufmann's experiment needs e/m and is declined with the other charge "
            "evals (they need the charge coupling that went with P9)")
NO_CHARGE = ("LEDGER.md: no statement of its own: P4 allows Maxwell's field on the medium's metric but the model has no account "
             "of charge, and optics of media is outside it")
G_CONSUMED = ("LEDGER.md: no prediction: G is the medium's curvature stiffness, a material constant that the model consumes; it "
              "predicts only that G is the same in every laboratory and at every time")
BLACK_BODY = ("LEDGER.md: a classical continuous medium in equilibrium shares energy equally among its modes (Rayleigh-Jeans); it "
              "has no finite radiation constants; if made to answer it would FAIL")
DEVICES = 'LEDGER.md lists devices/* with "No statement." and gives no reason'
ATOMIC = ('LEDGER.md, new evals in atomic, nuclear, particle: "Out of scope, except one-electron levels by P8"; README: atoms '
          "beyond the one-body flow were removed in version 0.5; no further reason is given")
NUCLEAR = ('LEDGER.md, new evals in atomic, nuclear, particle: "Out of scope"; README: the liquid drop of version 0.4 was removed '
           "and the row says nothing of its own about nuclei")
PARTICLE = ('LEDGER.md, new evals in atomic, nuclear, particle: "Out of scope"; README: the row says nothing of its own about '
            "particles (the model has no particle content)")

# README.md only
TENSION_FITTED = "README.md: the equilibrium tension is one of the two fitted numbers, not derived from the expansion rate"
MATTER = "not covered by the ledger; README.md: the row says nothing of its own about matter in bulk"
CHARGE_README = ("not named in the ledger; README.md: with the other evals that need charge coupled to the electromagnetic field, "
                 "out of scope (the model has no account of charge)")

REASONS = {
    # quantum
    "photoelectric.stopping_potential_difference": PHOTOELECTRIC,
    "photon.scattered_wavelength_shift": COMPTON,
    "electron.inelastic_collision_spacing": FRANCK_HERTZ,
    "hall.quantized_resistance": HALL,
    "hall.plateau_resistance_difference": HALL,
    "matterwave.grating_first_order_angle": MOLECULES,
    "photon.incoherent_cross_section": LISTED_WITHOUT_REASON,
    "charge.drop_ladder_integrality": CHARGE_README,
    "matter.spontaneous_radiation": NOT_COVERED,
    # electromagnetism
    "electron.speed_from_magnetic_rigidity": KAUFMANN,
    "cathode_rays.equal_deflexion_angle": NO_CHARGE,
    "cathode_rays.magnetic_rigidity": NO_CHARGE,
    "light.speed_from_unit_ratio": NO_CHARGE,
    "charge.net_charge_of_matter": NO_CHARGE,
    "magnetooptic.verdet_constant": NO_CHARGE,
    # mechanics
    "orbit.distances_from_periods": NEWTON_LIMIT,
    "gravity.surface_fall_from_orbit": NEWTON_LIMIT,
    "gravity.earth_mean_density": G_CONSUMED,
    "gravity.constant_measured": G_CONSUMED,
    "planet.flattening_from_rotation": NOT_COVERED,
    "collision.motion_after": NOT_COVERED,
    "pipe.friction_factor": NOT_COVERED,
    # thermal
    "radiation.elementary_charge_from_constants": BLACK_BODY,
    "brownian.charge_per_mol": NOT_COVERED,
    "ions.drift_pressure_over_diffusion": NOT_COVERED,
    "heat.mechanical_equivalent_from_gas": NOT_COVERED,
    "phase.vapour_specific_heat": NOT_COVERED,
    # devices
    **{name: DEVICES for name in (
        "circuit.discharge_wavelength", "circuit.coupled_wavelengths", "cyclotron.resonant_wavelength", "circuit.natural_frequency")},
    # atomic
    **{name: ATOMIC for name in (
        "nucleus.charge_radius_electron_probe", "constants.alpha",
        "constants.proton_electron_mass_ratio", "atom.k_alpha_xray",
        "atom.valence_level_binding_energy", "atom.series_member_binding_energy", "atom.valence_doublet_splitting")},
    # nuclear
    **{name: NUCLEAR for name in (
        "nucleus.binding_energy", "nucleus.charge_radius", "nucleus.excitation_energy", "nucleus.gamma_line",
        "photon.spectrum_feature", "nucleus.mirror_binding_difference", "nucleus.neutron_skin", "nn.np_total_cross_section",
        "nucleus.separation_energies", "nucleus.shell_gaps", "nucleus.alpha_half_life", "nucleus.magnetic_moment")},
    # particle
    **{name: PARTICLE for name in (
        "qcd.alpha_s_running", "qcd.colour_factors", "lepton.anomalous_magnetic_moment", "hadron.exotic_mass",
        "jets.four_jet_angles", "unification.alpha_s", "hadron.glueball_mass", "hadron.multiplet_mass", "particle.mass",
        "collider.lepton_pair_production", "decay.leptonic_rate", "decay.lifetime_from_boson_masses",
        "neutrino.oscillation_parameters", "decay.proton_partial_rate", "collider.r_ratio", "collider.tau_polarisation",
        "jets.three_jet_energy_sharing", "jets.three_jet_fraction_scaling", "collider.total_cross_section")},
    # matter
    **{name: MATTER for name in (
        "superfluid.vortex_dipole", "optics.metal_index_extrapolation", "viscoelastic.shear_loss_peak",
        "optics.index_from_absorption", "triboelectric.charge_density", "phase.coexistence_slope", "fluid.sound_speed")},
    # cosmology, cross
    "cosmo.dark_energy_density": TENSION_FITTED,
    "star.white_dwarf_radius": NOT_COVERED,
}


def decline(reason):
    def handler(inputs, ctx):
        raise Abstain(reason)
    return handler


for name, reason in REASONS.items():
    observable(name)(decline(reason))
