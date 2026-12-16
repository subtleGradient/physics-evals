# data/superk-proton-decay-2016

Super-Kamiokande's search for p -> e+ pi0 and p -> mu+ pi0 in 306.3 kiloton-years (April 1996 to March 2015).

| file | what | source |
|---|---|---|
| `table1.yaml` | exposures, selection efficiencies, expected backgrounds and observed counts per detector period and momentum box (Table I); total systematic errors (Table II); the total backgrounds printed in the text; **typed** from the text layer of the PDF, each entry with its page | `~/Uploads/01c_arxiv-outsider-toes/gut-proton-decay/test__1610.03597.pdf` (arXiv:1610.03597v2, 21 Dec 2016), sha256 ed51fbcca02c7d3a163247e7dacc28a9569232da8d2e652159ebcd723175bdf1 |

Typed by the helper pk-limits on 2026-12-16; 66 numbers (8 exposures and their total, 16 efficiencies with 16 errors,
16 backgrounds with their errors, 6 background totals, 16 counts, 13 systematic percentages, 2 printed limits).
What the eval uses: the four exposures, the sixteen efficiencies, the six background totals of p.5, the sixteen
counts and the efficiency and SK-IV background systematics. The per-period backgrounds and the efficiency
errors are typed for the reviewer and for cross-checks (the per-period backgrounds sum to the printed totals
within rounding: 0.55 against 0.54 and 0.82 against 0.82 in the high-momentum boxes).

The printed lifetime limits (1.6e34 and 7.7e33 years) are in the file, marked "NOT a target": the eval scores
counts, and compares its own reduction with the limits only in `meta` and in its README.

Who is favoured by these data being on the board: theories that conserve baryon number.
