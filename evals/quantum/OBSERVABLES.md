# Observables of the quantum pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Angles are in degrees.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `bell.correlations` | `run` (label), `particle` ("spin-1/2": analyser angles are angles in spin space), `state` ("psi_minus" or "psi_plus", with up/down along the axis from which angles are measured), `alice_angles_deg` (2), `bob_angles_deg` (2); calibration: the same question for the other state of the same run | `correlators` (4): E = P(equal) − P(unequal) for (a,b), (a,b′), (a′,b), (a′,b′) | quantum/bell-atoms-munich-2016, quantum/bell-spins-delft-2015 (no calibration) |
| `bell.ch_ratio` | `amplitude_hh`, `amplitude_vv` (state a|HH⟩ + b|VV⟩), `alice_angles_deg`, `bob_angles_deg` (polarizer angles from vertical), `efficiency_alice`, `efficiency_bob`, `background_alice_per_pair`, `background_bob_per_pair`, `visibility`, `efficiency_error`, `background_relative_error` | `ch_ratio` = P(++|ab) / [P(+0|ab′) + P(0+|a′b) + P(++|a′b′)], with + a click and 0 none, every trial counted | quantum/bell-photons-nist-2015 |
| `interference.higher_order_term` | `number_of_paths`, `wavelength_nm`, `source`, `photon_statistics` (labels), `orders` (the k asked) | `kappa` (array): normalized k-path interference term (alternating sum of rates over subsets of k paths over the sum of pairwise terms) | quantum/multipath-interference-2017 |
| `interference.talbot_lau_relative_contrast` | `particle` (label), `kinetic_energies_kev`, `reference_energy_kev`, `grating_periods_um` [d1, d2], `open_fractions`, `grating_thickness_nm`, `grating_separation_mm` (L1), `detector_distance_mm` (L2), `illumination` (label) | `relative_contrast` (array): sinusoidal fringe contrast at each energy divided by that at the reference energy | quantum/positron-talbot-lau-2019 |
| `bell.correlation_scan` | `particle` ("photon-polarization"), `state` ("psi_minus"), `bias_voltage_v` (array); calibration: the four correlations at other voltages | `e_00`, `e_01`, `e_10`, `e_11` (arrays): the correlation for each combination of the two stations' switch positions at each voltage | quantum/bell-photons-innsbruck-1998 |
| `ghz.fourth_correlation` | `state` ("ghz4_hvvh": (|HVVH⟩ + |VHHV⟩)/√2), `convention` ("x-linear45-y-circular"), `given_bases` (comma-separated, one letter per particle), `given_correlations`, `given_errors`, `asked_basis` | `correlation`: the average of the product of the four results (±1 each) in the asked bases | quantum/ghz-four-photons-2003 |
| `contextuality.square_product` | `square` (nine two-ion Pauli observables, rows separated by ';'), `state` ("singlet"), `given_sets` (R1..R3, C1..C3), `given_correlations`, `given_errors`, `asked_set` | `correlation`: the average of the product of the three results (±1 each) in the asked row or column | quantum/contextuality-ions-2009 |
| `photon.delayed_choice_interferometer` | `source` ("single-emitter-pulsed"), `choice` ("after-entry-spacelike" or "before-entry"), `interferometer_length_m` | `anticorrelation_alpha` = N_C N_T/(N_1 N_2) with the paths apart; `visibility_closed`, `visibility_open`: interference visibility with the paths recombined or apart | quantum/delayed-choice-single-photon-2006 |
| `photon.pulsed_coincidence_ratio` | `source` ("single-emitter-pulsed"; off-grid "coherent-pulsed-random-phase"), `arrangement` ("beam-splitter": one 50:50 splitter, two detectors; "delay-interferometer": two paths differing by one repetition period, 50:50 splitters, a detector on each output), `overlap` ("identical"; off-grid "orthogonal"), `peak` (delay in periods; 0 scored), `first_reference_peak`, `repetition_period_ps` | `ratio`: coincidences in the asked peak over the mean of the peaks at `first_reference_peak` periods or more; 1 for independent detections | quantum/photon-antibunching-quantum-dot, quantum/hong-ou-mandel-quantum-dot |
| `collapse.spontaneous_radiation_counts` | `energy_lo_kev`, `energy_hi_kev` (counting window), `z2_weighted_sensitivity_s` (Σ over materials of Z² × atoms × live time × ∫ efficiency/E dE: counts per unit κ for an emission rate κZ²/E per atom), `debye_waller_b_angstrom2` (of the germanium crystal; mean square nuclear displacement = B/8π²) | `excess_counts`: counts in the window beyond the simulated background of known radionuclides; zero if matter in its ground state does not radiate | quantum/collapse-radiation-gran-sasso |

Conventions:

- A result is +1 or −1 (a click in one of two detectors, or spin up or down); a correlator is the mean of the
  product of the two stations' results. For `bell.ch_ratio` an outcome is a click (+) or no click (0).
- For photons a polarization analyser at angle θ corresponds to a direction at angle 2θ on the sphere of a
  two-level system; for spin-1/2 the angles given are already angles in spin space.
- Local realism (Bell 1964; Clauser, Horne, Shimony and Holt 1969; Clauser and Horne 1974): for any four
  correlators, |E(a,b) + E(a,b′)| + |E(a′,b) − E(a′,b′)| ≤ 2 and its relabellings; for click probabilities,
  `ch_ratio` ≤ 1.
