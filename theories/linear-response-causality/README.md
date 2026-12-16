# linear-response-causality

Linear response and causality, as one part of the patchwork that [theories/status-quo](../status-quo/) is.
Like the other parts it owns no code: its one answer is borrowed unchanged from the status quo's module
`modules/materials.py` and is drawn on the board as such.

## What is claimed

- The polarization of a medium is a **linear** functional of the electric field.
- It depends on the field at **earlier** times only.
- At very high frequency the medium cannot follow, and the refractive index tends to 1.

Then the complex refractive index is analytic in the upper half of the frequency plane and its real part
is a principal-value integral of its imaginary part over all frequencies (the Kramers-Kronig relation).
There is no constant, no parameter and no model of any material.

## What it answers

| observable | answer | status |
|---|---|---|
| `optics.index_from_absorption` | n(ω) from the measured k(ω) of a band and n at a few anchors | derived, approximate (the band is finite) |

## What is borrowed, and what is not computed

Nothing is borrowed from outside the question.  What the relation cannot supply is the absorption outside
the measured band.  Its contribution inside the band is smooth, and is represented by three or four terms
of a series in ω² and 1/ω² passed through the anchors the question gives.  The answer states its own
uncertainty for this: the spread over nine ways of continuing the absorption past the band edges and of
truncating the series, all chosen from the inputs.  That uncertainty covers only the unseen absorption.
It does not cover a failure of linearity or of causality, which would show inside the band.

## Scores

See [evals/matter/kramers-kronig](../../evals/matter/kramers-kronig/README.md).

## Known limits

- It cannot tell a table that was made with the relation from a measurement: on such a table it is exact.
- With a narrow band, most of n inside the band comes from absorption outside it; the anchors carry that
  part, and the relation predicts only the structure that the measured absorption implies.
