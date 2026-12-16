# data/munich-bell-2016

Event-ready Bell test with two trapped rubidium atoms 398 m apart (Rosenfeld et al., Phys. Rev. Lett. 119,
010402 (2017); arXiv:1611.04604).

| file | what | source |
|---|---|---|
| `Bell_2016-04-15_9_pairs.csv` | every valid atom-atom event of the run started 15 April 2016: time, heralded Bell state, setting and result in each laboratory | copied unchanged from `~/Uploads/17_zenodo-quantum-foundations-data/Munich_atoms_Bell-test_Rosenfeld-2017_22936124/Bell_2016-04-15/` (Zenodo record 22936124, the group's own archive of the former public server) |
| `Bell_2016-06-14_16_pairs.csv` | the same for the public run started 14 June 2016 | the same record, `Bell_2016-06-14/` |
| `Readme_measurement_files.txt` | the group's description of the columns | `Bell_2016-04-15/Readme.txt`, unchanged |

No number in this folder is typed. The eval counts the events itself. Two things are taken from the paper
(`~/Uploads/18_arxiv-quantum-foundations-papers/bell-tests/Rosenfeld-2017_Munich-atoms_1611.04604.pdf`) and
are in `evals/quantum/_shared.py`, not in a data file, because they are definitions and not measurements:

- the analyser angles, alpha = 0, alpha' = 90, beta = -45, beta' = 45 degrees in spin space (PDF page 2, left
  column, below Eq. (1); the same labels head Tables S8 and S10, PDF pages 26 and 27);
- the number of events per heralded state, 5000, fixed by the experimenters before each run (PDF page 4,
  right column: "We chose 5000 events for each prepared atomic state").

Check made here: the first 5000 events of each state in each file, counted by `evals/quantum/_shared.py`,
reproduce every integer of Table S8 (April run) and Table S10 (June run) of the Supplemental Material,
with result 1 = "up" and result 0 = "down". The files hold 5147 + 5054 and 5082 + 5120 events; the
events after the 5000th of a state are not used, as in the paper.
