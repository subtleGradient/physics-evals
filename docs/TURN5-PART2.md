# Turn 5, part 2: scope, fairness, placeholders, invalidation

Tom's rules for this part (his words, condensed):

- **Scope is owned, not cherry-picked.** Each theory chooses which categories (packs) of physics it covers. If it
  covers a category it must face every eval in it, however badly it does: no opting out of hard tests (entanglement,
  for example). It may mark a known failure as **TODO**: it plans a tweak, and the board shows that as an owned,
  unresolved failure, not as out of scope.
- **The chart must be fair.** It must tell apart "the evals or the implementation are not finished yet" from "the
  theory is genuinely bad". A theory that covers one corner well is not a failure for not covering the rest.
- **Placeholders.** The repository tracks the ideal future state: a placeholder for every eval it should eventually
  include (double-slit is the example of a gap; history of eastern and western physics by era; time evolution) and
  for every theory it should include, each with what blocks it. No HALP.md: blockers are cleared by us wherever the
  internet allows.
- **Invalidation-driven development.** Anything that could be argued to invalidate a theory belongs in the evals,
  mined from the theory papers and their critiques.
- **Foreknowledge is free; runtime is not.** Theory writers are assumed to know every fact, so reading the data
  before writing a theory is never punished. What an executable theory can read at run time is strictly controlled,
  and implementations that hard-code answers are exposed. It is an arms race, and that is good.

## Shared formats (every agent uses these)

- `theory.yaml` `scope:` — list of packs the theory claims (already present on every row). From this part on it is
  **binding**: an eval in a claimed pack that the row does not answer is an *owned gap*, scored as a fail.
- A declared TODO is an abstention whose reason starts with `todo:`. In a claimed pack it is shown as **TODO** (an
  owned, acknowledged fail); outside the claimed scope it is ordinary out of scope.
- `evals/PLANNED.yaml` — placeholders for future evals. A list of entries:
  `{id: <pack>/<name>, question, observable (if known), era, region (west|east|global), data: {status: found|partial|missing, sources: [urls]}, blocker, invalidates: [theory rows or programmes], notes}`.
- `theories/PLANNED.yaml` — placeholders for future theory rows:
  `{name, standing (as docs/TAGS.md), domains: [packs], era, sources: [urls], blocker, notes}`.
- The harness counts the placeholders of a pack (`planned`) so the board can say how unfinished each pack is.
