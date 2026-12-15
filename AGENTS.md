# For AI assistants working in this repository

Read `SPEC.md` (the contract) and `docs/PROCESS.md` (the method) before changing
anything. Then:

1. **Pick one role per change**: eval author, theory author or harness
   maintainer (`docs/PROCESS.md`, "The three roles"). Do not edit an eval and a
   theory in the same commit. When several contexts work in parallel, give them
   different roles and different directories.
2. **Start from the numbers.** `python3 -m pe run` then
   `python3 -m pe explain <theory> <eval>`. Aim the change at a specific pull.
3. **Never put a measured value in a theory**, and never from memory anywhere.
   Theories get inputs, `ctx.const` and their declared parameters. Evals get
   data from files with provenance in `SOURCES.md`.
4. **No unit conversions inside theories.** Quantities arrive in one coherent
   unit system; the units probe will re-ask in another.
5. **Every new eval must hold the controls**: noise fails it, the reference
   passes it (or `reference: null` with the reason). `python3 -m pe check`.
6. **After an eval changes**, regenerate both lookup controls:
   `python3 tools/make_lookup.py && python3 tools/make_lookup_smart.py`.
7. **Commit results with the change that produced them**: `results/latest.json`,
   `results/history.jsonl`, `LEADERBOARD.md`, `results/skill-matrix.png`.
   `python3 -m pe diff` before committing; explain any regression in the
   commit message.
8. **Say what a theory does not do.** `raise Declined("reason")` is an honest
   answer and is shown as "no prediction". A guess dressed as a derivation is
   not.

Useful commands:

```sh
python3 -m pe list                       # capabilities, evals, theories
python3 -m pe run                        # everything; writes results/ and LEADERBOARD.md (a few minutes)
python3 -m pe run -t <theory>            # one theory, merged into the stored results
python3 -m pe run -e <domain> --out f.json && python3 -m pe check --results f.json   # scratch run
python3 -m pe explain <theory> <eval>    # route, parameters, largest pulls
python3 -m pe diff                       # verdict flips and skill moves since the last commit
python3 -m pe check                      # the controls
python3 -m pytest -q tests               # harness self-tests, review regressions, Lean cross-check
bash formal/run.sh --quick               # rebuild and judge the Lean proofs (needs the Lean toolchain)
```
