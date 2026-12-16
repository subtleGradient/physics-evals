"""Observables the fork does not answer, each with its reason (0.2, 15 December 2026).

Until now these were simply not declared, and the board showed an empty cell.  They are declared so that every
eval on the board is either answered or declined in words.  What each would take is in docs/GAPS.md.
"""
from pe_theory import Abstain, observable

REASONS = {
    "muonic_atom.lamb_shift": "out of scope: the printed levels depend on the principal number only; there is no statement on intervals within a shell, no vacuum polarization and no effect of the proton's size",
    "constants.alpha": "out of scope: alpha is an input of the model, the ratio of the medium's shear capacity to its bulk capacity (Cheat Sheet L307); neither capacity is computed",
    "constants.proton_electron_mass_ratio": "out of scope: the manuscripts print no closed calculation of the proton's mass in units of the electron's that does not use a measured mass",
    "cosmo.bao_absolute": "out of scope: no sound horizon (the expansion law has no matter or radiation term, and with a proportional to t the comoving sound horizon diverges at early times)",
    "cosmo.cmb_acoustic_scale": "out of scope: no sound horizon and no thermal history; the manuscripts fix K/r_d from Planck instead of computing r_d",
    "cosmo.primordial_spectrum": "out of scope: the manuscripts have no mechanism for primordial fluctuations",
    "cosmo.relativistic_species": "out of scope: no thermal history of the early universe",
    "superfluid.vortex_dipole": "out of scope: no theory of condensed matter (the medium's own vortices are defects at the Planck and particle scales, not a condensate of atoms)",
    "brownian.avogadro_times_charge": "out of scope: no statistical mechanics of matter",
    "viscoelastic.shear_loss_peak": "out of scope: no theory of condensed matter",
    "phase.coexistence_slope": "out of scope: no thermodynamics of matter",
    "fluid.sound_speed": "out of scope: no theory of condensed matter",
    "nucleus.neutron_skin": "out of scope: the author's nuclear scripts build each nuclide by hand and are not ported; no rule is printed for choosing a nucleus's geometry",
    "nn.np_total_cross_section": "out of scope: no scattering theory; the author's nuclear scripts give static energies of hand-built nuclides only",
    "qcd.colour_factors": "out of scope: no strong sector (the fork dropped the manuscripts' alpha_s = m_e c^2 / E, which fails by orders of magnitude)",
    "unification.alpha_s": "out of scope: no strong or electroweak sector",
    "hadron.glueball_mass": "out of scope: no strong sector",
    "hadron.multiplet_mass": "out of scope: no strong sector; the manuscripts' hadron geometries are not a calculation that can be run on a multiplet",
    "decay.lepton_flavour_ratio": "out of scope: no weak interaction and no decay rates",
    "decay.leptonic_rate": "out of scope: no weak interaction and no decay rates",
    "decay.michel_parameters": "out of scope: no weak interaction and no decay rates",
    "collider.muon_pair_asymmetry": "out of scope: no electroweak sector and no cross sections",
    "neutrino.oscillation_parameters": "out of scope: the manuscripts describe a neutrino as a twist wave without charge (Cheat Sheet L3516) and print no masses or mixing",
    "proton.parton_sums": "out of scope: no strong sector and no cross sections",
    "collider.r_ratio": "out of scope: no strong sector and no cross sections",
    "hadron.trajectory_mass": "out of scope: no strong sector",
    "collider.three_jet_energy_sharing": "out of scope: no strong sector and no cross sections",
    "collider.three_jet_fraction": "out of scope: no strong sector and no cross sections",
    "collider.total_cross_section": "out of scope: no strong sector and no cross sections",
    "collider.z_asymmetry_parameter": "out of scope: no electroweak sector",
}


def decline(name, reason):
    @observable(name)
    def declined(inputs, ctx):
        raise Abstain(reason)
    declined.__name__ = "declined_" + name.replace(".", "_")
    return declined


for _name, _reason in REASONS.items():
    decline(_name, _reason)
