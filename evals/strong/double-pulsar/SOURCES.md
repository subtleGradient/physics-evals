# double-pulsar: sources

## Where every number comes from

Source file: ~/Uploads/38_reference-pdfs-4-invalidation-suite/2112.06795_Kramer-double-pulsar-strong-field.pdf
(M. Kramer et al., Phys. Rev. X 11, 041050, 2021).  data/system.yaml is written by
build_data.py, which holds the transcribed numbers, asserts that each is present in the
pdftotext -layout rendering of the PDF, and does the arithmetic described below.
Body 1 is pulsar A (the 23 ms pulsar that is timed); body 2 is pulsar B.

| entry in data/system.yaml | published value | where |
|---|---|---|
| Pb_day | 0.1022515592973(10) d | Table IV |
| e | 0.087777023(61) | Table IV, "Eccentricity (Kepler equation), e_T" |
| x_s | 1.415028603(92) s | Table IV |
| omega_dot | 16.899323(13) deg/yr observed | Table IV; corrected as in note 1 |
| gamma | 0.384045(94) ms | Table IV |
| pb_dot | -1.247782(79)e-12 | Eq. (44); see note 2 |
| shapiro_r | 6.162(21) microseconds | Table IV |
| shapiro_s | 0.999936(+9/-10) | Table IV, derived parameter "sin i = 1 - exp(-z_s)" from the fitted z_s = 9.65(15) |
| delta_theta | 13(13)e-6 | Table IV |
| spin_precession_2 | observed/GR = 0.94(13) | Table V (measured by Breton et al. 2008); see note 3 |
| mass_ratio | 1.0714(11) | Sec. VI A: "R = mA/mB = 1.0714(11)", from Kramer et al. 2006; see note 4 |
| gm_sun_nominal_m3_s2 | 1.3271244e26 cm^3 s^-2 | footnote to Eqs. (36)-(37); only converts the fitted masses to solar units for the report |

Unit conversions in ../_tools/pk.py: 1 d = 86400 s; 1 yr = 365.25 d; degrees to radians.
Nothing is typed from memory.

Notes
1. Periastron advance.  The capability asks for two non-rotating bodies.  The observed value
   contains a spin-orbit (Lense-Thirring) contribution from the rotation of A, which the paper
   evaluates as -4.83(+29/-35)e-4 deg/yr (Eq. 35).  build_data.py subtracts it:
   16.899323 + 0.000483 = 16.899806 deg/yr, errors (+0.000037, -0.000032) from adding the two
   uncertainties in quadrature.  THIS CORRECTION IS MODEL-DEPENDENT: it uses the
   general-relativistic spin-orbit formula (Eq. 14) and a moment of inertia of A inferred from
   neutron-star radius constraints (GW170817 and NICER via the paper's refs. [101], [102]).
   It is 29 parts per million of omega-dot and its uncertainty is 2.5 times the measurement
   error.  A theory whose spin-orbit coupling differs from general relativity's would need a
   different correction; the eval cannot supply it.
2. Orbital decay.  Observed Pb-dot -1.247920(78)e-12 (Table IV) minus the kinematic terms
   (Shklovskii + Galactic acceleration) -1.68(+11/-10)e-16 (Eq. 41) minus the spin-down mass
   loss of A, +2.9(2)e-17 (Eq. 43), gives -1.247782(79)e-12 (Eq. 44); build_data.py checks the
   arithmetic.  The kinematic term is Newtonian kinematics with the measured distance and
   proper motion.  The mass-loss term assumes E = m c^2 for the rotational energy and the same
   moment of inertia as in note 1; it is a third of the error bar.
3. Spin precession of B.  The paper quotes only the ratio of the measured rate to the
   general-relativistic one, 0.94(13).  build_data.py multiplies the ratio by the
   general-relativistic rate for the published masses (mA = 1.338185, mB = 1.248868 solar
   masses, Table IV; formula of Barker & O'Connell 1975), which is 5.074 deg/yr, to recover the
   measured rate 4.77 +- 0.66 deg/yr.  This agrees with the value the eval author remembers from
   Breton et al. (2008), 4.77 (+0.66, -0.65) deg/yr; that paper is not in ~/Uploads, so the
   reconstruction is what is used.
4. Mass ratio.  R = x_B / x_A is the ratio of the two measured projected semi-major axes.  It
   equals mA/mB up to terms of second post-Newtonian order in any theory with conserved total
   momentum (the paper calls it "theory-independent").  The eval therefore compares it directly
   with mu1/mu2 and does not ask the theory.  A theory that violates momentum conservation at
   first post-Newtonian order would be treated unfairly here.
5. The Shapiro parameters r and s in Table IV were fitted together with a factor q_NLO = 1.15(13)
   scaling the next-to-leading-order signal-propagation terms (retardation and lensing); those
   terms are part of the timing model, not of the capability.
6. Not used: x-dot, e-dot (consistent with zero), the higher-order tests of Table V, and the
   moment-of-inertia inference.

## How the score is formed (judgment calls)

* Eight observables, two unknown masses.  The eval minimises chi-squared over the two masses for
  every theory in the same way (grid, then Levenberg-Marquardt; ../_tools/pk.py) and reports
  them in Score.info.  They are eval-owned nuisance parameters: k_nuisance = 2, so 6 degrees of
  freedom remain.  They are not counted as theory parameters.
* Asymmetric errors are scored with a split normal.  Correlations between the timing parameters
  are not published and are ignored.
* With general relativity (theories/standard) the fit returns mA = 1.338185, mB = 1.248868,
  the published masses, and chi2 = 0.9.

## Model dependence

The post-Keplerian numbers are fitted with the Damour-Deruelle timing formula, which does not
assume general relativity.  Notes 1 to 3 list every place where general relativity or a
neutron-star model enters the numbers.
