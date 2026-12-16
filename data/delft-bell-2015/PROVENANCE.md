# data/delft-bell-2015

The first Bell test that closed the detection and locality loopholes together (Delft, 2015): two electron
spins in diamonds 1.3 km apart, entangled by an event-ready scheme, 245 trials.

| file | what | source |
|---|---|---|
| `hensen2015.yaml` | the read-out angles, the eight counts of correlated and anti-correlated outcomes per pair of inputs, and the printed totals that check them; **typed**, each entry with its page | `~/Uploads/01b_arxiv-outsider-toes/thooft-cellular-automaton/test__1508.05949.pdf` (arXiv:1508.05949v1), sha256 3d24774af5c90c7b86a282eb6a631ab092a0c65177abdf5ad7f26cb7b2afd17d |

Typed by the helper pk-limits on 2026-12-16. The eight counts (46, 7; 63, 16; 46, 16; 10, 41) are the numerals
printed above the bars of Fig. 4a; the PDF's text layer does not contain them, so they were read from the
rendered page. They are typeset numbers, not values read off an axis, and three numbers printed in the text
check them: the sum 245 (trials), 46 + 63 + 46 + 41 = 196 (the paper's k), and the CHSH sum 2.42. To re-read:
`pdftoppm -f 6 -l 6 -r 200 -png <pdf> page`, upper right of the page.

The raw event record of this experiment is public (from memory: 4TU.ResearchData) but is not on this machine.

Who is favoured by these data being on the board: nobody decisively. The experiment's own p-value against
local realism is 0.039; see the eval's README.
