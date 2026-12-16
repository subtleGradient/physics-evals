# Observable registry: particle pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry units.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `collider.r_ratio` | `sqrt_s_gev[]` | `r_hadrons[]`: σ(e⁺e⁻ → hadrons)/(4πα(s)²/3s), radiatively corrected as in the PDG compilation | particle/r-ratio-continuum |
| `qcd.alpha_s_running` | `scale_gev[]` | `alpha_s[]`: MS-bar coupling at the scale, five flavours above the bottom mass | particle/alpha-s-running, particle/alpha-s-jets |
| `collider.total_cross_section` | `projectile` ("p", "pbar"), `target` ("p"), `sqrt_s_gev[]` | `sigma_tot_mb[]`: total hadronic cross section | particle/total-cross-section-pp |
| `particle.mass` | `particle` (PDG name: "W", "H", "tau"); for the tau also `electron_mass_mev`, `muon_mass_mev` | `mass_gev` | particle/w-mass, particle/higgs-mass, particle/tau-mass |
| `lepton.anomalous_magnetic_moment` | `lepton` ("e") | `anomaly`: a = (g − 2)/2 | particle/electron-anomaly |
| `decay.leptonic_rate` | `parent_mass_mev`, `daughter_mass_mev[]` | `rate_per_s[]`: branching fraction / mean life of ℓ → ℓ′ ν ν̄ (γ) | particle/leptonic-decay-rates |
| `hadron.multiplet_mass` | `baryon_number`, `spin`, `strangeness`, `isospin` of the particle asked for; `known_strangeness[]`, `known_isospin[]`, `known_mass_mev[]` of the other members | `mass_mev` | particle/hadron-mass-relations |
| `unification.alpha_s` | `alpha_inverse_mz`, `sin2_theta_w_mz` (MS-bar, at the Z mass), `z_mass_gev` | `alpha_s_mz`: the strong coupling at the Z mass for which the three gauge couplings meet | particle/gauge-coupling-unification |
| `neutrino.oscillation_parameters` | `flavours` (3), `ordering` ("normal", "inverted") | one per case (see `ctx.outputs`): `dm2_21_ev2`, `abs_dm2_3l_ev2` (eV²), `sin2_theta12`, `sin2_theta23`, `sin2_theta13` (standard parametrization) | particle/neutrino-oscillations |
| `lepton.anomalous_magnetic_moment` (muon) | `lepton` ("mu") | `anomaly`: a = (g − 2)/2 of the muon; the observable of the electron row above, asked of the muon | particle/muon-anomaly |
| `decay.michel_parameters` | `parent` ("mu"), `daughter` ("e") | one per case (see `ctx.outputs`): `rho`, `eta`, `delta`, `xi_times_polarization`, `xi_prime`, `xi_double_prime` (PDG 2026 review Sec. 57; the sign of the fourth is defined by what is observed) | particle/muon-decay-parameters |
| `qcd.colour_factors` | `measurement` (label), `sqrt_s_gev[]` (one per analysis); for the case that asks for absolute factors also `tf_normalisation` | one or two per case (see `ctx.outputs`): `ca_over_cf[]`, `tf_over_cf[]`; or `ca[]`, `cf[]` in the normalisation T_F = `tf_normalisation` | particle/colour-factors |
| `collider.three_jet_fraction` | `sqrt_s_gev[]`, `ycut` (JADE algorithm), `reference_sqrt_s_gev`, `reference_three_jet_percent` | `three_jet_percent[]`: events with exactly three jets as a percentage of hadronic e⁺e⁻ events, hadron level | particle/three-jet-rate-energy |
| `decay.lepton_flavour_ratio` | `parent` ("pi+", "K+", "Z", "W"), `parent_mass_mev`, `final_state` ("lepton neutrino", "lepton antilepton"), `numerator_lepton_mass_mev[]`, `denominator_lepton_mass_mev[]` | `ratio[]`: rate to the numerator's lepton over rate to the denominator's, radiated photons included | particle/lepton-universality |
| `hadron.glueball_mass` | `spin`, `parity`, `charge_parity`, `isospin` (0) | `mass_mev`: the lightest isoscalar meson with these quantum numbers that is not a quark-antiquark state | particle/glueball-candidates (not counted) |
| `proton.parton_sums` | `scale_gev`; for the sea case also `x_min`, `x_max` | one per case (see `ctx.outputs`): `quark_momentum_fraction` (share of the proton's momentum carried by quarks and antiquarks at the scale, MS-bar), `dbar_minus_ubar` (∫ d̄ − ū over x_min..x_max) | particle/parton-sums |
| `hadron.trajectory_mass` | `family` (label), `known_spin[]`, `known_mass_mev[]` of the lower members; `spin[]` asked | `mass_mev[]`: masses of the members of the same flavour family with the asked spins | particle/regge-trajectories |
| `collider.z_asymmetry_parameter` | `lepton` ("tau", "e"), `sqrt_s_gev` (91.2) | `asymmetry_parameter`: A = 2 gV gA/(gV² + gA²) of the lepton's coupling to the Z | particle/z-pole-tau-polarization |
| `collider.three_jet_energy_sharing` | `sqrt_s_gev`, `y23_lo[]`, `y23_hi[]` (ranges of M23²/s of the two less energetic jets) | `mean_abs_cos_ek[]`: mean of \|x2 − x3\|/x1 of three-jet events in each range, jets ordered by energy | particle/three-jet-energy-sharing |
| `collider.muon_pair_asymmetry` | `sqrt_s_gev[]`, `min_s_prime_over_s` | `afb[]`: forward-backward asymmetry of e⁺e⁻ → μ⁺μ⁻ over the full solid angle (forward = μ⁻ along the incoming e⁻) | particle/muon-pair-asymmetry |
| `proton.decay_signal_events` | `decay_mode` ("p -> e+ pi0", "p -> mu+ pi0"), `exposure_1e33_proton_years` (protons × years × selection efficiency, in 10³³ proton-years) | `signal_events`: expected recorded decays of that mode = partial rate per proton-year × exposure; zero if the proton is stable | particle/proton-decay-superkamiokande |
| `matter.net_charge` | `protons`, `electrons`, `neutrons` (whole numbers: the constituents of a body) | `net_charge_zepto_e`: net electric charge of the body in units of 10⁻²¹ elementary charges; zero for equal numbers of protons and electrons if their charges cancel exactly and the neutron is neutral | particle/neutrality-of-matter-sf6 |
