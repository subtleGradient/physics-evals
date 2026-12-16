# su5-gut

Minimal SU(5) grand unification with the Standard Model's particle content: a historical row, the
famous miss of gauge-coupling unification.

## What is claimed

The three gauge groups of the Standard Model are subgroups of one simple group, SU(5) (Georgi and
Glashow 1974). Above the scale where SU(5) breaks there is one coupling. Below it the three couplings
run apart, each at a rate fixed by the particles that carry its charge (Georgi, Quinn and Weinberg
1974). With no new particles between the Z mass and the unification scale, two measured couplings
fix the third. The model also predicts that the proton decays.

## What is computed here

`modules/unification.py` integrates the two-loop renormalization-group equations of the three gauge
couplings with the Standard Model's content from the Z mass upward, and finds the alpha_s(M_Z) for
which all three meet, given the eval's 1/alpha and sin^2(theta_W):

    python3 theories/su5-gut/derivations/unification_report.py
    alpha_s(M_Z) = 0.0738 at two loops, 0.0711 at one loop;  the couplings meet at 1.1e13 GeV

The measured value is 0.1180 +- 0.0009. The stated uncertainty, half the difference between the two
orders (0.0013), does not come near the gap: `particle/gauge-coupling-unification` FAILS. Put the
other way round, as it was in the 1970s and 80s: from alpha and alpha_s the model predicts
sin^2(theta_W) near 0.21, and the measured 0.2313 excludes it.

## What is honest to claim

- The miss is robust: no choice within the model moves 0.074 to 0.118. Threshold corrections from
  the heavy SU(5) particles are a few per cent.
- The second failure is on the board since version 0.2: `particle/proton-lifetime`. With the Standard
  Model's content the hypercharge and weak couplings meet at 1.1e13 GeV, and heavy gauge bosons of that
  mass give the proton a lifetime of about 4e23 years in the positron mode (`modules/proton_decay.py`:
  the review's benchmark, 1.6e36 years at alpha_G = 0.04 and M_X = 2e16 GeV, scaled as M_X^4/alpha_G^2).
  The limit is 1.6e34 years (arXiv:1610.03597): FAIL by ten orders of magnitude in the rate. The number
  usually quoted for minimal SU(5), 10^(31 +- 1) years (the same paper, p.2 of the PDF), takes the
  unification scale from alpha_s rather than from the mixing angle and is three orders of magnitude
  below the limit as well. Which two couplings define "the" scale is ambiguous in a model whose three
  couplings do not meet; this row uses the two it is given, as it does for its alpha_s cell. The
  coefficient is borrowed from the literature (declared as three postulated parameters) and good to a
  factor of two; the muon mode is not answered (the verdict shows as PARTIAL for that reason).
- The two-loop coefficients were typed from memory. The one-loop answer, which needs only
  (41/10, -19/6, -7), already gives the result.
- The eval was written by the same hand, knowing that this row would fail it and `susy-gut` would not.

## Out of scope

Everything else. The fermion mass relations of SU(5) (the bottom and tau masses meeting at the
unification scale) have no eval.

## References

The four below are cited from memory; none is on this machine. The proton-decay numbers are from
P. Nath and P. Fileviez Perez, hep-ph/0601023 (Eq. 33 on p.22 and the benchmark on p.117 of the PDF in
`~/Uploads/01c_arxiv-outsider-toes/gut-proton-decay`) and from the Super-Kamiokande paper arXiv:1610.03597.

- H. Georgi and S. L. Glashow, Phys. Rev. Lett. 32, 438 (1974).
- H. Georgi, H. R. Quinn and S. Weinberg, Phys. Rev. Lett. 33, 451 (1974).
- U. Amaldi, W. de Boer and H. Furstenau, Phys. Lett. B 260, 447 (1991).
- M. E. Machacek and M. T. Vaughn, Nucl. Phys. B 222, 83 (1983).

## Changelog

- 0.2 (2026-12-15): answers `particle/proton-lifetime` (positron mode) from the row's own unification scale;
  three postulated parameters hold the literature's benchmark lifetime, with the page.
- 0.3 (2026-12-15): `invokes` and `stances` added (the heavy gauge bosons cited to the review in the upload folder; the rest to the row's own postulates, the original papers being cited from memory).
