# Skill lab manifest: golf-physics-aylott

Source: [[theories/aylott/physics-golf-skill-brief|physics-golf-skill-brief]]

- **Focus object**: skill `.agents/skills/golf-physics-aylott/` (the brief names it `physics-golf`; the owner asked for this name).
- **Source corpus**: `theories/aylott/physics-golf-skill-brief.md` (at `cc0d049f`), `theories/aylott/aylott-project-plan.md`,
  `docs/SCORING.md`, `harness/{scoreboard,scope,complexity,staging,theory}.py`, `theories/aylott/{AGENTS.md,README.md,theory.yaml}`.
- **Versions**: baseline = none (new skill); candidate = v0 as written 2026-12-20.
- **Runtime**: OpenCode via the Claude Code harness; model Opus 5.5; repo HEAD `cc0d049f`, harness revision the same.
- **Comparison surface**: fixed = evals, harness, rows; may change = skill text, scripts, fixtures.
- **Known unknowns**: transfer-cost and unique-machinery measurement need multi-branch work, not yet exercised; fixtures 01–10
  have not been run against a fresh worker (only case-11, 14, 15 exercised, by the author of the skill); the brief's
  `inverse-lambert`/`readout` numbers were not reproduced in this run.
