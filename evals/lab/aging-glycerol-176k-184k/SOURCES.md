# aging-glycerol-176k-184k: sources

Every number in data/ is copied from, or computed by extract.py from, one archive of the
Roskilde University "Glass and Time" data repository (glass.ruc.dk/data). Nothing was typed in.
Rerun with `python3 extract.py` inside this directory.

## Files

Archive: ~/Uploads/05b_cavitation-glass-qcd-nuclear-datasets/data2/glass-rheology/roskilde_JCP150_044501_2019_glycerol_aging.zip
(sha256 9cc0d1f9...00a152), members JCP_150_044501_2019_data/glycerol_<T_start>_to_<T_end>K_imeps_averaged.txt
for the eight jumps 176->180, 178->180, 184->180, 180->176, 184->176, 180->184, 176->184, 180->178 K
(105 time samples each, from 29 s to between 3e5 and 1.4e6 s), and their headers.

Publication, as named in ReadMe.txt: L. A. Roed, T. Hecksher, J. C. Dyre and K. Niss,
"Generalized single-parameter aging tests and their application to glycerol", J. Chem. Phys.
150, 044501 (2019). The paper is not in ~/Uploads; only the archive was read. The "averaged"
files are the authors' own reduction of the raw files in the same archive ("averaged as
described in the paper"); the raw files were not used.

This eval uses the jumps that end at 176 K (180->176 reference, 184->176 target) and at 184 K (180->184 reference, 176->184 target).

## What the columns are

Header of each file: "X (measured property): log[-epsilon''(f=0.1Hz)]", "End temperature",
"Delta T", "Delta X(0)", then two columns, time in seconds and a value.

* The second column is -epsilon'' itself, not its logarithm: its decimal logarithm runs from
  -0.7 to 0.5 as on the axis of Data_fig_averaged.png in the archive, and the differences of
  the long-time values of log10(column) between start and end temperature reproduce the
  header's "Delta X(0)" to three digits (for example 180->184 K: -0.128 - 0.492 = -0.620
  against the header's -0.6204). So X = log10(second column).
* "Delta X(0)" is therefore the whole equilibrium change of X between start and end
  temperature, X_eq(start) - X_eq(end). It is used as given, as the amplitude dX.
* "Delta T" in the header is start minus end; the capability input dT is end minus start.

## Reductions (extract.py)

* X_eq of each curve: mean of its last 5 samples. R(t) = (X(t) - X_eq)/Delta X(0). The first
  sample (29 s) already has R between 0.48 and 0.67: part of the change happens faster than
  the first observation.
* Reference for an end temperature: the jump to it with the smallest |Delta X(0)|. Its curve
  (data/jumps.tsv, role "reference", samples with R >= 0.02, made monotone by a running
  minimum) is handed to the theory.
* Scored levels (data/pairs.tsv): 15 values of R, evenly spaced from the largest R that both
  curves still have at 10 times their first sample time (about 290 s) down to 0.05. The datum
  is ln of the time at which the target curve crosses the level (linear interpolation of ln t
  in R between samples). The first decade in time is left out because nothing is known about
  either curve before its first sample, and a theory must integrate over that gap.
* slope_target, slope_reference: |dR/dln t| of the two measured curves at each level, used
  only to convert uncertainties in R into uncertainties in ln t.

## data/error_model.json

The archive gives no uncertainties. Two are estimated from the data, over all eight jumps:

* sigma_X_eq = 0.0024: pooled standard deviation of X_eq among jumps that end at the same
  temperature (180 K: three jumps within 0.0005; 184 K: two within 0.001; 176 K: two that
  differ by 0.0067). An error in X_eq moves all R of a curve by sigma_X_eq/|dX| and is fully
  correlated along the curve; the eval builds the covariance accordingly, for the target and
  for the reference curve (the reference term is shared by targets with the same reference).
* sigma_X_noise = 0.0003: rms deviation of a sample from the chord of its two neighbours in
  ln t. Uncorrelated.

Not included: the temperature steps are equal to within 1 mK of nominal in the headers and
the end temperatures of jumps to the same temperature agree within 1 mK, which changes the
relaxation time by about 0.1 %; the time for the cell to reach the new temperature is not
stated in the archive and matters only at times left out of the score.

## Model dependence and judgment calls

* No theory enters the data. The normalisation by the whole equilibrium change (rather than
  by the unknown value just after the step) is the archive's convention and is stated in the
  capability.
* The error of the reference curve is propagated with the reference curve's own slope, which
  is exact for the linear-response answer and a fair approximation otherwise.
* The choice of 15 levels and of the factor 10 in time were made before any theory was
  scored. With the covariance as built, adding levels adds little information.

## What the evals found when written (2026-12-15)

Linear response (same R(t) for every jump; newton): distance 28 (180 K) and 41 (176/184 K).
Tool-Narayanaswamy single-parameter aging with its one constant fitted on the 180 K jumps
(standard): distance 4.1 there and 5.9 on the 176/184 K jumps, that is, times right to
10-35 %, where the data are good to 3-10 %. A linear instantaneous term in the temperature
step (tried offline) lowers chi2 by about a third and does not change the verdict. Both evals
therefore have reference: null: the accepted description is an approximation, and no theory
here reproduces aging at the precision of these data.

## binyamin-at

Makes no prediction: the manuscripts contain no statement about physical aging.
