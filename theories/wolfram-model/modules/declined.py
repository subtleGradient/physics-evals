"""What the Wolfram model declines, and why (page numbers of the PDFs named in theory.yaml)."""
from pe_theory import Abstain, observable

RULE = ("out of scope: particle content, masses and couplings depend on the underlying rule, which is not known "
        "(arXiv:2004.08210, p. 419: finding out by simulation is 'monumentally infeasible')")
QUANTUM = ("out of scope: the papers on this machine derive no correlation function for entangled particles from the multiway system; "
           "for the deterministic 'long-range thread' version of 2002, Aaronson (arXiv:quant-ph/0206089, Sect. 3.2, p. 9) shows it cannot "
           "give both special relativity and Bell-inequality violations")
COSMOLOGY = ("out of scope: the model fixes neither the matter content nor the cosmological constant "
             "(Gorard, arXiv:2004.14810, Sect. 3.4 gives a formalism for varying dimension, not numbers)")

DECLINED = {
    "particle.mass": RULE, "constants.alpha": RULE, "constants.proton_electron_mass_ratio": RULE, "qcd.alpha_s_running": RULE,
    "neutrino.oscillation_parameters": RULE, "lepton.anomalous_magnetic_moment": RULE,
    "bell.correlations": QUANTUM, "bell.ch_ratio": QUANTUM, "bell.correlation_scan": QUANTUM, "ghz.fourth_correlation": QUANTUM,
    "photon.delayed_choice_interferometer": QUANTUM,
    "cosmo.distance_modulus": COSMOLOGY, "cosmo.bao": COSMOLOGY, "cosmo.hubble_rate": COSMOLOGY, "cosmo.distance_modulus_absolute": COSMOLOGY,
    "cosmo.cmb_acoustic_scale": COSMOLOGY, "cosmo.bao_absolute": COSMOLOGY, "cosmo.primordial_spectrum": COSMOLOGY,
    "cosmo.dark_energy_density": COSMOLOGY, "cosmo.cmb_temperature": COSMOLOGY,
    "galaxy.rotation_curve": "out of scope: dark matter is '(possibly) relic oligons' (arXiv:2004.08210, pp. 357, 418), with no abundance or distribution computed",
}

for name, why in DECLINED.items():
    def decline(inputs, ctx, reason=why):
        raise Abstain(reason)
    observable(name)(decline)
