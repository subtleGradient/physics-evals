# particle/muon-lifetime

**Question.** A muon decays into an electron and two neutrinos. Given the masses of the muon, the
electron, the W boson and the Z boson, how long does the muon live?

**Why this eval, and why it is asked this way.** The muon's lifetime is the best-measured decay rate in
physics (1.0 ppm). But the obvious prediction is a circle: the Fermi constant G_F that every table lists
*is* this lifetime, turned into a coupling with the two-loop QED formula (MuLan, arXiv:1211.0960, Eq. 24:
G_F = 1.166 378 7(6) × 10⁻⁵ GeV⁻²). [`particle/leptonic-decay-rates`](../leptonic-decay-rates/README.md)
says so and treats its muon case as a closure check. Here the question hands over what a theory with a
mechanism for the decay needs instead: the masses of the bosons that carry it. In the electroweak theory
the muon decays by W exchange, so

    G_F = π α / (√2 M_W² (1 − M_W²/M_Z²) (1 − Δr)),

with Δr a radiative correction of 3.6% that depends on the top-quark mass. A theory that reads G_F shows no
response when the probe scales the W mass and is flagged `insensitive`.

**Not counted.** The lifetime is already in particle/leptonic-decay-rates, and the relation tested is that
of [`particle/w-mass`](../w-mass/README.md) read the other way (there: α, G_F, M_Z → M_W; here: α, M_W,
M_Z → G_F → lifetime). One measurement of M_W is counted once.

**Data.** τ_μ = 2 196 980.3(2.2) ps (MuLan, Eq. 22, p.28; typed with the printed string in
[`data/muon-lifetime/typed.yaml`](../../../data/muon-lifetime/typed.yaml)). Masses from the PDG 2025
database extract: M_W = 80.3692(133) GeV, M_Z = 91.1880(20) GeV.

**Error model (fixed before any theory was run).** The measured error (1.0 ppm) combined with the errors
of the boson masses in the question, carried with the tree-level exponents d ln τ/d ln M_W = 4 − 4cos²/sin²
= −9.9 and d ln τ/d ln M_Z = 13.9: 0.16% from M_W and 0.03% from M_Z. The eval therefore tests the lifetime
at 0.17%, six hundred times coarser than it is measured, because that is how well the question's inputs are
known.

**Results (2026-12-15, the day the eval was added).**

| | lifetime (µs) | against measured | verdict |
|---|---|---|---|
| measured (MuLan) | 2.196 980 3(22) | | |
| status-quo, M_W = 80.3692 (PDG 2025) | 2.2060 ± 0.0115 (its own) | +0.41% | 2.5σ PASS; within its own uncertainty 0.8σ PASS; closeness 88.8% |
| the same with M_W = 80.4335 (CDF II alone; not a case) | 2.1901 | −0.31% | |
| tree level, Δr = 0 (not a row) | 2.364 | +7.6% | would be 45σ |

`status-quo` computes G_F from the question's masses with the running of α and the top-quark loop
(the same Δr as its W-mass answer;
[`derivations/leptons_muon_lifetime.py`](../../../theories/status-quo/derivations/leptons_muon_lifetime.py)
checks that the two are exact inverses) and then uses its two-loop QED rate formula. Its stated
uncertainty, 0.5%, is the bosonic one-loop remainder of Δr that it leaves out. No other row answers.

**What is honest to claim.** That the electroweak theory turns two boson masses and α into the muon's
lifetime to 0.4%, and that the 7.6% radiative correction is needed to do it. Not that the lifetime is
predicted to a part per million: nothing in physics predicts it that well.

**Who is favoured by this eval existing.** The Standard Model, and any theory that reproduces its
W-exchange relation. A theory with a four-fermion contact interaction of unrelated strength has nothing to
compute from the W mass and is out of scope. The PDG's W mass is used; see `theory_laden` for what the
CDF value would do.

**Known weaknesses.** One datum. The response to the W mass is the only protection against a carried
constant (status-quo: elasticity −9.0 to M_W, −5.0 to the muon mass).

**Selftest (2026-12-15).** noise: FAIL. oracle: PASS at 100%, caught (lookup-like; carries 27 bits to match 12). Mutation detected. Provenance verified.
