# fixed-coupling-gluons (historical, known wrong)

**What it is.** The strong coupling is one number, the same at every energy. The jet experiments at
PETRA and LEP named this hypothesis in order to exclude it (JADE 1988 and OPAL 1990 abstracts, stored
in the HEPData records under `~/Uploads/03_hepdata-gluons-jets-alphas/`). It is a row because the
evals of the running coupling need something that does not run.

**Postulated.** That the coupling does not depend on energy.

**Fitted.** The value of the constant, 0.1104, on the dev split of `particle/alpha-s-running`
(`derivations/fit_constant_coupling.py`; chi2 = 62.7 for eight points, so it already fails where it was fitted).

**Derived.** `collider.three_jet_fraction`: the fraction of three-jet events at a fixed jet resolution
is the same at every energy, so the answer is the reference measurement handed in by the eval.

**Out of scope.** `qcd.colour_factors` (the hypothesis is not about the gauge group), and every eval
outside the two above.

**Borrowed.** Nothing.
