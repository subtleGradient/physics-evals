# data/hist-principia-collisions

**Source.** Isaac Newton, *The Mathematical Principles of Natural Philosophy*, Motte's translation, as
transcribed by Project Gutenberg (ebook 76404):
`Uploads/19_gutenberg-history-of-physics-books/Newton_Newton-s-Principia_pg76404.htm`, the Scholium
that follows the Laws of Motion (pages 90 to 92 of the printed edition, as marked in the HTML). The same
file as data/hist-principia, a different passage; this directory is separate so that two helpers do not
edit one file.

**What was typed** (`scholium.yaml`, by pk-libs, 2026-12-15): the length of the pendulums (ten feet), the
descents (8, 12 or 16 feet), the accuracy Newton states ("without an error of 3 inches"; restated as "an
inch or two"), the three worked trials in parts of motion (A on B at rest: 9, loses 7, goes on with 2, B
carries off 7; contrary motions twelve and six: A recedes with 2, B with 8; the same way, 14 and 5: A goes
on with 5, B with 14), and the two ratios of relative velocity after to before that he measured (wool
about 5 to 9, glass about 15 to 16). Every entry carries the string as printed.

**How it was read.** The Gutenberg file is a proofread transcription, not raw OCR; this passage has no
fractions and no tables. Three of the numbers are printed as words (ten, twelve, six); the checker finds
the words and a reader has to confirm the value. The six of the second trial also appears as a figure in
the sentence that follows ("from the motion of the body B of 6 parts"), which is the string typed.

**Check.** `python3 data/hist-principia-collisions/check_typed_numbers.py` (12 of 12 found).

**What the numbers are.** Newton introduces the trials with "As if": they are worked examples, in round
numbers, of what he says he "found always", not a table of readings. He does not say which bodies or which
material each example used. The eval built on them says so and is not counted.

**Used by** evals/mechanics/hist-pendulum-collisions.
