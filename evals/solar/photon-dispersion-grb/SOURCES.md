# photon-dispersion-grb: sources

File: ~/Uploads/38_reference-pdfs-4-invalidation-suite/1305.3463_Vasileiou-Fermi-LAT-LIV-constraints.pdf
(Vasileiou et al., "Constraints on Lorentz invariance violation from Fermi-Large Area Telescope
observations of gamma-ray bursts", PRD 87, 122001 (2013)), text extracted with 'pdftotext -layout'.

| number | where |
|---|---|
| redshifts 4.35, 0.903, 1.822, 2.1071 and kappa_1 = 4.44, 1.03, 2.07, 2.37 | Table I, p. 4 |
| definition tau_n = Delta t/(E_h^n - E_l^n) and kappa_n = integral_0^z (1+z')^n dz'/sqrt(Omega_Lambda + Omega_M (1+z')^3) | Eqs. (3), (4), p. 3 |
| Omega_M = 0.272, Omega_Lambda = 0.728, H0 = 73.8 km/s/Mpc | p. 4 |
| tau_1, two-sided 99 percent intervals, "Likelihood (Calibrated)": (-0.85, 0.77), (-9.8, 8.6) x 10^-3, (-0.63, 0.96), (-0.56, 0.18) s/GeV | Table III, p. 15, n = 1; footnote a: "These are the ML CIs used for subsequently constraining LIV" |
| low-energy cuts 100 to 150 MeV | Table II, p. 13 |

Cross-check for GRB 090510: ~/Uploads/38_reference-pdfs-4-invalidation-suite/0908.1832_...pdf
(Abdo et al., Nature 462, 331 (2009)), Table 2 line (g): "|Delta t/Delta E| < 30 ms/GeV" at 99
percent confidence from an independent analysis of the same burst; Table III above gives
+-9 ms/GeV.

## What is compared

Data point per burst: the centre of the 99 percent interval, with sigma = half-width/2.576
(Gaussian reading of the interval): -0.04 +- 0.31, (-0.6 +- 3.6) x 10^-3, 0.17 +- 0.31 and
-0.19 +- 0.14 s/GeV.

The theory is asked for s(E) = 1/v(E) - 1/v(0) in flat space.  A photon that is slower by this
amount accumulates, over a cosmological path, the observed lag

    Delta t(E_obs) = integral_0^z  c s(E_obs (1 + z'))  dz' / H(z'),

where the photon's energy at redshift z' was E_obs (1 + z') and H(z') is the expansion rate.
(For s = E/(E_QG c) this is the paper's Eq. (3) with n = 1; the eval reproduces the paper's
kappa_1 to better than 1 percent and refuses to load otherwise.)  The prediction for tau_1 is
[Delta t(10 GeV) - Delta t(0.1 GeV)]/(9.9 GeV).

## Model dependence and judgment calls

* The distance factor assumes the flat Lambda-CDM expansion history quoted above (the paper's
  choice).  A theory with another expansion history would change the path factor by tens of
  percent; the eval does not ask the theory for it, so that the photon-speed question stays
  separate from cosmology.  This is a limitation.
* The measured tau is the total dispersion in the data, including any energy-dependent emission
  time at the source.  The paper finds all four intervals compatible with zero and sets its limits
  with these calibrated intervals; source effects are assumed not to cancel a propagation effect.
* tau_1 is the paper's estimator for a delay linear in energy.  The eval evaluates the theory's
  delay at 0.1 and 10 GeV; for a theory whose delay is not linear in energy the comparison is only
  indicative (the bursts' highest-energy photons are between 10 and 31 GeV).
* The 99 percent intervals are slightly asymmetric; a Gaussian centred on the midpoint is our
  reduction.
* Noise range of the capability: 1e-27 to 1e-12 s/m.  The lower end is about what a
  Planck-scale linear dispersion gives at a few GeV (E/(E_Planck c) = 2.7e-28 s/m per GeV).
