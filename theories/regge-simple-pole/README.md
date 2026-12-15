# regge-simple-pole

Total cross sections as the exchange of simple Regge poles, in the form
Donnachie and Landshoff gave it in 1992:

    σ(s) = X s^ε + Y s^(−η)        Y_pp ≠ Y_p̄p, everything else common

**Status.** An alternative to the log² (Froissart-saturating) parametrization
that the PDG fits use and that `status-quo` implements. Neither is derived from
QCD. Both are fits; they differ in how the cross section is assumed to grow.

**Parameters.** Five, all fitted on the dev split (√s < 1 TeV) of
`particle/total-cross-section-pp`; see [derivations/README.md](derivations/README.md).

**What the eval shows (2026-12-15).** On the dev split the two forms are close
(χ² 178 against 134 for 151 points). Extrapolated to the LHC, this form predicts
93 mb at 13 TeV where TOTEM measured 110.6 ± 3.4, and fails the holdout. The
failure is specific to the *five-parameter* form with one common meson exponent:
see the eval's README for the six-parameter variant, which does not fail.

**Answers** `collider.total_cross_section` for pp and p̄p; nothing else.
