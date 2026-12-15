# Process: invalidation-driven development

The aim is the most real progress per minute, without a "perfect or nothing" gate.

## The loop

1. **Red — add an eval that some theory fails.** Prove the eval is a test
   (`./pe selftest`): noise fails it, a table of answers is caught. Commit
   `red: <eval>` with the scoreboard as it stands.
2. **Green — change a theory so that it does better.** Any honest improvement
   counts: a higher closeness, a lower χ², an abstention replaced by an answer, a
   fitted number replaced by a derived one. Commit `green: <theory> <what>`.
3. **Refactor — pay down what the green step borrowed.** Remove literals, share
   modules, delete a postulate that another already implies. The scoreboard must
   not get worse. Commit `refactor: ...`.
4. **Record.** `./pe run --record` appends the state to `scoreboard/history.jsonl`;
   a short note goes in `journal/`.
5. **Review.** Someone who built none of it reads the numbers typed from papers
   against their sources, the evals for undeclared assumptions, the theories for
   undeclared fits, and the scoreboard as a stranger would. Every finding is
   answered in the repository. The first review changed the first table three
   times ([journal/0005](../journal/0005-independent-review.md)).

## What counts as progress

Not "does it pass everything". For each theory, per commit:

- coverage: evals answered rather than abstained;
- closeness, eval by eval (graded);
- verdicts: FAIL → TENSION → PASS;
- knob bits and numbers fitted at run time going down;
- cells moving from borrowed to the theory's own.

A change that raises closeness by adding knobs is visible as such. So is a change
that removes a knob at no cost.

## Invalidation first

- Prefer evals that could kill the theory you like. The cheapest known killers of
  medium theories are in `evals/lorentz/` and `evals/gravity/`.
- Keep the famous failures in `theories/` (Newton, a rigid ether, scalar gravity).
  They calibrate the suite: if it cannot rank them, fix the suite.
- A failed eval stays failed in the record. Theories get new versions; history is
  not rewritten.
- Evals are attacked too: `journal/` records every eval that was found to be
  unfair, gameable or wrong, and what was changed.

## Rules that keep it honest

- Fit on the dev split only. Report the holdout. One stated exception: the cosmological
  parameters of `status-quo` (and of every theory that borrows its cosmology) are fitted to
  all of the supernova, BAO, chronometer and distance-ladder data at once, because the
  published compressed data come with one covariance and no split; every cell that uses
  them is flagged `in-sample`, and a pass there says the model can be fitted, not that it
  predicted.
- Numbers typed from papers carry page references and are checked by someone
  other than the person who typed them.
- The eval author does not tune the eval so that a favourite passes. Error models
  are justified in the eval's README before theories are run.
