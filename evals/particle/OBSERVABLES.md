# Observable registry: particle pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry units.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `collider.r_ratio` | `sqrt_s_gev[]` | `r_hadrons[]`: σ(e⁺e⁻ → hadrons)/(4πα(s)²/3s), radiatively corrected as in the PDG compilation | particle/r-ratio-continuum |
| `qcd.alpha_s_running` | `scale_gev[]` | `alpha_s[]`: MS-bar coupling at the scale, five flavours above the bottom mass | particle/alpha-s-running |
| `collider.total_cross_section` | `projectile` ("p", "pbar"), `target` ("p"), `sqrt_s_gev[]` | `sigma_tot_mb[]`: total hadronic cross section | particle/total-cross-section-pp |
| `particle.mass` | `particle` (PDG name: "W", "H", "tau"); for the tau also `electron_mass_mev`, `muon_mass_mev` | `mass_gev` | particle/w-mass, particle/higgs-mass, particle/tau-mass |
| `lepton.anomalous_magnetic_moment` | `lepton` ("e", "mu"); for the muon also `lepton_mass_mev` | `anomaly`: a = (g − 2)/2 | particle/electron-anomaly, particle/muon-anomaly |
| `decay.leptonic_rate` | `parent_mass_mev`, `daughter_mass_mev[]` | `rate_per_s[]`: branching fraction / mean life of ℓ → ℓ′ ν ν̄ (γ) | particle/leptonic-decay-rates |
| `decay.lifetime_from_boson_masses` | `parent_mass_mev`, `daughter_mass_mev`, `w_mass_gev`, `z_mass_gev` | `mean_life_s`: mean life of the parent decaying to the daughter and two neutrinos, computed without the Fermi constant | particle/muon-lifetime (view, not counted) |
| `collider.tau_polarisation` | `sqrt_s_gev`, `cos_theta_lo[]`, `cos_theta_hi[]` (bins of the angle between the τ⁻ and the incoming e⁻) | `polarisation[]`: cross-section-weighted mean helicity of the τ⁻ in each bin | particle/tau-polarisation |
| `collider.lepton_pair_production` | `sqrt_s_gev[]`, `final_lepton` ("mu", "tau"), `min_sprime_over_s` (cut on the squared mass of the pair over s) | `sigma_pb[]` (full solid angle), `afb[]` (forward-backward asymmetry of the negative lepton) | particle/lepton-pairs-above-z |
| `hadron.multiplet_mass` | `baryon_number`, `spin`, `strangeness`, `isospin` of the particle asked for; `known_strangeness[]`, `known_isospin[]`, `known_mass_mev[]` of the other members | `mass_mev` | particle/hadron-mass-relations |
| `unification.alpha_s` | `alpha_inverse_mz`, `sin2_theta_w_mz` (MS-bar, at the Z mass), `z_mass_gev` | `alpha_s_mz`: the strong coupling at the Z mass for which the three gauge couplings meet | particle/gauge-coupling-unification |
| `neutrino.oscillation_parameters` | `flavours` (3), `ordering` ("normal", "inverted") | one per case (see `ctx.outputs`): `dm2_21_ev2`, `abs_dm2_3l_ev2` (eV²), `sin2_theta12`, `sin2_theta23`, `sin2_theta13` (standard parametrization) | particle/neutrino-oscillations |
| `jets.three_jet_energy_sharing` | `sqrt_s_gev`, `x1_mean[]` (scaled energy 2E/√s of the fastest of three jets) | `mean_cos_ek[]`: mean of \|x₂ − x₃\|/x₁, the cosine of the Ellis–Karliner angle | particle/three-jet-angular |
| `qcd.colour_factors` | `quark_colours` (3), `analysis` (a label) | those the case asks for (see `ctx.outputs`): `ca_over_cf`, `tf_over_cf`, `ca_over_2tf`, `cf_over_2tf` | particle/colour-factors |
| `jets.three_jet_fraction_scaling` | `y_cut` (JADE jet resolution), `sqrt_s_ref_gev`, `r3_ref` (three-jet fraction measured at the reference energy), `sqrt_s_gev[]` | `r3[]`: fraction of hadronic e⁺e⁻ events with exactly three jets at each energy | particle/three-jet-rate-running |
| `hadron.glueball_mass` | `spin`, `parity`, `c_parity`, `candidate` (a label) | `mass_mev`: mass of the lightest state with these quantum numbers made of gluons alone | particle/glueball-spectrum |
| `hadron.exotic_mass` | `valence` (minimal quark content), `charge`, `isospin`, `spin`, `parity` (strings, "?" if unmeasured), `ordinal`, `states_listed`; a table of 25 ordinary hadrons: `hadron_names[]`, `hadron_quarks[]`, `hadron_charge[]`, `hadron_isospin[]`, `hadron_spin[]`, `hadron_parity[]`, `hadron_masses_mev[]` | `mass_mev` | particle/exotic-hadrons |
| `jets.four_jet_angles` | `sqrt_s_gev`, `y_cut` (Durham), `min_jet_energy_gev`, `quark_colours`, `bz_edges[]`, `ksw_edges[]`, `nr_edges[]`, `alpha34_edges[]` | `bz[]`, `ksw[]`, `nr[]`, `alpha34[]`: normalized densities of the four angles between energy-ordered jets | particle/four-jet-angles |
| `decay.proton_partial_rate` | `decay_mode` ("e+ pi0", "mu+ pi0"), `alpha_inverse_mz`, `sin2_theta_w_mz`, `z_mass_gev` | `decays_per_proton_per_1e34_yr`: partial decay rate of the proton into the mode, per 10³⁴ years; zero for a stable proton | particle/proton-lifetime (limits, not counted) |
