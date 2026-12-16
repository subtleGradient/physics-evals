# e8-lisi

**Nothing in this repository tests this proposal.** The row is out of scope on every eval and is on the board
for its stances and for what its critique proves.

## What is claimed

Lisi (arXiv:0711.0770): the gauge fields of the Standard Model, the gravitational spin connection and frame, the
Higgs field and one generation of fermions are all parts of a single connection valued in the Lie algebra E8,
whose 240 roots are matched to particle quantum numbers; the other two generations are to be related to the first
by triality "in a way that is not presently understood well enough to write down" (p.29). The summary (p.29)
prints:

- "The theory has no free parameters";
- couplings unified at high energy, g₁ = √(3/5), g₂ = 1, g₃ = 1;
- a cosmological constant Λ = (3/4)φ², with φ the Higgs vacuum expectation value;
- "a handful of new fields", some of which mix quarks and leptons, so that the proton decays (p.23).

The paper closes: "The lack of extraneous structures and free parameters ensures testable predictions, so it will
either succeed or fail spectacularly" (p.30).

## What the critique proves

Distler and Garibaldi (arXiv:0905.2658), Theorem 1.3: there is no subgroup of any real form of E8, or of the
complex E8, that contains the Lorentz group together with a gauge group commuting with it (ToE1), has no
particles of spin higher than the known ones (ToE2), and has the left-handed fermions in a complex
representation (ToE3). The third condition is chirality, "as required by the Standard Model" (p.2). In every
embedding the fermions come with their mirror partners. This is a theorem about Lie algebras, not a measurement:
the construction cannot contain the weak interaction as observed, whatever the dynamics. The later paper in the
folder (arXiv:1006.4908) embeds one generation through spin(11,3) and does not resolve the three generations.

## Why nothing is scored

- The unified couplings need the particle content between the weak scale and the unification scale to become a
  number at the Z mass, and the content ("a handful of new fields") is not specified.
- Proton decay is predicted without a rate, so `particle/proton-lifetime` has nothing to compare.
- Λ = (3/4)φ² is a printed relation. Read with the electroweak Higgs value, φ = 246 GeV, it gives
  Λ = 1.2 × 10³⁶ m⁻², against 1.1 × 10⁻⁵² m⁻² observed: 88 orders of magnitude. (`derivations/lambda_relation.py`) The paper does not make that
  evaluation and says the constants may run to small values (p.30); scoring the tree-level relation on
  `cosmology/cosmological-constant-magnitude` would be scoring a number the author does not stand behind, so
  the cell is left empty and the number is given here.
- No masses are computed.

## Which treatment the row got

None: out of scope everywhere, nothing borrowed. The paper says its action is "chosen by hand to be in agreement
with the standard model" and general relativity (p.29); by the rule for such rows the gravity cells could be
borrowed, but the critique shows that the construction does not contain the Standard Model's fermions, and a row
of borrowed passes next to that theorem would mislead.

## References

See `theory.yaml`. Pages are pages of the PDF files (for arXiv:0711.0770 one more than the printed page number).
The quoted strings are in `data/qg-programmes/claims.yaml` and are checked against the PDFs by the script there.
