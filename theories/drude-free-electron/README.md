# drude-free-electron

Drude's electron theory of metals (1900), as far as light is concerned.

## What is claimed

The conduction electrons of a metal are free charges.  A field accelerates them; collisions stop them
after a mean time 1/g.  From the one equation of motion m dv/dt = −eE − mgv and Maxwell's equations,

    ε(ω) = 1 − ωp² / (ω² + iωg),    n + ik = √ε.

Two numbers per metal: the plasma frequency ωp (set by how many electrons there are and how heavy) and the
collision rate g.  At low frequency this is a good conductor with the steady-current conductivity
ε0 ωp²/g (the Hagen-Rubens regime); above ωp the metal turns transparent.

## What is fitted, what is borrowed

Neither number is computed.  The question of [matter/drude-metals](../../evals/matter/drude-metals/README.md)
supplies n and k in the far infrared; each such point gives ωp and g in closed form, and the medians are
used.  These are inputs of the question.  In Drude's own programme ωp would come from the number of
valence electrons per atom and g from the measured resistivity; those handbook numbers are not on this
machine.

## Where it fails, and why it is kept

It has no bands.  Copper and gold are coloured because electrons jump from the d bands to the conduction
band above about 2 eV; aluminium has an interband absorption near 0.8 µm; in the transition metals
interband absorption reaches down into the infrared.  The model also takes one collision rate for all
frequencies.  The eval shows, band by band, where the free-electron picture holds, and it is kept as the
textbook approximation whose failure is the evidence for band structure.
