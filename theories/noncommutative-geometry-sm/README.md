# noncommutative-geometry-sm

The spectral Standard Model of Chamseddine, Connes and Marcolli (hep-th/0610241, in
`~/Uploads/01c_arxiv-outsider-toes/noncommutative-geometry-sm/`), scored on the three things it predicts.

## What is claimed

Space-time is the product of an ordinary four-dimensional manifold and a finite noncommutative space. One
functional of the Dirac operator on that product, the spectral action, is the whole Lagrangian: Einstein gravity,
the gauge fields of SU(3) × SU(2) × U(1), the Higgs field with its potential, and the fermions with their
masses and mixings (Theorem 4.3, p.35). The Standard Model has about nineteen free couplings; the spectral
action has three relations among them, imposed at the unification scale (p.4):

1. g₂² = g₃² = (5/3) g₁², the relation of grand unified theories (Eq. 4.10);
2. the Higgs quartic coupling is (4/3) g₃² there (Eqs. 5.6, 5.10), which gives "a Higgs mass of the order of
   170 GeV" (p.4, p.55), or "around 168 GeV" if the tau neutrino's Yukawa coupling is as large as the top's
   (Remark 5.1);
3. the sum of the squared Yukawa couplings is 4g² (Eq. 5.26), which gives "a top mass compatible with present
   experimental value" (abstract).

## What is computed here

`modules/spectral_action.py` integrates the one-loop equations the paper prints (Eqs. 5.2, 5.9, 5.13, 5.14) from
the paper's measured gauge couplings at the Z mass (Eq. 5.4) to 10¹⁷ GeV and back.
`python3 theories/noncommutative-geometry-sm/derivations/report.py` prints:

| quantity | here | paper |
|---|---|---|
| g₃ at 10¹⁷ GeV | 0.5170 | 0.517 (p.58) |
| λ at 10¹⁷ GeV | 0.3564 | 0.356 (p.54) |
| Higgs mass, relation 2 | 169.5 GeV | "of the order of 170 GeV" (p.55) |
| Higgs mass, Remark 5.1 | 167.0 GeV | "around 168 GeV" (p.56) |
| top mass, relation 3, top only | 192.4 GeV | 173.683 × 1.102 = 191.4 GeV (p.58) |
| top mass, with the tau neutrino | 183.1 GeV | 173.683 × 1.04 = 180.6 GeV (p.59) |

The paper's λ(M_Z) ≈ 0.241 is reproduced only when the top Yukawa coupling in the running of λ is that of the
*measured* top mass, not the one relation 3 predicts (with the predicted one the Higgs comes out at 179 to
192 GeV). The module follows the paper, so the row takes the top mass as an input.

## Scores

| eval | answer | measured | verdict |
|---|---|---|---|
| particle/higgs-mass | 169.5 ± 1.2 GeV | 125.20 ± 0.11 GeV | FAIL (41 sigma with the row's own uncertainty) |
| particle/gauge-coupling-unification | α_s(M_Z) = 0.071 | 0.1180 ± 0.0009 | FAIL |
| particle/proton-lifetime (not counted) | zero | limits | PASS, the status quo's answer |
| particle/top-mass, particle/w-mass | refused: the row consumes m_t and m_W | | see below for the top |

**The Higgs mass is a prediction in the strict sense**: printed in 2006. The Tevatron excluded a Standard Model
Higgs boson of exactly 170 GeV at 95% confidence in August 2008 (arXiv:0808.0534, p.1: observed limits of 1.2,
1.0 and 1.3 times the Standard Model cross section at 165, 170 and 175 GeV), and the LHC found the particle at
125 GeV in 2012. The authors' own words in arXiv:1208.1030: the new analysis "invalidates our previous prediction
of Higgs mass in the range 160–180 GeV". That revision adds a real singlet scalar, already present in the spectral
action and "wrongly neglected", whose coupling to the Higgs field is not fixed; with it 125 GeV can be
accommodated. It is a postdiction with a free parameter and is not a row here.

**The unification of the couplings fails as minimal SU(5)'s does** (the same one-loop answer as
`theories/su5-gut`), and the paper says so on p.53: "the predicted unification of the coupling constants does not
hold exactly, which points to the existence of new physics, in contrast with the 'big desert' hypothesis".

**The top-mass relation is not a cell.** A row that consumes m_t is refused on `particle/top-mass`, and splitting
the scheme in two rows to get around that would hide that its Higgs number needs the measured top mass. The
relation gives 183 to 192 GeV here (6 to 11% above the measured 172.56 GeV) before any conversion from a running
mass to the pole mass, which the paper does not make and which would raise it further.

## What is borrowed, and which treatment the row got

The source says the spectral action "delivers the standard model minimally coupled with Einstein gravity" (p.52).
By the rule applied to every row whose source says general relativity holds in some regime, the gravity, dynamics
and Lorentz packs are answered by general relativity's modules, borrowed from `theories/status-quo` and flagged
(`modules/low_energy.py`, `observables.d/borrowed.yaml`); the foundations evals of the quantum pack are answered
by quantum mechanics' module on the same terms. Those cells are drawn as the status quo's and say nothing about
noncommutative geometry. The particle, atomic and nuclear packs would also be the Standard Model's answers; they
are not attached, so the row shows only where the scheme's boundary conditions decide something. The cosmology
pack is out of scope: the cosmological term is a free coefficient of the spectral action (Sec. 5.6).

## What is honest to claim

- The scheme made a sharp prediction and it was wrong. That is more than most unification schemes on this board
  have risked.
- Its derivation of the Standard Model's structure from a small set of axioms about a finite space is not scored
  by anything here: no eval asks "why this gauge group".
- Nothing on the board tests the noncommutative space itself.

## References

See `theory.yaml`. All three papers are in the upload folder; pages are pages of the PDFs (equal to the printed
page numbers for hep-th/0610241).
