# Running parallel searches

The skill works for one worker and for a PM running many copies on separate branches.

1. **PM freezes** one parent SHA, evaluation scope, scorer revision, data split and budget. One question per branch,
   one isolated git worktree per worker (`git worktree add -b aylott/r01/<q> ../aylott-r01-<q> <sha>`). Worktrees do not
   inherit uncommitted edits. Give an independent reviewer the strongest rival and the proposed failure test.
2. **Each worker** records what changed and what stayed fixed, never shares a writable `results/` with another worker,
   and returns a commit plus evidence even when the attempt fails. Fresh tests stay with the reviewer until candidates are frozen.
3. **The integrator** tries combinations on a separate branch from the same base, records every parent, reruns the union
   of their challenges, and removes each contribution in turn. Original branches stay reachable so a later combination can
   recover an idea that lost today. Only the integrator bumps `version:`, updates the README and charges, runs
   `tools/pre_run_sync.sh`, `./pe run --record`, writes the journal entry and asks for independent review.

Archive layout suggestion: `<archive>/<round>/<candidate>/<sha>/<run-id>/` or a `dated-log-notes` bundle per run
(`log/YYYY/MM/YYYY-MM-DD-HHMM-<slug>/` with `raw/`, `normalized/` and an index note).

**Selection without destroying diversity.** Keep the Pareto frontier on comparable measurements; reserve budget for
structurally different candidates (even dominated ones) with a concrete reuse experiment or distinct prediction;
group twins and keep distinct mechanisms; keep an untouched final test, label retrospective checks, and after
disclosure move a test into the development pool.
