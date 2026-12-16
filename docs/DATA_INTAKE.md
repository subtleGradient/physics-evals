# Data intake: from a file in `~/Uploads` to a counted eval

The order matters. Steps 1–4 happen before any theory is run on the eval; that is what makes the
error model blind (journal/0008).

1. **Provenance.** Copy or derive the data into `data/<source>/` with a `PROVENANCE.md`: the file
   in `~/Uploads` it came from, its sha256, the page, table or query it was taken from, and who typed
   or extracted it. Numbers typed from a PDF get a `check.py` that finds each one in the
   `pdftotext` output (`data/nufit-6.0/check.py` is the pattern), and a second person checks them
   later (`review/typed_numbers_checked.md`). Nothing is typed from memory; a number that has to be is
   marked `from memory` in the file and in the eval's README.
2. **Observable.** Name the question in the pack's `OBSERVABLES.md` (inputs, outputs with units,
   which evals use it). One observable serves every eval that asks the same question; a theory
   implements it once.
3. **The eval.** `evals/<pack>/<name>/eval.yaml` (question, outputs with their priors, scoring rule,
   `data:` entries with sha256, `theory_laden:` list, `status_quo_note:`), `build.py` (cases from the
   data, nothing else), `README.md` (question, data, **error model with its justification**, what the
   eval cannot do). Write the error model from the data paper's own uncertainties first; every
   addition to it is a choice and is listed in the README as one.
4. **Red test.** `./pe selftest -e <pack>/<name>`: noise must fail, the oracle must pass and be
   caught, a mutated answer must be detected, malformed answers rejected, provenance verified.
   Commit the eval now, before any theory answers it.
5. **Theories.** The status quo first, at the leading practical order, every adjusted number
   declared `fitted` with `fitted_on`; a number fitted to the eval's own data makes the cell
   `in-sample`, and as many numbers as data makes it `restated` (not counted). Then the theories
   whose scope covers the eval; the others show *out of scope*.
6. **Run and look.** `./pe run -e <pack>/<name>` with probes, read the flags, then
   `tools/final_run.sh` when the pack is done. Record the new eval in the journal with what it
   changed on the board.

What disqualifies data: no uncertainties and no way to justify a model for them; a quantity that
exists only inside one theory's fit with no stated definition outside it; a table whose values were
computed from a theory on the board (the Gaia white-dwarf masses, for example, come from a mass–radius
relation, so an eval on them would test the relation against itself).
