# susy-mssm

The minimal supersymmetric standard model (MSSM), scored on the one number of this board that
supersymmetry constrains: the mass of the light Higgs boson.

## What is claimed

Every particle of the Standard Model has a partner of the other statistics, and there are two Higgs
doublets. Supersymmetry fixes the quartic coupling of the Higgs potential to (g^2 + g'^2)/8, so the
mass of the lightest Higgs boson is not a free parameter as it is in the Standard Model:

- at tree level, m_h <= m_Z |cos 2 beta| (the row [susy-mssm-tree](../susy-mssm-tree/));
- with the loop of top quarks and stops, m_h can reach about 135 GeV and not more, for stops up to a few TeV.

Before 2012 this was quoted as a prediction: the Higgs boson is light, below about 135 GeV.

## What is computed here

`modules/higgs.py` evaluates the leading one-loop formula in the decoupling limit,

    m_h^2 = m_Z^2 cos^2(2 beta) + [3 G_F m_t^4/(sqrt(2) pi^2)] [ln(M_S^2/m_t^2) + (X_t^2/M_S^2)(1 - X_t^2/(12 M_S^2))],

at a declared benchmark (tan beta = 10, stop mass scale M_S = 1 TeV) with the running top mass, for no
stop mixing and for maximal mixing. The answer is the midpoint; the stated uncertainty is half the
spread, in quadrature with the shift when the pole mass is used (the size of the two-loop terms).

    python3 theories/susy-mssm/derivations/higgs_report.py
    m_h = 131.8 +- 12.2 GeV      (no mixing 121.2, maximal mixing 142.3; tree-level bound 89.4)

The measured value is 125.20 +- 0.11 GeV.

## Gauge-coupling unification

With one more postulate, that the three gauge couplings are one coupling at high energy, the MSSM's
particle content fixes alpha_s(M_Z) from alpha and the weak mixing angle. `modules/unification.py`
runs the three couplings at two loops (gauge terms only), with the Standard Model's content below the
superpartner scale and the MSSM's above it, all superpartners at the same declared 1 TeV:

    python3 theories/susy-mssm/derivations/unification_report.py
    M_S =   91.2 GeV:  alpha_s(M_Z) = 0.1298 at two loops, 0.1166 at one loop
    M_S =   1000 GeV:  alpha_s(M_Z) = 0.1209 at two loops, 0.1100 at one loop;  couplings meet at 1.5e16 GeV
    M_S =  10000 GeV:  alpha_s(M_Z) = 0.1135 at two loops, 0.1042 at one loop

**The verdict depends on the undetermined superpartner scale: alpha_s = 0.1252 / 0.1209 / 0.1173 /
0.1135 for M_S = 0.3 / 1 / 3 / 10 TeV; the benchmark 1 TeV was fixed before the eval existed.**

The answer is 0.1209 +- 0.0055 (half the difference between the two orders) against a measured
0.1180 +- 0.0009. The strict verdict on `particle/gauge-coupling-unification` is TENSION (3.2 standard
deviations of the measurement's error); within the stated uncertainty it passes. The same
calculation with the Standard Model's content alone gives 0.074 (row `su5-gut`). What is honest to
say: the couplings meet to within 3% in alpha_s, which the Standard Model misses by 40%; the
residual depends on the superpartner scale (0.004 per factor of three) and on particles at the
unification scale, neither of which the model fixes; unification is an extra hypothesis; and the
1 TeV benchmark was declared for the Higgs-mass cell before this eval existed, by someone who knew
both answers.

## What is honest to claim

- **The model predicts a range, not a number.** tan beta, the stop masses and their mixing are free.
  The strict verdict on the board is FAIL, because the midpoint of a 24 GeV range is not the
  measurement; the line "within its own +-: PASS" with a large vagueness is the fair reading: the
  measured mass is inside the range the model allowed, and the model would have been excluded by a
  Higgs boson at 150 GeV.
- The leading one-loop formula overestimates. The published two- and three-loop calculations give
  about 115 GeV without mixing and about 130 GeV with maximal mixing at M_S = 1 TeV (numbers from
  memory), so the measured 125 GeV needs either large mixing or stops of several TeV. This
  implementation's range is shifted up by 5 to 10 GeV relative to those and its own sigma covers it.
- The benchmark was not chosen by looking at the answer: 1 TeV and tan beta = 10 are the round
  numbers of the pre-LHC literature. The script prints the table for other stop masses.
- **The board is lopsided in this theory's favour.** The tests on which the MSSM is in difficulty are
  not here: no superpartner has been found at the LHC (gluinos excluded to about 2.3 TeV and stops to
  about 1.2 TeV in simplified models, from memory), no dark-matter particle in direct detection, no
  electric dipole moment. Those need evals; see
  [docs/WISHLIST_alternatives.md](../../docs/WISHLIST_alternatives.md). Supersymmetric unification also
  predicts proton decay through dimension-five operators, which constrains the minimal models hard; no eval.

## Out of scope

Everything except the Higgs mass and the unification relation. In the decoupling limit with heavy superpartners the MSSM's
answers to the other particle evals are the Standard Model's up to loop corrections that are not
computed here; they are not borrowed, to keep the row to what the model adds. `particle/w-mass` is
declined for the same reason. Gravity is not part of the model.

## References

Cited from memory; none is on this machine.

- Y. Okada, M. Yamaguchi and T. Yanagida, Prog. Theor. Phys. 85, 1 (1991).
- J. Ellis, G. Ridolfi and F. Zwirner, Phys. Lett. B 257, 83 (1991).
- H. E. Haber and R. Hempfling, Phys. Rev. Lett. 66, 1815 (1991).
- M. Carena, S. Heinemeyer, C. E. M. Wagner and G. Weiglein, Eur. Phys. J. C 26, 601 (2003).
