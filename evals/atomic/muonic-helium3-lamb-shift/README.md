# atomic/muonic-helium3-lamb-shift (shown, not counted)

**Question.** A muon is bound to a helium-3 nucleus. Given the nucleus's rms charge radius as elastic
electron scattering measures it, how far does the 2P1/2 level lie above the 2S1/2 level?

**Why this eval.** It is the question of
[muonic-hydrogen-lamb-shift](../muonic-hydrogen-lamb-shift/README.md) on a second nucleus, with an
electron-side radius that shares nothing with the hydrogen spectroscopy behind the proton case.
If the disagreement of 2010 over the proton's size had been a property of the muon, it would show
here too.

**Data.** Target: E_LS = 1258.612(86) meV, from three 2S–2P transitions of the muonic helium-3 ion
(Schuhmann et al., CREMA, arXiv:2305.11679, Eq. 11, PDF p. 5). Input radius: r_h = 1.973(14) fm,
Sick's analysis of the world's elastic electron–helium-3 data, as quoted in the same paper (p. 5).
Typed file:
[`data/muonic-atoms-typed/lamb_shifts_and_radii.yaml`](../../../data/muonic-atoms-typed/lamb_shifts_and_radii.yaml).

**Error model, stated before any theory was run.** sigma = hypot(0.086 meV, |dE/dr| × 0.014 fm) =
5.7 meV with dE/dr = 2 C r and C = −103.383 meV/fm² from the paper's Eq. 16. The input radius sets
the error: the eval tests lepton universality of the helion's size to 0.7 per cent of the radius,
not the measurement's 0.007 per cent.

**What a cell of the status quo means here.** The status quo quotes the paper's formula
E = 1644.348(8) − 103.383 r² + 15.499(378) meV and does not compute its coefficients. The cell
tests the arithmetic of that formula and the consistency of two radii. The outcome was known in
advance: the paper says the muonic radius and the scattering radius are "in perfect agreement".

**Why it is not counted** (ruling of the reviewer audit-evals-a, before the eval was committed). The
test is weak by construction; the formula, the measurement and the quoted input come from one paper
whose own sentence is the outcome; no other row answers it, so counting would add one firm pass to
the reference for a transcription. The hydrogen case is counted because its three ingredients have
three independent sources and its outcome was in doubt for ten years.

**First runs (2026-12-15; eval and modules committed first).** `status-quo` 1257.41 meV against
1258.61 ± 5.7: 0.2 σ. `muonic-leading-order` (one-loop vacuum polarization and the leading
finite-size term only, computed here) 1242.79 meV: 2.8 σ, which also passes. The eval cannot tell the
leading order from the full formula, although they differ by 15 meV; the hydrogen eval separates them by
30 σ. That is the weakness the ruling above describes, measured.

**Known weaknesses.** One number; a weak test; the outcome known; the input radius is a secondary
printing; the theory formula's third term depends on nuclear theory. The paper's more precise
Lamb shift (Eq. 14) is not used because it contains a calculated fine splitting; the choice moves
the target by 0.014 meV.
