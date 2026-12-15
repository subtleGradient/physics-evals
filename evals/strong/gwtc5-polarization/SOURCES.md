# gwtc5-polarization: sources

## Where every number comes from

data/pol_log10_bayes_factors.json is written by extract.py from

    ~/Uploads/33_lvk-tests-of-gr-polarization/GWTC-5.0_TGR_zenodo21454847/POL.tar.gz

(the polarization part of the data release of "GWTC-5.0: Tests of General Relativity", Zenodo
record 21454847).  The three member files POL/pre_o4a_pol_log_bayes_factor.json,
POL/o4a_pol_log_bayes_factor.json and POL/o4b_pol_log_bayes_factor.json are copied verbatim
under the keys pre_o4a, o4a, o4b.  Each holds log10 Bayes factors ("log_bayes_factor") and their
numerical errors ("log_bayes_factor_err") for six hypotheses about the polarization content of
the signals, each against the pure-tensor hypothesis T: S (scalar only), V (vector only), VS,
TS, TV, TVS.  That the logarithm is base 10 is stated in the release's POL/summary.py
("Load and combine the log10 Bayes factors") and on its figure axis.

The eval sums the three epochs, as the release's own summary.py does.  extract.py checks the
sums against the release's POL/pol_macro.tex:

| hypothesis | sum of log10 B(X/T) | error |
|---|---|---|
| S | -19.50 | 0.73 |
| V | -6.39 | 0.72 |
| VS | -6.03 | 0.72 |
| TS | +0.01 | 0.71 |
| TV | +0.91 | 0.71 |
| TVS | +0.35 | 0.71 |

Nothing in this eval is typed from memory.

## Caveats about the data

* The release wraps every number in an "\unreviewed{}" macro: these are the collaboration's
  numbers before final internal review.
* The analysis is the null-stream method: it tests which antenna patterns the signals are
  consistent with.  It is independent of waveform models, but assumes the sky position of each
  event and Gaussian detector noise.  Events seen by two detectors carry little information;
  the result is dominated by three-detector events.
* The mixed hypotheses have free relative amplitudes.  The data do not distinguish them from
  pure tensor (|log10 B| < 1): a tensor signal with some admixture is not excluded.

## How the score is formed (judgment calls; this is why the eval is 'provisional')

A theory answers with strain-power fractions (f_T, f_V, f_S), normalised by the eval.

    chi2 = -2 ln(10) [ f_V log10 B(V/T) + f_S log10 B(S/T) ],  floored at 0;  one data point.

1. Pure theories.  -2 ln B is the usual Gaussian equivalent of a likelihood ratio.  The
   hypotheses T, V, S have the same number of free parameters, so no Occam factor separates
   them.  Pure scalar: chi2 = 89.8 (9.5 sigma); pure vector: chi2 = 29.4 (5.4 sigma); pure
   tensor: 0.  These three verdicts use only published numbers.
2. Mixtures.  The release does not say how a theory with a definite mixture would fare.  The
   eval interpolates linearly in the non-tensor power fractions.  Reason: the null-stream
   statistic is quadratic in the strain, so a signal component that the theory predicts and the
   data do not contain costs evidence in proportion to its power.  This is an approximation of
   unknown accuracy (the true penalty depends on the events' sky positions and signal-to-noise
   ratios).  It is conservative in one direction only: it never lets a mostly non-tensor theory
   pass.  A theory with a small non-tensor admixture (a few per cent) passes; one with tens of
   per cent fails, although the release's TS / TV / TVS Bayes factors by themselves would not
   exclude it.  Anyone who needs that regime should replace the interpolation by a reanalysis.
3. The numerical errors of the Bayes factors (0.7 dex) are not propagated; they change chi2 of
   the pure-scalar and pure-vector cases by +-3.3 and leave both far outside the pass region.
4. The noise control (uniform random fractions) fails at 4 sigma or more in every seed; with a
   rule that only asked "is a tensor part present" it would pass, which is why that simpler rule
   was not used.

## Context (not used in the score)

~/Uploads/35_reference-pdfs-3/1709.09660_GW170814-three-detector-polarization.pdf (Abbott et
al., PRL 119, 141101): the first three-detector event; "Bayes' factors of more than 200 and 1000
in favor of the purely tensor polarization against purely vector and purely scalar".  GW170814
predates O4a and is presumably among the pre-O4a events of the release, so it is not added again.
