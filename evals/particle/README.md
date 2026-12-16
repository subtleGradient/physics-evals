# evals/particle: collisions, decays and the parameters of the Standard Model

Questions about particles: cross sections and jets in electron-positron and proton collisions, decay rates and decay
parameters, masses asked without being told, the running and the meeting of the couplings, neutrino oscillations,
and two null searches (proton decay, the neutrality of matter).

| eval | observable | what is asked (the eval's own title) | year | scored numbers | counted |
|---|---|---|---|---|---|
| [alpha-s-jets](alpha-s-jets/README.md) | `qcd.alpha_s_running` | The strong coupling from jets and from gluonic decays of the Upsilon, 1.5 GeV to 1.4 TeV | 2015 | 20 | yes |
| [alpha-s-running](alpha-s-running/README.md) | `qcd.alpha_s_running` | The strong coupling against energy scale, 1.4 GeV to 2.1 TeV | 2023 | 20 | yes |
| [colour-factors](colour-factors/README.md) | `qcd.colour_factors` | Colour factors of the strong interaction from four-jet events and gluon jets at the Z (1991 to 2001) | 2001 | 9 | yes |
| [electron-anomaly](electron-anomaly/README.md) | `lepton.anomalous_magnetic_moment` | The anomalous magnetic moment of the electron | 2025 | 1 | yes |
| [gauge-coupling-unification](gauge-coupling-unification/README.md) | `unification.alpha_s` | The strong coupling at the Z mass from the other two gauge couplings, if the three meet | 2025 | 1 | yes |
| [glueball-candidates](glueball-candidates/README.md) | `hadron.glueball_mass` | Mesons beyond the quark-antiquark nonets (glueball candidates of the PDG 2026 reviews) | 2024 | 3 | no |
| [hadron-mass-relations](hadron-mass-relations/README.md) | `hadron.multiplet_mass` | The Lambda, the Omega and the eta from the other members of their multiplets | 2025 | 3 | yes |
| [higgs-mass](higgs-mass/README.md) | `particle.mass` | The mass of the Higgs boson, without being told it | 2025 | 1 | yes |
| [lepton-universality](lepton-universality/README.md) | `decay.lepton_flavour_ratio` | Ratios of decay rates that differ only in the flavour of the lepton (pion, kaon, Z, W) | 2024 | 6 | yes |
| [leptonic-decay-rates](leptonic-decay-rates/README.md) | `decay.leptonic_rate` | Decay rates of the muon and the tau into a lighter lepton and two neutrinos | 2025 | 3 | yes |
| [muon-anomaly](muon-anomaly/README.md) | `lepton.anomalous_magnetic_moment` | The anomalous magnetic moment of the muon (Fermilab and Brookhaven storage rings) | 2025 | 1 | yes |
| [muon-decay-parameters](muon-decay-parameters/README.md) | `decay.michel_parameters` | The shape of muon decay (Michel parameters; TWIST and the polarization experiments) | 2011 | 6 | yes |
| [muon-pair-asymmetry](muon-pair-asymmetry/README.md) | `collider.muon_pair_asymmetry` | Forward-backward asymmetry of e+e- -> mu+mu- above the Z (OPAL, 189 to 207 GeV) | 2004 | 7 | yes |
| [neutrality-of-matter-sf6](neutrality-of-matter-sf6/README.md) | `matter.net_charge` | Is ordinary matter electrically neutral? The charge of a sulphur hexafluoride molecule by an acoustic method (Legnaro 2011) | 2011 | 1 | yes |
| [neutrino-oscillations](neutrino-oscillations/README.md) | `neutrino.oscillation_parameters` | Mass-squared splittings and mixing angles of the three neutrinos (NuFIT 6.0, normal ordering) | 2024 | 5 | yes |
| [parton-sums](parton-sums/README.md) | `proton.parton_sums` | How much of the proton's momentum its quarks carry, and the excess of anti-down over anti-up (three global fits, 2019-2021) | 2021 | 2 | yes |
| [proton-decay-superkamiokande](proton-decay-superkamiokande/README.md) | `proton.decay_signal_events` | Does the proton decay to a charged lepton and a neutral pion? Counts in 306 kiloton-years of water (Super-Kamiokande, 1996-2015) | 2015 | 2 | yes |
| [r-ratio-continuum](r-ratio-continuum/README.md) | `collider.r_ratio` | Hadron production in electron-positron annihilation, away from resonances (PDG compilation of R) | 2022 | 184 | yes |
| [regge-trajectories](regge-trajectories/README.md) | `hadron.trajectory_mass` | Masses of the spin-3 and spin-4 mesons from the spin-1 and spin-2 members of their family | 2025 | 7 | yes |
| [tau-mass](tau-mass/README.md) | `particle.mass` | The mass of the tau lepton, given the masses of the electron and the muon | 2025 | 1 | yes |
| [three-jet-energy-sharing](three-jet-energy-sharing/README.md) | `collider.three_jet_energy_sharing` | How three jets share the energy in Z decays, the measurement of the gluon's spin (L3 1991) | 1991 | 6 | no |
| [three-jet-rate-energy](three-jet-rate-energy/README.md) | `collider.three_jet_fraction` | Fraction of three-jet events in electron-positron annihilation from 22 to 91 GeV (JADE 1988, OPAL 1991, L3 1990) | 1991 | 6 | yes |
| [top-mass](top-mass/README.md) | `particle.mass` | The mass of the top quark, without being told it | 2025 | 1 | yes |
| [total-cross-section-pp](total-cross-section-pp/README.md) | `collider.total_cross_section` | Total proton-proton and antiproton-proton cross sections, 5 GeV to 95 TeV (PDG compilation) | 2022 | 169 | yes |
| [w-mass](w-mass/README.md) | `particle.mass` | The mass of the W boson, without being told it | 2025 | 1 | yes |
| [z-pole-tau-polarization](z-pole-tau-polarization/README.md) | `collider.z_asymmetry_parameter` | Asymmetry parameters of the tau and the electron at the Z pole from the tau polarization (ALEPH, DELPHI, OPAL) | 2001 | 2 | yes |

26 evals, 24 of them counted, with 459 scored numbers in the counted ones.

This table was written from the `eval.yaml` files on 2026-12-15 (fixer-2, session 3): the title, the observable, the
year and the key `counts` are each eval's own; "scored numbers" is the number of values the harness compares, read from
the last results of a row that answers every case. Why an eval is not counted is in its `counts_note`. What each
observable takes and returns is in [OBSERVABLES.md](OBSERVABLES.md); the year and sectors of every eval are in
[../ERAS.md](../ERAS.md). The pack has no standings table here: the board (`index.html`) is the current one.

`tools/check_pack_readmes.py` fails if an eval directory of the pack is not named in this file.
