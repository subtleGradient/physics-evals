# asymptotic-safety

Asymptotically safe quantum gravity, scored on what it predicts for the evals of this repository.

## What is claimed

Gravity is a quantum field theory of the metric that is made predictive at high energy by an
interacting fixed point of its renormalization-group flow (Weinberg 1979; Reuter 1998), with no new
fields or dimensions. Far below the Planck scale the flow has left the fixed point and the theory is
general relativity.

Its one sharp prediction on this board (Shaposhnikov and Wetterich 2010): if the Standard Model holds
with no new physics up to the Planck scale, the gravitational fixed point sets the Higgs quartic
coupling to zero there, lambda(M_Planck) = 0, and the Higgs mass follows from the top mass and the
gauge couplings by the Standard Model's own running. The paper, two years before the discovery,
quoted about 126 GeV with an uncertainty of a few GeV.

## What is computed here

**Gravity, dynamics, Lorentz packs**: general relativity's answers, borrowed from `status-quo`
(`modules/gravity.py`, `modules/dynamics.py`, `modules/lorentz.py`) and flagged as borrowed. Nothing of
the fixed point is computed. These cells are identical to the status quo's and favour neither.

**Cosmology is answered with fitted inputs, on the same terms as the status quo.** General relativity
does not predict the cosmological constant, the matter density or the Hubble constant: the status quo
fits them and collects the cosmology pack. This row answers the cosmology pack with its classical
limit and the same fitted inputs as Lambda-CDM (copied from `status-quo` with their status words, and
charged to this row), borrowed from `status-quo` (`modules/cosmology.py`). **Nothing in those cells is a
prediction of asymptotic safety.** They are drawn as identical to the status quo's.

**`particle/higgs-mass`** (`modules/higgs.py`): the prediction is computed, not typed.

1. Couplings at the scale mu0 = m_t(m_t): v from G_F, g2 and g' from alpha, G_F and m_Z at tree level, g3
   from alpha_s(M_Z) by two-loop running, and the top Yukawa coupling from the top pole mass by the QCD
   relation through three loops.
2. Two-loop Standard-Model renormalization-group equations for g', g2, g3, y_t, lambda from mu0 to
   M_Planck = sqrt(hbar c^5/G) = 1.22e19 GeV.
3. lambda(mu0) is adjusted until lambda(M_Planck) = 0.
4. m_H = sqrt(2 lambda(mu0)) v, at tree level.

Result (`python3 theories/asymptotic-safety/derivations/higgs_report.py`):

    m_H = 128.1 +- 6.5 GeV
      matching of lambda (mu0/2 to 2 mu0)   6.4 GeV
      top mass (+- 0.31 GeV)                0.6 GeV
      alpha_s(M_Z) (+- 0.0009)              0.7 GeV
      boundary at the reduced Planck mass   0.02 GeV
    beta_lambda(M_Planck) = -5e-6

The measured value is 125.20 +- 0.11 GeV: the prediction is 2.9 GeV high, inside its own stated
uncertainty. On the board the strict verdict is FAIL (the measurement is good to 0.1 GeV, and the
central value is 24 of those away), with the note "within its own +-: PASS" and a vagueness of about
half: the stated uncertainty declines to predict half of the bits the measurement has. The second fixed-point statement, that the slope of lambda also vanishes at the Planck
scale, comes out of the same solution without being imposed (-5e-6, against -0.02 at the top mass).

## What is honest to claim

- The calculation here is **two-loop running with tree-level matching of the quartic coupling and no
  electroweak correction to the top Yukawa coupling**. The published state of the art (three-loop
  running, two-loop matching: Degrassi et al. 2012, Buttazzo et al. 2013) puts the Higgs mass for
  which lambda vanishes at the Planck scale near 128 to 129 GeV for today's top mass, with an
  uncertainty of about 1 GeV from theory and 1 GeV from the top mass; with those numbers the
  prediction is about two standard deviations above the measurement. **The strict FAIL on the board
  is the verdict on this truncated calculation's central value; a fair reading of the published
  prediction is "about two standard deviations high".**
  That the central value here lands close to the state-of-the-art one is partly luck: the matching
  terms left out are individually of the order of 1 to 2 GeV.
- The 6.4 GeV matching uncertainty is a scale variation by a factor of two each way, fixed before the
  number was looked at. It is probably conservative; it was not narrowed afterwards.
- The prediction is about as sensitive to the top mass as to anything (2 GeV per GeV). The top
  mass is read from the harness constant `m_t` and interpreted as the pole mass.
- The prediction needs the Standard Model to hold to the Planck scale. Any new particle coupled to
  the Higgs field in between changes it.
- The two-loop beta functions and the three-loop mass coefficient were typed from memory (the papers
  are not on this machine). Two checks were made, neither against the papers: the hypercharge terms
  agree between two normalizations, and `derivations/check_running.py` runs the couplings from their
  published values at the top mass to the Planck scale and lands on the published Planck-scale values
  (both sets recalled from memory) to 0.1% for the gauge and Yukawa couplings, with lambda(M_Planck) =
  -0.015 against -0.014 and the sign change of lambda near 5e9 GeV. They should still be checked
  against Buttazzo et al. (2013), Appendix, before the number is quoted.

## Out of scope, and why

- `particle/w-mass`: declined; the fixed-point condition says nothing about the W mass.
- Galaxies: not implemented; they need a recipe for dark-matter halos, which is phenomenology of the
  status quo and no part of this theory's limit.
- Atoms, nuclei, the other particle evals, matter: not implemented. The scenario adds nothing to the
  Standard Model at these scales. Later work in the same programme claims
  predictions for the top mass (about 171 GeV), the Abelian gauge coupling and the number of fermion
  generations; there is no eval for these, and they are on the wish list
  ([docs/WISHLIST_alternatives.md](../../docs/WISHLIST_alternatives.md)).

## References

Cited from memory; none is on this machine.

- M. Shaposhnikov and C. Wetterich, Phys. Lett. B 683, 196 (2010), arXiv:0912.0208.
- S. Weinberg, in *General Relativity: An Einstein Centenary Survey*, Cambridge University Press (1979).
- M. Reuter, Phys. Rev. D 57, 971 (1998).
- G. Degrassi et al., JHEP 08 (2012) 098, arXiv:1205.6497.
- D. Buttazzo et al., JHEP 12 (2013) 089, arXiv:1307.3536.
- N. Gray, D. J. Broadhurst, W. Grafe and K. Schilcher, Z. Phys. C 48, 673 (1990).
- K. G. Chetyrkin and M. Steinhauser, Nucl. Phys. B 573, 617 (2000); K. Melnikov and T. van Ritbergen, Phys. Lett. B 482, 99 (2000).

## The printed prediction, now with its page (version 0.3)

The source paper is now on this machine
(`~/Uploads/04a_arxiv-quantum-gravity-programs/asymptotic-safety/src__0912.0208.pdf`). It prints, in 2009, three
years before the discovery: "mH = mmin = 126 GeV, with only a few GeV uncertainty" (abstract), and as a formula
(Eq. 12, p.4)

    m_min = [126.3 + (m_t - 171.2)/2.1 x 4.1 - (alpha_s - 0.1176)/0.002 x 1.5] GeV,   theoretical uncertainty +-2.2 GeV.

With today's inputs (m_t = 172.56 GeV, alpha_s = 0.1180) the formula gives 128.7 +- 2.2 GeV: 1.6 of its own standard
deviations above the measured 125.20 GeV. The row's own two-loop calculation gives 128.1 +- 6.5 GeV
(`modules/higgs.py`, unchanged). The two agree to 0.6 GeV; the row keeps its own number and its own, wider
uncertainty, because that is what was computed here. **It was a prediction**, unlike the 2012 revision of the
noncommutative-geometry scheme; and it moved with the top mass: at the 171.2 GeV of 2009 it read 126.3 GeV.

The strong coupling parameter `alpha_s_mz` is no longer from memory: 0.1180 +- 0.0009 is the PDG 2025 average typed
with its page in `data/pdg-rpp-typed/gauge_couplings_mz.yaml`. The two-loop beta functions and the three-loop
pole-mass coefficient in `modules/higgs.py` are still from memory and unchecked: none of the folder's papers
prints them.

`theory.yaml` now carries `invokes` and `stances` with pages. Sharp statements and whether they are scored:

| statement | source | scored? |
|---|---|---|
| the Higgs mass is the lowest value for which the quartic coupling stays non-negative up to the Planck scale: 126 GeV | arXiv:0912.0208 p.1 and Eq. (12) | yes, `particle/higgs-mass` |
| gravity has an ultraviolet fixed point with a finite number of relevant directions | hep-th/9605030; arXiv:1810.07615 | no eval; and the critique arXiv:1911.02967 argues that the running of G and Lambda on which it rests "are not realized in the real world" (abstract) |

**Quantum pack.** The foundations evals (Bell, GHZ, Leggett, delayed choice) are now answered by quantum
mechanics' module, borrowed from `status-quo` and flagged, on the same rule that gave the row general
relativity's cells. Nothing there is a prediction of asymptotic safety.

## Changelog

- 0.3 (2026-12-15): the source paper's printed prediction and formula cited by page; `alpha_s_mz` tied to the typed
  PDG value; `invokes` and `stances` with page citations; the foundations evals of the quantum pack borrowed
  from `status-quo` (`modules/quantum_foundations.py`) and flagged.
