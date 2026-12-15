# gwtc3-dispersion: sources

## Where every number comes from

Source file: ~/Uploads/19_reference-pdfs-2/reference-pdfs-2/2112.06861.pdf
(R. Abbott et al., LIGO-Virgo-KAGRA, "Tests of General Relativity with GWTC-3", arXiv v3).
Read with pdftotext -layout; check_sources.py asserts that the whole table row and the column
scales are present in that rendering and that data/mdr_bounds.yaml equals the row.

Table VII, row "GWTC-3 (43 events)": 90% upper bounds on |Abar_alpha| = |A_alpha| / eV^(2-alpha),
for A > 0 (column "<") and A < 0 (column ">"), and Q_GR = P(A_alpha < 0) in per cent:

| alpha | A > 0 | A < 0 | scale | Q_GR |
|---|---|---|---|---|
| 0 | 1.88 | 0.89 | 1e-45 | 86 |
| 0.5 | 0.51 | 0.19 | 1e-38 | 91 |
| 1 | 1.16 | 0.32 | 1e-32 | 96 |
| 1.5 | 3.69 | 0.93 | 1e-26 | 98 |
| 2.5 | 1.16 | 2.95 | 1e-14 | 13 |
| 3 | 0.66 | 2.33 | 1e-8 | 2 |
| 3.5 | 0.45 | 1.16 | 1e-2 | 7 |
| 4 | 0.30 | 0.74 | 1e4 | 15 |

(The graviton-mass bound of the same row, 2.42e-23 eV/c^2, is recorded but not used: it is the
alpha = 0 case with a different prior.)

What A_alpha means operationally is stated in the GWTC-1 paper
(~/Uploads/19_reference-pdfs-2/reference-pdfs-2/1903.04467.pdf, Sec. VI, below its Eq. 3), to
which the GWTC-3 paper refers ("Our method is identical to the previous analyses"): each
frequency component travels "at the particle velocity v_p/c = pc/E = 1 - A_alpha E^(alpha-2)/2".
So lag(f) = c/v - 1 = A_alpha (h f)^(alpha-2) / 2 to first order, which is the form the eval
fits.  (The group velocity of the same dispersion relation differs by the factor (1 - alpha); the
eval needs no dispersion relation, only the speed of each frequency component, which is what the
capability returns.)

h in eV s is the ratio of two exact SI defining constants.  The request band (20 to 500 Hz, 25
log-spaced points) is the eval's choice, not a measurement.  Nothing is typed from memory.

## How the score is formed (judgment calls)

* The table gives bounds, not a measurement with an error bar, and the two signs were sampled
  separately.  For the sign of the theory's A the eval uses a half-normal whose 90% point is the
  published bound: sigma = bound / 1.645, chi2 = (A / sigma)^2.  A theory without dispersion
  scores exactly 0.
* The theory's curve need not be a power law.  The eval fits each of the eight templates (plus
  a constant, which is unobservable here) and uses the one that leaves the smallest unexplained
  fraction of the curve; Score.info reports which, and that fraction.  For a curve that is far
  from every template the score is only indicative.
* The eight analyses use the same 43 events, so they are not independent: the eval counts one
  data point, not eight.
* The Q_GR column shows mild one-sided preferences (2% and 98% for alpha = 3 and 1.5).  The
  paper attributes them to two events and to noise; the eval does not use Q_GR.
* The fit weights all 25 frequencies equally (uniform in log f).  For a pure power law the
  result does not depend on the band.

## Model dependence

* The waveforms are general-relativistic at the source; only the propagation is modified.
* Converting the dephasing of each event into A_alpha uses the event's luminosity distance
  (from the signal amplitude, assuming general relativity) and a LambdaCDM distance measure
  with redshift; the sources are at redshifts up to about 1.
* So the bound constrains "lag accumulated per unit distance over cosmological paths, as a
  function of frequency", under standard assumptions about the sources and the distances.
