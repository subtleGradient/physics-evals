# data/weihs-1998

The Innsbruck Bell test with fast random switching of the analysers (Weihs et al., Phys. Rev. Lett. 81, 5039
(1998); arXiv:quant-ph/9810080).

| file | what | source |
|---|---|---|
| `longdist35_R.dat` | the experimenters' coincidence evaluation of one 10 s run (file dated 09.02.99): time shift and window, the 4x4 matrix of coincidence counts between Alice's and Bob's four channels, singles, histogram | copied unchanged from `~/Uploads/17_zenodo-quantum-foundations-data/Innsbruck_Bell-test_Weihs-1998_7185335/Alice/` (Zenodo record 7185335) |
| `scanblue1_R.dat`, `scanblue_R.dat` | two evaluations of scans of the bias voltage of one modulator: per voltage the singles, sixteen coincidence counts, four correlations and S | the same folder; not used by an eval yet |
| `weihs1998.yaml` | analyser angles, the visibility "about 97%", and the published S of the typical run: **typed** from the arXiv PDF with page and place | `~/Uploads/18_arxiv-quantum-foundations-papers/bell-tests/Weihs-1998_Einstein-locality_quant-ph-9810080.pdf` |

Why `longdist35`. The paper (page 4) gives "a typical observed value" S = 2.73 +- 0.02 for 14700 coincidences
in 10 s. Of the run files in the deposit, `longdist35_R.dat` prints S = 2.728 +- 0.024 with 14573 coincidences,
and its header file (`Timetags/longdist/longdist35_H.txt`) says "Messzeit 10s". The identification is ours;
the deposit does not say which file the paper used. The other `longdist*` files carry no record of their
analyser settings and are not used.

The coincidences in the file were found by the experimenters (window 2 ns, shift 3.8 ns, chosen by them
after the run, as the paper says). The time tags of this run are in the deposit
(`Alice/Timetags/longdist/longdist35_*.dat`, `Bob/...`, about 3 MB and 0.8 MB per side, binary, format undocumented) and were
not re-analysed here.
