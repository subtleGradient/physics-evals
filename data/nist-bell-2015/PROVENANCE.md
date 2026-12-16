# data/nist-bell-2015

NIST loophole-free Bell test of September 2015 (Shalm et al., Phys. Rev. Lett. 115, 250402; arXiv:1511.03189).

| file | what | source |
|---|---|---|
| `counts.csv` | sixteen counts per run and per pulse aggregate: for each setting pair (ab, ab', a'b, a'b') the number of trials with (Alice click, Bob click), (click, none), (none, click), (none, none) | written by `extract_counts.py` from `~/Uploads/16_nist-loophole-free-bell-data/Peters_Data_Calculations/Diagnostic_Statistics/*.xlsx` (row 1 of each sheet); the sha256 of each spreadsheet is in the file |
| `shalm2015.yaml` | the state, analyser angles, efficiencies, background and pair probabilities, visibilities: **typed** from the arXiv PDF, with page and place for each number | `~/Uploads/18_arxiv-quantum-foundations-papers/bell-tests/Shalm-2015_NIST-loophole-free_1511.03189.pdf` |
| `extract_counts.py` | the extraction, with the layout of the spreadsheets and how it was inferred | written here |

What the counts are. They are the NIST analyst's own counts (the folder is named `Peters_Data_Calculations`;
P. Bierhorst is an author of the paper), one spreadsheet per run. They are not recounted from time tags here:
the deposit as supplied holds one processed HDF5 file
(`processed_compressed/hdf5/2015_09_18/03_31_..._training...hdf5`), which is the run that
`The_Rate_Estimates_File.xlsx` marks "BAD SET, DO NOT ANALYZE", and its click arrays are empty. The larger
`*_ALL*.xlsx` files of the same folder hold the same counts in blocks of trials; they were not summed here.

Which run is the published one. `The_Rate_Estimates_File.xlsx` lists for the run `02_31 ... ClassicalRNGXOR_3`
the "cut pts" 2376, 7211, 12127, 16979; these are the N_stop of the paper's Table I (page 8) for one, three,
five and seven pulses. The counts in `counts.csv` are for the whole run, not cut at N_stop: for five pulses
N(++|ab) is 6541 here and 6378 in Table I.

Sheet names count pulses from 0: the paper's "pulses 4 through 8" is sheet `34567`.
