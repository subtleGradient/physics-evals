# geiger-nuttall-law

A calibration row built here: one straight line, log₁₀ T½ = slope · Z_d/√Q + intercept, for every
even-even alpha emitter. Two numbers fitted on the dev split of `radiation/alpha-decay-half-lives`
(`derivations/fit_line.py`); no mechanism.

It is not what Geiger and Nuttall wrote in 1911. Their relation was between the decay constant and
the range of the alpha particles within one radioactive series. One line for all elements is cruder,
and the fit shows it: the residual scatter on the dev split is 2.5 in log₁₀, a factor of 300,
against 0.36 for Gamow's formula with one fitted radius (`theories/status-quo/modules/alpha_decay.py`).
The intercept of the true relation depends on the nuclear charge; a row with one line per element
would do better and would carry some forty fitted numbers.

**Numbers** are in `evals/radiation/alpha-decay-half-lives/README.md`.
