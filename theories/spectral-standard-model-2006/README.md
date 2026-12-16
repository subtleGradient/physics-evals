# spectral-standard-model-2006

The Higgs-mass and top-mass predictions of the noncommutative-geometry ("spectral") Standard Model, as computed
by Chamseddine, Connes and Marcolli in 2006. Sources in `~/Uploads/01c_arxiv-outsider-toes/noncommutative-geometry-sm/`:
arXiv:hep-th/0610241 (the prediction), arXiv:1208.1030 (the authors' retraction and repair), arXiv:0808.0534 (the
Tevatron exclusion at 170 GeV). Page numbers are of those PDFs.

## What is claimed

Space-time is the product of a four-manifold and a finite noncommutative space, and the Lagrangian of the Standard
Model with neutrino mixing, coupled to gravity, is the spectral action of one Dirac operator on it (abstract). The
action holds at one scale Lambda, and there it relates couplings that the Standard Model leaves free (pp. 4, 37-38 and 52-58):

- the gauge couplings as in SU(5): g3^2 = g2^2 = (5/3) g1^2;
- the Higgs quartic coupling: lambda~(Lambda) = g3^2 b / a^2 (Eq. 5.6), which is (4/3) pi alpha_3 if the top Yukawa
  dominates and pi alpha_3 if the tau neutrino has an equally large one;
- the Yukawa couplings: Y2 = 4 g^2 (Eq. 5.26), which is y_t = (2 / sqrt 3) g, or y_t = g with the tau neutrino.

Run down to the Z mass through a "big desert" with one-loop equations, the paper obtains "a Higgs mass of the order
of 170 GeV" (p. 55), "around 168 GeV" with the tau neutrino (p. 56), and a top Yukawa coupling of 1.102, or 1.04
with the tau neutrino, "which yields an acceptable value for the top quark mass" (p. 59), in units of 173.683 GeV.

## What is computed here

`modules/spectral_action.py` integrates the equations as printed (5.2, 5.9, 5.13, 5.14) from the printed
couplings at the Z mass (5.4) and the printed scale 1e17 GeV. `derivations/reproduce.py` prints the result next to
the paper's numbers:

| quantity | here | paper |
|---|---|---|
| g2(Lambda) | 0.5167 | 0.517 |
| y_t(Lambda), top only | 0.5966 | 0.597 |
| lambda(Lambda), top only | 0.3564 | 0.356 |
| y_t(M_Z), top only | 1.1024 | 1.102 |
| y_t(M_Z), with tau neutrino | 1.0493 | 1.04 |
| lambda(M_Z), top only, the model's own y_t | 0.3045 | 0.241 |
| lambda(M_Z), top only, y_t(M_Z) = 1.00 | 0.2413 | 0.241 |
| m_H, top only, y_t(M_Z) = 1.00 | 171.4 GeV | "of the order of 170" |
| m_H, with tau neutrino, y_t(M_Z) = 1.00 | 169.1 GeV | "around 168" |
| m_H, with tau neutrino, the model's own y_t | 179.2 GeV | not printed |

**A finding of the reproduction.** The printed Higgs mass comes out only if the top Yukawa coupling in Eq. (5.13)
is the measured one (1.00 at the Z mass in the paper's units), not the one the model's own boundary condition
gives. The paper does not say which it used (`derivations/variants.py` scans the possibilities). With the model's
own coupling the same equations give 179 to 193 GeV. The row answers the Higgs mass as the paper computed it
(169.1 GeV) and states the difference from the self-contained calculation (10 GeV) as its uncertainty. The value
1.00 is a declared parameter; it is the measured top mass in disguise, and it enters the Higgs answer only.

The top mass is answered from the boundary condition with the tau neutrino: 183.1 GeV (the paper's 1.04 x 173.683
is 180.6; the difference is the third digit of y_t(M_Z) and the value of v, taken here as 2 M_W / g2(M_Z) from the
harness's W mass). Stated uncertainty: the difference from the top-only case, 9.3 GeV.

## Results (run of 2026-12-15, no probes)

| eval | answer | measured (PDG 2025, from the eval) | strict verdict |
|---|---|---|---|
| particle/higgs-mass | 169.1 +- 10.1 GeV | 125.20 +- 0.11 | FAIL; within its own +-: FAIL (4.3 of its own sigma) |
| particle/top-mass | 183.1 +- 9.3 GeV | 172.56 +- 0.31 | FAIL; within its own +-: PASS (1.1 of its own sigma, vagueness 49%) |
| particle/gauge-coupling-unification | alpha_s(M_Z) = 0.071 | see the eval | FAIL, 66 sigma (our arithmetic, flagged `implied`) |

The third line is the relation g3^2 = g2^2 = (5/3) g1^2 alone, run with the printed one-loop equation (5.3): the strong
coupling that it requires at the Z mass, given the other two. The paper does not print this number; it says that
"the predicted unification of the coupling constants does not hold exactly" and shows the three lines missing each
other (p. 53, Figure 1). The cell puts a number on that sentence. It is minimal SU(5)'s failure (`theories/su5-gut`
gets 0.074 at two loops).

## What is honest to claim, and what is not

- The Higgs mass was a real prediction, made six years before the measurement, and it failed. The authors said so:
  the 2012 paper "invalidates our previous prediction of Higgs mass in the range 160-180 GeV" (1208.1030,
  abstract). The Tevatron had excluded 170 GeV at 95% confidence in 2008 (0808.0534, abstract).
- The 2012 repair is not scored. It adds the real scalar field sigma, "already present in the spectral model and
  ... wrongly neglected", and finds that a Higgs mass of about 125.5 GeV "is reached" along a curve in the plane of
  a free parameter n and the unification scale (1208.1030, p. 8). That accommodates the measured
  mass; it does not predict it. Under the rules of this board it would be a parameter fitted to
  `particle/higgs-mass` and a cell that cannot fail.
- The top mass was not a prediction in time (the top was found in 1995) and the paper claims only "an acceptable
  value". It is 6% high by the strict test and inside the spread of the authors' own two cases.
- Not covered by the stated uncertainties: two-loop running; the difference between y_t(M_Z) v / sqrt 2 and a pole
  mass (a QCD correction of several per cent, known from the Standard Model, which the paper does not apply); and
  the failure of the three gauge couplings to meet, which the authors acknowledge (p. 53) and which makes "the
  coupling at Lambda" ambiguous at the level of several per cent.
- The model contains the Standard Model and Einstein gravity (plus fixed higher-curvature terms) by construction.
  It does not compute their predictions differently, so a row that borrowed the status quo's modules would show
  consistency and nothing else. The row does not borrow them; those evals are out of scope here.

## The measurement that would decide it

The one it named has been made. What remains testable in the papers here is the "big desert": any new particle
below about 1e17 GeV other than the singlet scalar contradicts the running the model relies on; and the singlet
scalar itself, for which the 2012 paper gives no mass.
