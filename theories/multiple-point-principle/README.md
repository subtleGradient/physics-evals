# multiple-point-principle

Froggatt and Nielsen's multiple-point principle: the top and Higgs masses from two conditions on
the Higgs potential at the Planck scale.

## What is claimed

The effective potential of the Standard Model's Higgs field has two minima of the same depth: the
one we live in and another at a field value near the Planck scale (Froggatt and Nielsen 1996). For
so large a field value this is the statement that the quartic coupling and its slope both vanish
at the Planck scale,

    lambda(M_Planck) = 0,      beta_lambda(M_Planck) = 0.

Two conditions fix two couplings, the top Yukawa and the Higgs quartic, in terms of the gauge
couplings. The paper's title gave the result: a top mass of 173 +- 5 GeV and a Higgs mass of 135 +- 9
GeV, sixteen years before the Higgs boson was found (the top quark had just been found, at 176 +- 8 and
199 +- 30 GeV; numbers from memory). The asymptotic-safety scenario of Shaposhnikov and Wetterich
(2010) leads to the same two conditions; the row `asymptotic-safety` uses the first one with the
measured top mass.

## What is computed here

Neither mass is an input: the theory consumes neither `m_t` nor `m_H`. `modules/criticality.py`
varies the top mass until the routine of `theories/asymptotic-safety/modules/higgs.py` (borrowed and
declared; it imposes lambda(M_Planck) = 0 for a given top mass, with two-loop running and tree-level
matching) also returns a vanishing slope.

    python3 theories/multiple-point-principle/derivations/report.py
    m_t = 172.45 +- 1.69 GeV      (alpha_s 0.54, boundary at the reduced Planck mass 1.45, last QCD term 0.49, electroweak matching 0.47)
    m_H = 127.85 +- 7.19 GeV      (matching of lambda 6.40, boundary 2.94, top matching 1.39, alpha_s 0.37)

Measured: 172.56 +- 0.31 GeV and 125.20 +- 0.11 GeV.

## What is honest to claim

- **The top mass agreeing to 0.1 GeV is a coincidence of this truncation and must not be read as
  precision.** The calculation's own uncertainty is 1.7 GeV. The state-of-the-art calculation
  (three-loop running, two-loop matching; Buttazzo et al. 2013) puts the top mass for which both
  conditions hold at the Planck scale near 171 GeV, about 1.5 GeV below the measurement (recalled from
  memory), and the Higgs mass near 126 to 129 GeV. The tree-level matching used here happens to
  shift the answer by about that much in the favourable direction.
- Checked for a leak because it looked too good: the theory reads c, hbar, G, alpha, G_F, m_Z and
  alpha_s(M_Z), none of which contains the top mass; the answer does not depend on the bracket of
  the root search; and moving the boundary to the reduced Planck mass moves it by 1.45 GeV, which is
  in the stated uncertainty.
- "The Planck scale" is not sharp. The reduced Planck mass is as good a choice and is the largest
  single term in the top mass's uncertainty.
- The Higgs cell is a strict FAIL (2.7 GeV from a measurement good to 0.1 GeV) and passes within its
  own uncertainty of 7 GeV, like the corresponding cell of `asymptotic-safety`, whose caveats apply.
- The prediction needs the Standard Model to hold, with nothing new, up to the Planck scale.
- The eval `particle/top-mass` was added by the same hand on the same day; see its README.

## Borrowed

The whole calculation (beta functions, matching, root search for lambda) is
`theories/asymptotic-safety/modules/higgs.py`. This row adds the second condition and removes the
top mass from the inputs.

## Out of scope

Everything else.

## References

Cited from memory; none is on this machine.

- C. D. Froggatt and H. B. Nielsen, Phys. Lett. B 368, 96 (1996), arXiv:hep-ph/9511371.
- M. Shaposhnikov and C. Wetterich, Phys. Lett. B 683, 196 (2010), arXiv:0912.0208.
- D. Buttazzo et al., JHEP 12 (2013) 089, arXiv:1307.3536.

## Changelog

- 0.2 (2026-12-15): `invokes` and `stances` added; the Shaposhnikov-Wetterich paper it refers to is now on this machine (see theories/asymptotic-safety for its page references).
