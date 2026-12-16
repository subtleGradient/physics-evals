# 0005 — the independent review

A second reviewer, with no part in building anything, was asked to read the suite as
a sceptical referee would: the typed numbers, the fairness of the evals, the fairness
between theories, the lead's own theory, and the scoreboard as a reader meets it. It
sent eighteen findings in six batches. All were accepted. The full report is
[../review/REPORT.md](../review/REPORT.md); this entry records what changed.

## Typed numbers

About 270 numbers in 60 rows of the files under `data/` were read against the source
PDFs, starting with the targets of the single-number evals. **No mismatch.** Three
items typed from memory by their authors were checked against the literature and
are right (the four- and five-loop QED coefficients, the reading of a column of the
R compilation as absolute errors, the surface-phonon formulas of the liquid drop).

## Findings that changed the board

| | finding | change |
|---|---|---|
| F1 | an eval that re-uses the rotation-curve points was being summed | `counts: false` |
| F2 | `fluid4d` beat `mond` on Tully–Fisher because the lead's module read the inputs more favourably | both read them the same way; `mond` is slightly ahead |
| F3, F4, F11 | verdicts sitting on a band edge or a threshold were printed as PASS or FAIL | a verdict is **marginal** if it changes with errors 10% smaller or larger, if a median statistic's bootstrap interval straddles its edge, or if a holdout of 20 or more cases disagrees; marginal passes are not counted |
| F5, F12 | the first table counted a theory's borrowed general-relativity cells as its own; the first repair (own against borrowed code) then ranked a failed draft above its successor | the first table compares **answers**: how many of a theory's answers are identical to the status quo's, and of those that differ, how many do better, the same or worse |
| F6, F7 | "net bits" summed fit charges and matched bits over different cells, and as a ranking put a mass formula that fails every eval second | fixed; net bits is a diagnostic, and two axes (closeness against bits told) replace it |
| F8 | `fluid4d` uses its dark component as cold dark matter in cosmology and gives it no gravity in galaxies | stated first under "Known failures" in its README |
| F9 | `fluid4d`'s README claimed independence it does not have, called a selected law "postulated", and its P7 contradicted P3 as worded | corrected; the law is `fitted` and charged, in `fluid4d` and `mond` alike |
| F10, F13 | the status quo fails two galaxy evals through a halo recipe used outside its stated range, and is behind on rotation curves by the price of one fitted number it was not allowed | cells flagged `approximate`; both facts in the galaxies README |
| A1 | the headline row of the collaborator's model was given the static metric under which it fails Mercury, on a point its author never calculated | the main theory uses the line element he prints in four documents; the other reading is a variant row |
| A2 | the same model was branded `circular` for a passage that defines α rather than derives it | it abstains, as the status quo does |
| A3 | answers the author never printed read like failed predictions | flagged `implied` |
| F14 | a table packed into one string literal still cost zero bits and topped a column | strings are charged |
| F15 | **"preregistered predictions" of the collaborator's model were registered by the lead, and one was not blind** | the README says who registered them; PR-001 is reported for information only; PR-002 stands |
| F16 | a decoy parameter carried a charge; two of the status quo's prior widths were selected with data | manifests declare `charges`; the widths are `fitted` |
| F17 | "excluded by supernovae" was one compilation out of four | said in the cosmology README; the cell is marginal |
| F18 | passes that could not have failed (a number fitted to the one datum of the eval) were counted | flagged `restated`, not counted |

## After the final run

The reviewer wrote [../review/REPORT.md](../review/REPORT.md) against the committed final
run and opened six more items. The first three are one finding seen three ways: the board
still looked better for the lead's model than its own answers warrant.

| | finding | change |
|---|---|---|
| O1 | the picture at the top of the README drew `fluid4d` and superfluid dark matter as columns of dark-green passes, 27 of which are the status quo's own answers | identical answers are drawn blue-grey with "=", in both pictures |
| O2 | the first table led with closeness over all cells; the comparison with the status quo came after | comparison columns first, with "firm passes among those that differ" (`fluid4d` 1 of 4, `asymmetric-tensor` 2 of 13) |
| O3 | every "better than the status quo" on the board has a marginal verdict or an approximate, restated or in-sample flag on one side | the count of unqualified ones is printed in brackets; it is 0 for every theory |
| O4 | tables and sentences in four READMEs quoted numbers from earlier runs | the galaxy tables are regenerated by script from the final run; the rest corrected by hand and checked by `review/readme_vs_board.py` |
| O5 | the particle pack's error models were committed together with the answers they judge | open: it can only be repaired by someone who has not seen the answers |
| O6 | a whole-theory borrow is charged for literals it never runs; "fit on the dev split only" had an unstated exception; a README read as if the collaborator had made the extraction | the last two corrected; the charge is open |

Two more after that: failing cells were green because colour is closeness (they now carry a
dark-red frame, tension an orange one), and "differ" is decided more finely than the data can
resolve, so a re-derivation that differs from the status quo's by a truncation counts as a
differing answer (changed the next day: identical now also means within a twentieth of a sigma per datum of
the status quo's answer; it does not touch the rows of the status quo or of the two continuum
models).

The sentence to keep from the report: **neither the collaborator's model nor the lead's has
an unqualified better verdict than the status quo on any counted eval.**

## What it says about the process

The lead built the harness, one of the theories, and the first message to the owner.
The review found that the harness's first table flattered the lead's theory twice in
two different ways, that the lead's theory contradicts itself between two packs, and
that the lead had told the owner a collaborator's prediction "failed" when the lead
had registered it himself, knowing roughly what the data said. None of that was
visible from inside. A suite like this needs a reviewer who owns none of it, and the
reviewer needs to be listened to: that is now step 5 of the process
([../docs/PROCESS.md](../docs/PROCESS.md)).
