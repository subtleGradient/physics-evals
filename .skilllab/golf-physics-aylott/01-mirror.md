# Mirror (quote first; compress later)

Source: [[theories/aylott/physics-golf-skill-brief|physics-golf-skill-brief]]

## Quoted claims
- "Treat experimentally observed behavior as a collection of executable challenges."
- "The best combined solution can be made entirely of individually suboptimal parts."
- "ThingBadness is the cost of a specific undesirable property. Lower is better on each dimension. Preserve the vector."
- "Keep Tom's judgments about elegance visible alongside measured results."
- "A missing measurement is unknown. Record zero only for a measured absence."
- "Never let attractive code erase contradictory data."
- "Keep the research method independent of that implementation." / "First adapter for physics-evals."
- "Save results outside the contestant's runtime files before another run overwrites them."
- "Report proof code, fitted quantities, declared choices and runtime separately."
- "Package a short operational skill, this scoring guide as a reference, a reusable worker return template and behavioral fixtures."

## Tentative interpretations
- "Golf score" = the ThingBadness vector plus the board's own-scope shares and description length, never one scalar.
- The skill is mostly a *method* plus *instruments*; the instruments (scorecard, answer compare) make the vector cheap enough to report every time.

## Tensions (kept, not resolved)
- Generic method vs. a skill named after one row (owner's name choice): resolved by keeping the method in SKILL.md and Aylott detail in one adapter reference.
- Harness description length charges notes and proofs; the brief wants them reported separately. The skill reports both the official charge and leave-out splits; it does not "correct" the official number.
- Comparing rows with disjoint scopes (the first test) has no matched challenge; the brief's dominance rule then says almost nothing.

## Missing slices
- No fixture yet for computational burden at matched accuracy, or for unit-convention perturbation.
- Who grades fixtures (a second agent? the owner?) is unspecified.

## Anti-goals / nightmares
- A single blended leaderboard number; rewarding a short program that hides the answer; claiming derivation from a proof of a weaker property;
  marginal-only no-signalling checks; silently rewriting the official board.
