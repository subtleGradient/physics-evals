"""Questions the fork declines although its postulates would let it type in an answer.

Chain E (modules/defect.py) is the Maxwell-Lorentz theory, K2's weak field is Newton's gravitation, and Q0 is the
Planck-Einstein relation.  With them the fork could fill every cell of classical electrodynamics, of Newtonian
mechanics and of the old quantum theory, and each cell would be another theory's result typed in.  A first version
of this session's code did that.  The reviewer pointed out that filling a row by retyping is the same act as
borrowing, and that evenness would then demand the same cells for every row that contains Maxwell's and Newton's
laws by postulate; the lead decided that the fork answers only where a statement of the model is what the eval
tests.  The rest is out of scope, with the reason on the board.  ROADMAP.md says what chain E would give.

Also here: questions that need something the fork does not have at all.  The file has the name the harness gives
to generated refusals (out_of_scope.py), because that is what it is: no calculation.
"""
from pe_theory import Abstain, observable

MAXWELL = "nothing of the model is tested here: the cell would be classical electrodynamics', typed in (chain E gives the Maxwell-Lorentz theory by three postulates, two of them adopted)"
NEWTON = "nothing of the model is tested here: the cell would be Newton's, typed in (the weak field of the printed line element is Newtonian gravitation; the yield law's excess is zero at these accelerations)"
QUANTA = "nothing of the model is tested here: the cell would be Einstein's and Bohr's, typed in (the Planck-Einstein relation is adopted as postulate Q0; a continuous wave alone, K1 without Q0, would fail this eval)"

NO_SHELL_INTERVALS = "no statement on intervals within a shell (the Lamb shift) or on the size of a nucleus"
NO_EARLY_UNIVERSE = "the coasting expansion law has no matter term and no sound horizon"
NO_WEAK_OR_COLOUR = "nothing in K1-K7 carries a weak or a colour charge (the manuscripts' formulas for the strong coupling and the scalar mass were dropped in session 2)"
NO_NUCLEI = "no nuclear sector in the fork (the author's nuclear tables are theories/asymmetric-tensor-tables)"
NO_MATTER = "no theory of condensed matter: K1-K7 contain no statistical mechanics and no exclusion principle"
NO_MANY_ELECTRONS = "K6 has one- and two-electron closures only; a level of sodium's valence electron needs a rule for how the ten inner electrons screen the nucleus, which the fork does not have"

REASONS = {
    "circuit.natural_frequency": MAXWELL,
    "circuit.discharge_wavelength": MAXWELL,
    "circuit.coupled_wavelengths": MAXWELL,
    "cyclotron.resonant_wavelength": MAXWELL,
    "cathode_rays.magnetic_rigidity": MAXWELL,
    "cathode_rays.equal_deflexion_angle": MAXWELL,
    "charge.net_charge_of_matter": "the equality of the proton's and the electron's charge is an input of the model (one alpha, integer Z), not a result",
    "orbit.distances_from_periods": NEWTON,
    "gravity.surface_fall_from_orbit": NEWTON,
    "gravity.earth_mean_density": NEWTON,
    "gravity.constant_measured": "the value of G is an input of the model; that it does not drift is answered in dynamics/g-dot",
    "photoelectric.stopping_potential_difference": QUANTA,
    "electron.inelastic_collision_spacing": QUANTA,
    "photon.zero_delay_coincidences": QUANTA,
    "photon.incoherent_cross_section": "chain E gives Thomson's cross-section, the limit of low energy; the angular law at energies near m c^2 needs Dirac's electron, which the fork does not have",
    "hall.quantized_resistance": "the closure rule of K6 gives one flux quantum h/e per orbital state; 'i filled levels' needs one electron per state, the exclusion principle, which K1-K7 do not contain",
    "hall.plateau_resistance_difference": "as hall.quantized_resistance: no exclusion principle",
    "radiation.elementary_charge_from_constants": "Q0 gives quanta, but K1-K7 contain no statistical mechanics: the black-body law would be Planck's derivation borrowed whole",
    "atom.muonic_lamb_shift": NO_SHELL_INTERVALS,
    "nucleus.charge_radius_electron_probe": "no statement on the size of a nucleus",
    "constants.alpha": "alpha is an input of the model",
    "constants.proton_electron_mass_ratio": "the masses are inputs of the model",
    "cosmo.bao_absolute": NO_EARLY_UNIVERSE,
    "cosmo.cmb_acoustic_scale": NO_EARLY_UNIVERSE,
    "cosmo.primordial_spectrum": "no statement on primordial fluctuations",
    "star.white_dwarf_radius": "needs the pressure of a degenerate electron gas: K1-K7 contain no exclusion principle and no statistics",
    **{name: NO_WEAK_OR_COLOUR for name in (
        "collider.lepton_pair_production", "collider.r_ratio", "collider.tau_polarisation", "collider.total_cross_section",
        "decay.leptonic_rate", "decay.lifetime_from_boson_masses", "hadron.exotic_mass", "hadron.glueball_mass",
        "hadron.multiplet_mass", "jets.four_jet_angles", "jets.three_jet_energy_sharing", "jets.three_jet_fraction_scaling",
        "neutrino.oscillation_parameters", "qcd.colour_factors", "unification.alpha_s")},
    **{name: NO_NUCLEI for name in ("nn.np_total_cross_section", "nucleus.gamma_line", "nucleus.neutron_skin", "photon.spectrum_feature",
                                    "nucleus.alpha_half_life", "nucleus.magnetic_moment")},
    **{name: NO_MANY_ELECTRONS for name in ("atom.valence_level_binding_energy", "atom.series_member_binding_energy")},
    "atom.valence_doublet_splitting": NO_MANY_ELECTRONS + "; and a doublet is an interval within a shell, on which the fork has no statement",
    **{name: NO_MATTER for name in (
        "fluid.sound_speed", "optics.index_from_absorption", "optics.metal_index_extrapolation", "phase.coexistence_slope",
        "superfluid.vortex_dipole", "triboelectric.charge_density", "viscoelastic.shear_loss_peak")},
    "planet.flattening_from_rotation": NEWTON,
    "brownian.charge_per_mol": NO_MATTER,
    "heat.mechanical_equivalent_from_gas": NO_MATTER,
    "phase.vapour_specific_heat": NO_MATTER,
    "decay.proton_partial_rate": "no statement: the stability of a defect is asserted in the manuscripts and no decay channel is named",
    "matter.spontaneous_radiation": "no statement: the fork has no noise term that shakes charges, and has not shown that the viscous medium of the Preprint's Sec. 9.9 has none",
    "charge.drop_ladder_integrality": "the unit of charge is an input of the model (one alpha between unit defects); that charge comes in whole units is asserted, not derived",
    "collision.motion_after": NEWTON.replace("the weak field of the printed line element is Newtonian gravitation; the yield law's excess is zero at these accelerations", "the laws of motion of slow bodies are adopted, not derived from the medium"),
    "pipe.friction_factor": NO_MATTER,
    "ions.drift_pressure_over_diffusion": NO_MATTER,
    "atom.k_alpha_xray": "K6 has one- and two-electron closures only; a K line needs a rule for how inner electrons screen the L shell (with Moseley's screening it would be Bohr's formula, not the fork's), and the doublet needs an interval within a shell",
}


def decline(reason):
    def handler(inputs, ctx):
        raise Abstain(reason)
    return handler


for name, reason in REASONS.items():
    observable(name)(decline(reason))
