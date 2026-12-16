# Observable registry: particle pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry units.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `collider.r_ratio` | `sqrt_s_gev[]` | `r_hadrons[]`: σ(e⁺e⁻ → hadrons)/(4πα(s)²/3s), radiatively corrected as in the PDG compilation | particle/r-ratio-continuum |
| `qcd.alpha_s_running` | `scale_gev[]` | `alpha_s[]`: MS-bar coupling at the scale, five flavours above the bottom mass | particle/alpha-s-running |
| `collider.total_cross_section` | `projectile` ("p", "pbar"), `target` ("p"), `sqrt_s_gev[]` | `sigma_tot_mb[]`: total hadronic cross section | particle/total-cross-section-pp |
| `particle.mass` | `particle` (PDG name: "W", "H") | `mass_gev` | particle/w-mass, particle/higgs-mass |
| `lepton.anomalous_magnetic_moment` | `lepton` ("e") | `anomaly`: a = (g − 2)/2 | particle/electron-anomaly |
| `decay.leptonic_rate` | `parent_mass_mev`, `daughter_mass_mev[]` | `rate_per_s[]`: branching fraction / mean life of ℓ → ℓ′ ν ν̄ (γ) | particle/leptonic-decay-rates |
| `hadron.multiplet_mass` | `baryon_number`, `spin`, `strangeness`, `isospin` of the particle asked for; `known_strangeness[]`, `known_isospin[]`, `known_mass_mev[]` of the other members | `mass_mev` | particle/hadron-mass-relations |
| `neutrino.oscillation_parameters` | `ordering` ("normal") | `dm2_21_ev2`, `dm2_31_ev2` (neutrino-mass-splittings); `sin2_theta12`, `sin2_theta23`, `sin2_theta13` (neutrino-mixing-angles) | particle/neutrino-mass-splittings, particle/neutrino-mixing-angles |
