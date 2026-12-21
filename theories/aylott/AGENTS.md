This row is written in Lean 4 (no Mathlib yet):
- `lake build` builds it and checks the theorems in `Aylott/Laws.lean`; it must pass before committing
- keep important rules as theorems in `Aylott/Laws.lean`; Float arithmetic is opaque to proofs, so state laws on generic definitions and prove them on the integers (see `Laws.lean`), and put numerical facts in `derivations/Check.lean` (`lake build check && .lake/build/bin/check`) labelled as checks
- compute by the mechanism (arc integrals over the hidden phase), never by typing closed-form quantum formulas
- the Bend 2 implementation is archived: `derivations/TOMBSTONE-bend.md`

Bend (for simulation-heavy side work only):
- run `bend guide` to learn it; libraries in `/Users/tom/Developer/bend-stuff/math-physics/` (read its `AGENTS.md` first)
