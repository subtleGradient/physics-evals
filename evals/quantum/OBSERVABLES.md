# Observables of the quantum pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Angles are in degrees.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `bell.correlations` | `run` (label), `particle` ("spin-1/2": analyser angles are angles in spin space), `state` ("psi_minus" or "psi_plus", with up/down along the axis from which angles are measured), `alice_angles_deg` (2), `bob_angles_deg` (2); calibration: the same question for the other state of the same run | `correlators` (4): E = P(equal) − P(unequal) for (a,b), (a,b′), (a′,b), (a′,b′) | quantum/bell-atoms-munich-2016 |
| `bell.ch_ratio` | `amplitude_hh`, `amplitude_vv` (state a|HH⟩ + b|VV⟩), `alice_angles_deg`, `bob_angles_deg` (polarizer angles from vertical), `efficiency_alice`, `efficiency_bob`, `background_alice_per_pair`, `background_bob_per_pair`, `visibility`, `efficiency_error`, `background_relative_error` | `ch_ratio` = P(++|ab) / [P(+0|ab′) + P(0+|a′b) + P(++|a′b′)], with + a click and 0 none, every trial counted | quantum/bell-photons-nist-2015 |
| `bell.correlation_scan` | `particle` ("photon-polarization"), `state` ("psi_minus"), `bias_voltage_v` (array); calibration: the four correlations at other voltages | `e_00`, `e_01`, `e_10`, `e_11` (arrays): the correlation for each combination of the two stations' switch positions at each voltage | quantum/bell-photons-innsbruck-1998 |

Conventions:

- A result is +1 or −1 (a click in one of two detectors, or spin up or down); a correlator is the mean of the
  product of the two stations' results. For `bell.ch_ratio` an outcome is a click (+) or no click (0).
- For photons a polarization analyser at angle θ corresponds to a direction at angle 2θ on the sphere of a
  two-level system; for spin-1/2 the angles given are already angles in spin space.
- Local realism (Bell 1964; Clauser, Horne, Shimony and Holt 1969; Clauser and Horne 1974): for any four
  correlators, |E(a,b) + E(a,b′)| + |E(a′,b) − E(a′,b′)| ≤ 2 and its relabellings; for click probabilities,
  `ch_ratio` ≤ 1.
