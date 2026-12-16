# particle/alpha-s-jets

**What is asked.** The same question as `particle/alpha-s-running` (the strong coupling at a given
scale, observable `qcd.alpha_s_running`), of twenty extractions that eval does not use. Every theory
that answers the older eval is tested here with no new code.

| case | split | points | scale, GeV | what was measured |
|---|---|---|---|---|
| crystal-ball-1991-upsilon | holdout | 1 | 1.48 | photon spectrum of Υ(1S) → γ + hadrons (γgg against ggg) |
| cleo-1997-upsilon | holdout | 1 | 9.46 | the same decay, scale set at the Υ mass |
| h1-1999-dis-jet-rates | holdout | 4 | 7.3 to 35.7 | (2+1)-jet rates in electron-proton scattering |
| zeus-2007-dis-jets | dev | 6 | 8.9 to 41.2 | inclusive jet cross sections in electron-proton scattering |
| delphi-1996-z | dev | 1 | 91.2 | three-jet and photon + two-jet events at the Z |
| cms-2015-three-jet-mass | holdout | 7 | 362 to 1403 | three-jet mass spectrum in proton-proton collisions at 7 TeV |

**Why these data.** They are the owner's upload `03_hepdata-gluons-jets-alphas`: the coupling as jets
and gluonic decays give it, over three orders of magnitude in scale, from six experiments between 1991
and 2015. None of the analyses is in `particle/alpha-s-running`.

**Selection rule, fixed before any theory was run.** Every table of the upload that quotes α_s at a
stated scale, one table per analysis. Left out: values that exist only as extrapolations to M_Z (CMS
2013, H1 1998, ZEUS 2004); tables with no scale value (ZEUS 1995 gives bins of Q² only; the ARGUS 1987
record's energy field, 5.0 GeV, does not fit the Λ printed beside its α_s); analyses whose events
are already counted by another eval (JADE 1980 and 1982, L3 1990, OPAL 1991, ALEPH 1997, OPAL 2001).

**Error model.** The one of `particle/alpha-s-running`: published components in quadrature, asymmetric
errors as the mean of the two sides; theory-type errors common within CMS 2015 (scale, PDF) and ZEUS
2007 (second systematic); nothing correlated between analyses. PASS for p ≥ 0.0027.

**What is theory-laden.** All of it: each number is the QCD parameter that makes a QCD calculation fit.
The Υ-decay numbers rest on first-order calculations of 1991 and 1997 and on a model of the photon
spectrum; the two analyses of the same decay quote different scales. The eval keeps them because the
selection rule says so and because dropping them would favour the status quo: the author could see
that the Crystal Ball value (0.25 ± 0.02 at 1.48 GeV) is well below what a coupling fitted at the Z
runs to.

**Who answers.** Every row with `qcd.alpha_s_running`: the status quo (two-loop running, α_s(M_Z)
fitted on the other eval, so all of this is out of sample), `sm-lowest-order` (one loop),
`fixed-coupling-gluons` (a constant), and whatever borrows them.

**Known weaknesses.** Scales are conventions of each analysis. Correlations inside H1 1999 are ignored.
The two Υ points are one decay analysed twice by different experiments with different scale choices.
