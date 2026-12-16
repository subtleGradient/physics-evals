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
- A union of other theories' answers is cheap to describe. The fixture `_patchwork` is
  such a union with no idea behind it; a row that lands where it lands has shown
  stapling, not unification. Unification is shown only by an eval that needs two
  sectors in one calculation ([DATA_WISHLIST.md](DATA_WISHLIST.md), section 1).
- On evals too small to probe, `./pe scan` looks for the scored number in the theory's
  files; a match is flagged `carries-answer` and read by a person.
- An eval added by someone who knew a theory's answer to it names that theory in
  `selected_for`. The cell is a place to check a claim, not a pass that could have failed.
- One survey is counted once. A second reduction of the same objects is shown, not summed;
  when it disagrees with the counted one for a row built here, the row's README says so.
- A systematic common to all cases of an eval is profiled as one offset, or the verdict is
  reported under both treatments. Findings are checked like everything else: in the second
  review the reviewer got a direction wrong once and overstated a result once, and corrected
  both himself.

## Added in the third session

Each of these was a reviewer's finding on the night it was written, or a rule fixed before the work it governs.
The details for builders are in [SESSION3_CONVENTIONS.md](SESSION3_CONVENTIONS.md).

- **Red before green, in separate commits.** An eval and its data are committed (`red:`) with the error model in
  its README before any theory answers it. For about thirty evals of this session that order rests on the
  builder's word, because eval and first answers went into one commit; the rule was made explicit when the
  reviewer found it.
- **One case per distinct question.** A label that tells two identical questions apart (the name of an
  analysis, a wire, a run) is not an input. Repeated measurements of one quantity are combined by a rule
  stated in the README, or listed as one case each only when a theory could answer them differently.
- **A limit is not a measurement.** An eval whose targets are all one-sided limits turned by us into
  Gaussians centred on the status quo's answer is shown, not counted. Measurements that disagree among
  themselves are shown as a record of the disagreement, not counted.
- **A pack enters the means with three counted evals.** Below that it is a preview.
- **Score the trivial answers first.** Before an eval counts, and before any theory answers it, score zero, a
  made-up constant, the input handed back, and the oldest recipe that extrapolates from the inputs. If one of
  them comes near the intended answer on the closeness scale, the eval does not separate what it says it
  separates and is shown, not counted. (The first reviewer did this for the last three evals of the night: the
  nuclear magnetic moments gave 15 % for zero against 19 % for the shell model; sodium's series gave 94 % to a
  rule of 1903; alpha decay gave 4 % for a constant against 48 % for Gamow's formula and stayed counted.)
- **No number from memory.** A number typed from a paper sits in `data/<source>/` with the page and the string
  as printed, and a script finds that string in the text of the source. A citation or formula written from
  memory says "from memory, unchecked" where it is used.
- **A row built here writes its predictions first.** Before its author reads a new pack, the row's
  `LEDGER.md` says, eval by eval, what the model's postulates imply (pass, fail, out of scope) and why; the
  ledger is committed, then the evals are run, and the failures are taken. An answer changed after its score
  was seen is listed under `changed_after_data` in the manifest and flagged on the board.
- **A knob is removed by a rule written before the numbers are read.** When a postulate is put on trial
  (keep, replace, drop), the decision rule is committed first, every variant tried is committed with its
  scores, losers included, and a choice among N variants is charged log2 N bits.
- **Do not restructure code to move a number.** Typing a published calculation again instead of borrowing
  it lowers no charge: the imported share counts lines that ran only for answers declared to be another
  row's physics, and an answer identical to a published row's is not the row's own.
- **What is charged is what runs.** The description length charges a theory's code without comments and
  docstrings; `./pe skeleton` runs every Python row from exactly that text and flags a row whose answers change.
- **The same treatment for every row that contains another theory.** A row whose source says general
  relativity (or quantum mechanics, or Maxwell's theory) holds in some regime borrows that theory's modules
  there, declared; it does not retype them and it is not left out of scope where a rival built here answers.
- **No column, order or badge rests on own-code firm passes alone.** They are printed as "N (M = status
  quo)", and a row is placed by the passes that are not identical to the status quo's. A row built here is
  not eligible for a badge that reads as praise. The mean over sectors is never shown without the part of it
  that is the row's own.

