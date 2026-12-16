# data/quantum-dot-hollow-core-fibre

Four coincidence histograms copied unchanged from
`~/Uploads/17_zenodo-quantum-foundations-data/HOM_quantum-dot_hollow-core-fibre_18234291/`.

| file | what the file itself says | sha256 |
|---|---|---|
| `g2.txt` | header `"Time differences (ps)"  "Counts per bin"`; 7000 rows, -175000 ps to +174950 ps in steps of 50 ps | 529ada33aa94c071ff19298a6c44d80970095859a5a54eb26a1b38ea0ea2851b |
| `g2_with_laser.txt` | the same columns and range | 91edd6a5cb09e3bca0f403294709adbc528819237a1d8cdd898a5994f8ed29fd |
| `hom.txt` | the same columns and range | 3f273c660e507aa70d90a9af72a75c257b8c45c4f2b32f9912b34522a928998c |
| `hom_with_laser.txt` | the same columns and range | 0d87a06b7b87164e7eb1758c5f2a2c6f5a5964c7151016f53b7b8ee698846ce4 |

**What is not known.** The folder holds no README, no paper and no settings file, and a search of the uploads
for "hollow-core" and for the record number finds nothing about it. Authors, title, date, the emitter, the
repetition rate, the interferometer, the polarisation settings and the meaning of "with laser" are not stated
anywhere on this machine. The folder name (given by whoever assembled the uploads) says "HOM", "quantum-dot",
"hollow-core-fibre" and carries the Zenodo record number 18234291. Everything else the two evals say about
the apparatus is read from the histograms and is declared as our reading in their `theory_laden`.

No number in the two evals is typed: targets and errors are computed from these files by
`evals/quantum/_photon_peaks.py`.

Left in the uploads folder and not used: `BB84_polarization_countrates.json`, `BB84_time_bin_countrates.json`
(count rates per prepared and measured state of a key-distribution demonstration) and
`fiber_attenuation_experimental_data.txt` (attenuation in dB/km against wavelength).
