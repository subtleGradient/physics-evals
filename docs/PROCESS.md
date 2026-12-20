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
   times ([journal/0005](../journal/0005-independent-review.md)). The reviewer
   starts when the first commits of a round land, not when the round is over: in
   the second round the first findings arrived ten minutes in and each was fixed
   within minutes, before anything was built on the mistake
   ([journal/0007](../journal/0007-out-of-scope-a-fork-and-what-unified-means.md)).

6. **Cold read.** A reader who has seen nothing else looks at the first screen of
   [index.html](../index.html) for a minute and says what it claims, which rows look better or
   worse than the text says they deserve, and which words had to be guessed. The reviewer of
   step 5 knows too much to do this.

## Before every full run

Run `tools/pre_run_sync.sh`. A new eval makes the generated files stale: the generated scope and borrowed lists of
the rows that have a `derivations/scope.py`, `sync_out_of_scope.py`, `sync_borrowed.py` or `sync.py` (with a
`cut.yaml`), the generated rows of [evals/ERAS.md](../evals/ERAS.md) and [CLAIMS.md](CLAIMS.md). The script regenerates
them in order and exits non-zero if a generator or its check fails, if an eval directory is not named in its pack's
`README.md` (`tools/check_pack_readmes.py`; the row is added by hand), or if a generated file changed and is not
committed. The blessed rows ([BLESSED.md](BLESSED.md)) keep their out-of-scope lists by hand: a new eval in their
packs needs an answer or a reason added to the row. (`theories/status-quo` and its generator were retired in turn 5;
a row's generator that still reads them is skipped with a line saying so.) A full run
made with stale lists shows "not implemented" where a row has an answer or a reason, and the board then misstates
what the row says.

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
- A textbook result adopted as a new postulate is `postulated`, not `derived`, and the
  manifest names whose result it is. "Derived" needs the chain from the theory's earlier
  postulates written out.
- A stated uncertainty may cover what a theory's own postulates leave uncomputed (a
  truncated series, a basis, a cutoff the postulate does not fix). It may not cover an
  effect the postulates do not contain and that is known from the theory that does.
- The same act gets the same treatment on every row. If one theory may take a number
  as a fitted input and be scored, so may its rivals; if one is out of scope where it
  would need an input, so is the other.
- An unanswered eval is **out of scope** and scores zero. It is never left blank, and
  it is never turned into an answer by restating the datum.
- A row built in this repository declares `built_here: true` and is held to a stricter
  test than a published theory: an answer identical to a published theory's is drawn
  as that theory's, and an answer that is the status quo's calculation at a lower order
  declares `same_physics_as`. Neither counts as what the row adds.
- A union of other theories' answers is cheap to describe, and is not a row: a row borrows
  only from a row it extends (the fixture `_patchwork`, such a union, was deleted in turn 5
  with the borrows of `fluid4d` it copied). Stapling is not unification. Unification is shown only by an eval that needs two
  sectors in one calculation ([DATA_WISHLIST.md](DATA_WISHLIST.md), section 1).
- On evals too small to probe, `./pe scan` looks for the scored number in the theory's
  files; a match is flagged `carries-answer` and read by a person.
- Foreknowledge is never punished (turn 5): every theory writer is assumed to know every
  measured fact. An eval may name in `selected_for` the rows it was mined against (an
  invalidation test); that is information for the reader and changes no score. What is
  controlled is what a theory can read at runtime (the sandbox) and whether its answers
  are hard-coded (the probes and detectors in docs/SCORING.md).
- One survey is counted once. A second reduction of the same objects is shown, not summed;
  when it disagrees with the counted one for a row built here, the row's README says so.
- A systematic common to all cases of an eval is profiled as one offset, or the verdict is
  reported under both treatments. Findings are checked like everything else: in the second
  review the reviewer got a direction wrong once and overstated a result once, and corrected
  both himself.
- A row is run from the text it is charged for and can read nothing else of the repository
  (`harness/staging.py`, third session). A reviewer is asked to game every new measure
  before it is shown on the page, and the tricks that worked are kept as tests
  (`tests/test_gaming.py`).
- No parameter is fitted on a cell the row answers with `stated: false` (an inference the
  authors did not make). The third session found one: a rival cosmology fitted jointly to a
  comparison its authors disclaim, which put its own stated answers in tension.
- When one survey has two published reductions that disagree, neither is counted; both are
  shown, and every row is told which it fails.
- A reviewer who can work out what a row's cell will read before the row is written says so
  first; the rule for that cell is then fixed before the number exists.
- Helpers run partial runs with `--no-board`; only the lead builds the page, and never while a
  helper's script is editing a row in place.
- In a shared working tree nobody runs `git revert HEAD`, `git add -A` or `commit -a`:
  HEAD may be someone else's commit.
- Dates in `discovered` are from memory unless a file on the machine states them, and say so.
