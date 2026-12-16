# becquerel sample spectra

Raw gamma-ray pulse-height spectra (counts per channel) distributed as test samples with the
`becquerel` package (Lawrence Berkeley National Laboratory and UC Berkeley; licence in LICENSE.txt,
the package's description of each file in INVENTORY.md). Supplied to this project by the repository
owner on 2026-12-16 (Uploads/01_becquerel-gamma-spectra-hpge-nai/becquerel/). Files are byte-for-byte
copies; two were renamed.

| file here | file in the upload | what it is | sha256 |
|---|---|---|---|
| `Mendocino_07-10-13_Acq-10-10-13.Spe` | `tests/samples/` same name | kelp sample in a Marinelli beaker, ORTEC PopTop HPGe in a lead cave, 8192 channels, acquired 2013-10-11, live time 595642 s | da89b7118abb39b220720c38c6111a2710031ac1c09bcdce1b2258a4ee452517 |
| `cave_background_2017.spe` | `tests/samples/1110C NAA cave background May 2017.spe` | background in a lead cave, ORTEC PopTop HPGe, 16384 channels, 2017-04-26, live time 437817 s | 37c6abf313543aeb3443984c1478741dab2a2cc0c83cd681e0469e6cc635f992 |
| `cave_pottery_2017.spe` | `tests/samples/1110C NAA cave pottery.Spe` | neutron-activated pottery fragment, same detector, 2017-04-25; vendored, used by no eval yet | ce76d766a074cdf55c5e1db54034b1eeba1a447902fbaaf42548213fb0f6c1c7 |
| `half_moon_bay_2014.spe` | `tests/samples_converted/01122014152731-GT01122014182338-GA37.4963000N-GO122.4633000W.spe` | Canberra Falcon 5000 HPGe on the beach at Half Moon Bay, CA, 4096 channels; a text conversion of the binary `.cnf` file made by whoever assembled the upload | 382d707afc768e91605f051f47fc1352deb29f4843b108367bce28725efadb73 |
| `Alcatraz14.spe` | `tests/samples_converted/Alcatraz14.spe` | ORTEC Trans-SPEC HPGe on Alcatraz Island, CA, 8192 channels, 2012-09-17, 900 s; a text conversion of the binary `.Spc` file made by whoever assembled the upload | 790d687d9e673f418d150a93f4b6f76a8db5b657cde45960f4ef9f0a00437f02 |

Dates, live times and channel counts are from the file headers. The energy calibration stored in each
file is used only as a first guess for where to look for the calibration lines; the evals fit their own
scale (evals/radiation/_shared.py).

Not vendored from the same upload: a CsI spectrum with Ba-133 and Cs-137 (`SGM102432.spe`), a NaI
background, a simulated spectrum, synthetic `.iec` files and a 25 MB list-mode file. None is used.
