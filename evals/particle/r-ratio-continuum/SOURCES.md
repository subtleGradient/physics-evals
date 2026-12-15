# Sources: r-ratio-continuum

## Data

| file | content |
|---|---|
| data/r_continuum.csv | 175 measurements of R in three windows, with statistical, normalisation and point-to-point uncertainties, experiment code, reference and the line number in the source file |

Source: `~/Uploads/27_pdg-hadronic-cross-sections-rratio/hadronic-xsections/rpp2022-hadronicrpp_page1001.dat`
(Particle Data Group 2022, "sigma and R in e+e- collisions" data file, 1400 points, compiled by the COMPAS
group, IHEP Protvino; format described in its header and in hep-ph/0312114).

Extraction: `python3 extract.py` parses every data line of the file (1400 found, as the header announces),
keeps the points inside the windows and writes the CSV. Typed in the script: the window edges and the one
unit quirk below. Columns used: E(cm), R, +-stat, norm.(%), ShortCode, Reference, sys(ptp,%) (all
continuation lines of a point are summed in quadrature).

## What the numbers are

R = sigma(e+e- -> hadrons) / (4 pi alpha^2 (hbar c)^2 / 3s): the measured inclusive hadronic cross-section,
corrected by each experiment for initial-state radiation and vacuum polarisation, in units of the
lowest-order point-like muon-pair cross-section. The denominator is a fixed function of s, so this is a
measured cross-section, not a theory-assisted quantity. The radiative corrections applied by the experiments
use QED (and, at the highest energies, the electroweak theory) and an assumed shape of R below the
measurement energy; that dependence is weak (per cent level) and is part of the quoted systematics.

## Windows (chosen from spectroscopy, before looking at any theory)

| window | sqrt(s) / GeV | points | why these edges |
|---|---|---|---|
| uds | 2.0 - 3.0 | 20 | above the rho(1700)/phi(1680) region where the PDG file switches from sums of exclusive channels to inclusive data; below the J/psi (3.097) |
| udsc | 5.0 - 9.3 | 40 | above psi(4415) and the structures up to 4.7; below the Upsilon(1S) (9.460) |
| udscb | 12.0 - 65.0 | 115 | above Upsilon(11020); below the Z resonance region |

Left out: everything below 2 GeV (resonances); 3.0-5.0 GeV (J/psi, psi(2S), open-charm resonances);
9.3-12 GeV (Upsilon family; one point at 11.09 GeV sits between the window edges); the Z pole and LEP2
(88-209 GeV: the compilation's values there are peak cross-sections and need the Z line shape with
radiative corrections).

Experiments inside the windows: BES (BAI 00C, BAI 01), KEDR (ANASHIN 18A), Crystal Ball (EDWARDS 90), MD-1
(BLINOV 93), LENA (NICZYPORUK 82), PETRA and PEP (NAROSKA 87, ADEVA 86, ALTHOFF 84F/84H, BRANDELIK 79F,
BEHREND 87D, BRAUNSCHWEIG 90, BARBER 79H/82C, VONZANTHIER 90, FERNANDEZ 85), TRISTAN (YOSHIDA 87, KUMITA 90,
ADACHI 90, ABE 90, ABE 93B, MIYABAYASHI 95).

## Judgment calls

- **Unit quirk (typed rule).** For the KEDR 2018 entries (ShortCode `ANASHIN 18A`) the `sys(ptp,%)` column
  holds 0.04-0.16. Read as per cent this would be a 0.05% systematic, which no R measurement approaches;
  read as an absolute uncertainty of R it is 2-7%, the size of KEDR's quoted systematics. It is treated as
  absolute. All other entries are treated as per cent, as the header says.
- Covariance: statistical and point-to-point systematic uncertainties independent; the `norm.(%)` value
  fully correlated between all points with the same ShortCode (as a fraction of the measured R). The file's
  header warns that "if a normalization uncertainty varies from point to point within the same experiment
  then it is printed in the sys(ptp) column", so some of what is treated as independent here is in truth
  correlated (BES and KEDR in the first window in particular). Treating it as independent makes the test of
  the level in that window sharper than the data justify, by up to a factor sqrt(N) ~ 3 for one experiment.
- Old experiments with large normalisation uncertainties (10%) are kept; they carry little weight.
- Above 40 GeV R rises because of Z exchange. A theory with photon exchange only is tested by the points
  below that and fails the TRISTAN points; that is intended.
- split: test. The reference theory's only adjustable number here, alpha_s, is trained on the alpha_s evals.
