# gw170817-speed: sources

## Where every number comes from

Source file: ~/Uploads/35_reference-pdfs-3/1710.05834_GW170817-GRB170817A-speed-of-gravity.pdf
(B. P. Abbott et al., ApJL 848, L13, 2017).  Read with pdftotext -layout; check_sources.py
asserts that each string is present in that rendering.

| number in data/gw170817_grb170817a.yaml | value | where in the paper |
|---|---|---|
| arrival_delay_s, arrival_delay_sigma_s | 1.74 +- 0.05 s | abstract and Sec. 2.2 / 4.1: "(+1.74 +- 0.05) s between GRB 170817A and GW170817" (gamma-ray onset minus merger time) |
| distance_Mpc | 26 | Sec. 4.1: "we conservatively use here D = 26 Mpc, the lower bound of the 90% credible interval on luminosity distance derived from the GW signal" |
| emission_delay_window_s | [0, 10] | Sec. 4.1: upper bound from simultaneous emission; lower bound from "we assume the SGRB signal was emitted 10 s after the GW signal" |
| distance_host_Mpc (not used in the score) | 42.9 +- 3.2 | Sec. 2.1: host-galaxy distance from the Hubble flow |
| published_bound_dv_over_v (cross-check only) | -3e-15, +7e-16 | Eq. (1) |
| request_frequencies_Hz | 30, 100, 300, 1000 | NOT a measurement: the eval's choice of frequencies spanning the band of ground-based detectors |

Unit constants in eval.py: au = 149 597 870 700 m and pc = 648000/pi au are exact by IAU
definition; c is exact.

## How the score is formed (judgment calls)

* The measured quantity is the arrival delay.  The model is dt = t_emit - lag * D / c, where lag
  is the theory's answer and t_emit (when the photons left, relative to the gravitational-wave
  peak) is unknown.
* The paper's bound rests on an astrophysical assumption: 0 <= t_emit <= 10 s.  The eval adopts
  exactly that, as a bounded nuisance parameter that every theory gets for free.  Any lag in
  [-6.5e-16, +3.1e-15] scores chi2 = 0; outside, chi2 rises as ((excess delay)/0.05 s)^2.
  check_sources.py confirms that this window reproduces the paper's Eq. (1) (dv/v = -lag).
  The paper notes that some models propose emission lags much longer than 10 s; if one allowed
  them, the window on the positive-lag side would widen in proportion.  The negative-lag (superluminal)
  side does not depend on the window.
* D = 26 Mpc is the paper's conservative choice.  With the host distance (42.9 Mpc) the window
  would be 1.65 times narrower.  The eval keeps the published choice.
* The theory is asked at four frequencies and the mean lag is used.  For a non-dispersive theory
  this is immaterial.  A strongly dispersive theory would also distort the chirp, which this eval
  does not test.
* Both signals cross the same gravitational potentials; the paper treats the Shapiro-delay
  difference separately (its Sec. 4.3) and it is not part of this eval.

## Model dependence

None in the timing numbers.  The identification of the burst with the merger and the emission
window are astrophysical assumptions, stated above.
