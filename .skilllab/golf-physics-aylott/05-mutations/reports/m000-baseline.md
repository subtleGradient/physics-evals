# Mutation report m000: baseline (no mutation yet)

- **Baseline**: v0 of the skill, 2026-12-20, exercised once on case-11 (see 04-tracebook manifest).
- **Absolute results (self-graded, case-11 hard checks)**: snapshot ✓, --no-board ✓, official tallies ✓, vector with methods ✓,
  disjoint-scope statement ✓, quantum-theory control ✓, leave-out + ablation ✓ (2 ablations, answers identical), dated bundle ✓.
- **Caveat**: graded by the author of the skill; needs a blind worker.
- **Harvested**: case-14 (todo-label gap), case-15 (charged notes); adapter facts (`_tmp_*` skipped by discovery; fixture own counts not comparable).

## Next smallest mutation worth testing
Give fixtures 01, 06 and 08 to a fresh worker with only SKILL.md loaded (no references) vs SKILL.md + references.
Hypothesis: the references are needed for 06 and 08 (Bell-specific facts) but not for 01. Keep the split that passes with fewer loaded tokens.
