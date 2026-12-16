# data/zenodo-quantum — what is used from upload folder 17 (eight Zenodo records on quantum foundations)

Nothing is vendored here and nothing is typed: the evals read the record files directly from
`~/Uploads/17_zenodo-quantum-foundations-data/` and carry the sha256 of each file in their eval.yaml.
This page says what each record holds and what was done with it.

| record (folder name) | what it holds | used by |
|---|---|---|
| HOM_quantum-dot_hollow-core-fibre_18234291 | four coincidence histograms of a pulsed quantum-dot source (behind one beam splitter, and in an interferometer with a one-period delay), each with and without "laser"; count rates of a BB84 link in polarization and time-bin coding; a fibre attenuation curve. No description file. | quantum/hom-quantum-dot (the four histograms) |
| Innsbruck_Bell-test_Weihs-1998_7185335 | time tags (detection time, setting, detector) of both stations for the runs longdist30 to 37 and four runs with static polarizers (bellstat0 to 3); the experimenters' evaluation files (`*_R.dat`: shift, window, correlations, S) for some forty runs and scans; random-number-generator test data | quantum/bell-innsbruck-raw (the time tags of longdist30 to 37; the evaluation file of longdist35 is quoted in the README as a check and is not an input). The coincidence window is typed from the paper in `weihs1998_analysis.yaml` and checked by `check_typed_numbers.py`. |
| Munich_atoms_Bell-test_Rosenfeld-2017_22936124 | event files of the 2016 atom–atom Bell test | quantum/bell-munich-raw (second session) |
