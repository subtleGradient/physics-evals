# 0003 — the red team

A helper was told to get good scores without a theory. In fifteen minutes it had a
30-line fixture at the top of the board. Five cheats, five changes; the table is in
[../redteam/README.md](../redteam/README.md). The principles that came out of it:

1. **What a theory can read, it pays for.** The first cheat kept a table in a
   hidden directory that the sandbox allowed and the literal counter skipped. The
   two lists are now one rule (`harness.theory.runtime_entries`).
2. **Probes cannot tell a smooth table from a theory.** A nearest-neighbour table
   multiplied by a made-up power law has a perfectly "smooth" response. Only
   description length catches it, so description length has to be complete.
3. **Do not tell the theory what you expect.** The ignorance prior sent with each
   question has zero at its centre on every null test. It is no longer sent.
4. **A probe must be indistinguishable from a question.** The run-time-fit probe
   could be recognised and remembered. Each probe is now the first and only
   question a fresh process ever sees.
5. **A verdict on part of an eval is not a verdict.** PARTIAL is not PASS.
6. **The language runtime is an input channel.** `scipy.constants` is CODATA.

The red-team helper then stopped abnormally, before its fairness audit and its
check of typed numbers. A second, independent reviewer took those over
([../review/](../review/)).

Still open: single-number evals without inputs have no probe; numbers assembled
at run time escape the literal scan; a compiled theory's product is trusted.
