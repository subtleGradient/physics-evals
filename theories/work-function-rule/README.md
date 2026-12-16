# work-function-rule

A rule of thumb, kind `engineering`: what a builder of triboelectric generators uses to pick materials.

## What is claimed

When a solid touches a metal, electrons move towards the side with the larger work function.  So, against
a given metal:

- a solid with a smaller work function than the metal comes away **positive**;
- one with a larger work function comes away **negative**;
- one with nearly the same work function is hardly charged;
- the larger the difference, the more charge.

This is how Zou et al. (Nat. Commun. 11, 2093, 2020) summarize their measurements of 27 inorganic solids
against mercury.  The paper prints no formula.  The row reads the four statements as the simplest law that
satisfies them, charge per area = K (φ_metal − φ_solid), and declares that reading `stated: false`.

## What is fitted

Two numbers, on the dev split of the eval (the 15 materials there with a tabulated work function), by
`derivations/fit_scale.py`: the scale K = 13.5 µC/m² per eV, and the scatter about the line, 14.4 µC/m²,
which the rule states as its own uncertainty.  Both are declared in the manifest and charged as knobs.

## What is borrowed

The work functions.  They are literature ranges for ideal surfaces, collected by the authors of the data;
the rule uses the midpoint and carries half the range as its own uncertainty.

## Where it fails

See [evals/matter/triboelectric-series](../../evals/matter/triboelectric-series/README.md) for the numbers.
The rule cannot answer for a material without a tabulated work function (8 of 27, among them the three
that charge most strongly positive: mica and the two soda and borosilicate glasses).  It has no mechanism:
it does not say whether electrons or ions move, why the scale is what it is, or why identical samples
charge each other.
