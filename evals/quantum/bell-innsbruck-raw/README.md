# quantum/bell-innsbruck-raw — the Innsbruck 1998 Bell test recomputed from its time tags (shown, not counted)

**What is asked.** The question of [bell-chsh](../bell-chsh/README.md), put to the raw record of the first Bell
test in which the analysers were switched at random while the photons were in flight (Weihs, Jennewein, Simon,
Weinfurter and Zeilinger 1998): what is the CHSH combination of the four correlations, given the directions and
what the source showed when both stations measured along the same direction?

**Data.** Zenodo record 7185335, in the owner's uploads (folder 17). For each run of 10 s each station wrote a
list of detection times and, for each detection, the setting of its modulator and which of its two detectors
fired. `build.py` reads the binary files of the eight runs longdist30 to 37 directly (about 390 000 detections
at Alice and 300 000 at Bob per run) and finds the coincidences itself. Nothing is retyped. The paper's
coincidence window (6 ns) is typed in `data/zenodo-quantum/weihs1998_analysis.yaml` and machine-checked
against the PDF.

**The analysis.**
1. Time differences Bob − Alice of all pairs closer than 100 ns; the centre of the coincidence peak is the mean
   of the differences within 3 ns of the fullest 0.5 ns bin, iterated twice.
2. A coincidence is a pair within 3 ns of that centre. Every such pair counts; accidentals are not subtracted.
3. E = (same detector − different detector)/total for each pair of settings, with binomial errors.
4. The eight runs are two passes through four configurations: no offset, offset at Alice, offset at Bob,
   offset at both. With one offset the settings are the paper's (0°, 45° and 22.5°, 67.5°); those four runs are
   the targets. With none or both, the stations measure along the same two directions; those four runs give
   the contrast of the source, which is the input.
5. S is the sum of three correlations minus the fourth; which is the fourth is fixed by the configuration.

**What was fixed when.** Rules 1 to 3 and the window were written down before any S was computed here. Rules 4
and 5 were not: the first version took the three runs whose headers say "offset: off off" (30, 34, 35) as the
paper's configuration and fixed one sign pattern. The first look at the eight tables of correlations showed
that this was wrong: runs 30 and 34 have two correlations near −0.95 and two near zero (the stations measure
along the same directions, S near 2 for any theory), and run 35 has the pattern of run 31, "on off", while its
header repeats "off off". The rule was rewritten as above, before any theory was run, and the runs with equal
settings became the description of the source instead of targets. A reader should treat the assignment of
configurations as made with the data in view. It does not involve S: the configurations differ by whether
two correlations vanish.

| run | header | coincidences | E(0,0) | E(0,1) | E(1,0) | E(1,1) | S |
|---|---|---|---|---|---|---|---|
| longdist30 | off off | 15291 | −0.962 | 0.127 | −0.098 | −0.918 | contrast 0.962, 0.918 |
| longdist31 | on off | 15154 | −0.729 | −0.539 | 0.634 | −0.735 | 2.636 ± 0.025 |
| longdist32 | off on | 14894 | −0.634 | 0.790 | −0.714 | −0.556 | 2.694 ± 0.025 |
| longdist33 | on on | 15080 | −0.931 | 0.163 | −0.019 | −0.940 | contrast 0.931, 0.940 |
| longdist34 | off off | 14812 | −0.971 | 0.014 | −0.027 | −0.939 | contrast 0.971, 0.939 |
| longdist35 | off off (sic) | 15145 | −0.695 | −0.611 | 0.705 | −0.700 | 2.711 ± 0.024 |
| longdist36 | off on | 15139 | −0.700 | 0.749 | −0.663 | −0.605 | 2.717 ± 0.024 |
| longdist37 | on on | 15126 | −0.945 | 0.093 | 0.045 | −0.964 | contrast 0.945, 0.964 |

(E(i, j): setting bit i at Alice, j at Bob.)

**The cases.** Two, one per configuration, each the weighted mean of its two runs: offset at Bob 2.706 ± 0.017,
offset at Alice 2.674 ± 0.037 (the two runs differ by 2.2 standard deviations and the error is scaled up by
that factor). The contrast given is 0.946 ± 0.006, the mean and scatter of the eight values above.

**Agreement with the experimenters' own evaluation.** The record holds their evaluation file of longdist35
(`Alice/longdist35_R.dat`, dated 9 February 1999): window 2 ns either side of a shift of 3.8 ns, 14573
coincidences, S = 2.728 ± 0.024. The same window here gives a shift of 3.8 ns, 14562 coincidences and
S = 2.726 ± 0.024. The paper prints S = 2.73 ± 0.02 for 14700 coincidences of a typical run.

**S against the window** (half width; coincidences and S):

| half width | longdist31 | longdist32 | longdist35 | longdist36 |
|---|---|---|---|---|
| 1 ns | 13243, 2.637 | 12904, 2.714 | 11573, 2.625 | 11868, 2.654 |
| 2 ns | 14671, 2.639 | 14318, 2.702 | 14562, 2.726 | 14562, 2.720 |
| 3 ns (used) | 15154, 2.636 | 14894, 2.694 | 15145, 2.711 | 15139, 2.717 |
| 5 ns | 15669, 2.628 | 15479, 2.682 | 15673, 2.701 | 15706, 2.716 |
| 10 ns | 16253, 2.616 | 16108, 2.656 | 16279, 2.686 | 16248, 2.698 |
| 20 ns | 17186, 2.591 | 17109, 2.622 | 17412, 2.654 | 17412, 2.640 |

Each entry has a counting error of 0.023 to 0.028. The paper gives the width of the coincidence peak as about
2 ns (FWHM). No window brings any run near 2.

**Error model (fixed before any theory was run).** Binomial errors of the correlations; weighted mean of the
two runs of a configuration with the error scaled by √(χ²/dof) when that exceeds 1; in quadrature with the
error of the contrast carried to S (2√2 × 0.0064 = 0.018), the rule of bell-chsh. Targets: 2.706 ± 0.025 and
2.674 ± 0.041.

**Fair sampling, and who is not excluded.** One photon in twenty is detected and pairs are selected by time.
The local bound of 2 holds for all pairs, or for the counted pairs if they are a fair sample. A local theory
in which detection, or the time of detection, depends on the hidden variable and the local setting is not
excluded by this experiment; this record has been reanalysed in the literature for exactly that. The row
`local-hidden-variables` assumes fair sampling, answers 2 and fails; a row that rejects fair sampling would
have to say what it predicts instead and would be scored on that.

**Who is favoured by this eval existing.** Quantum mechanics, as in every Bell eval of the pack: the answers
were known to the person who added it. What the eval adds to bell-chsh is that the printed number follows from
the public time tags, that three more runs of the same afternoon give the same, and that the source's contrast
can be taken from the record instead of the paper's "about 97 %".

**Why it is not counted.** It is the experiment behind one case of bell-chsh. One experiment is counted once.

**Known weaknesses.** The configuration of each run is inferred (see above). The two cases share their input.
Two runs per configuration is a thin basis for the error scale. The bellstat runs of the record (static
polarizers) and the runs longdist0 to 23, for which the upload has only the experimenters' evaluation files
and no time tags, are not used.
