# data/big-g: measurements of Newton's constant with macroscopic bodies and with cold atoms

Every number in `g_measurements.yaml` was typed by `pk-cross` on 2026-12-16 (UTC) from two files in the owner's
uploads, read as text with `pdftotext -layout`. Nothing is from memory. Re-read by a second reader (see the last item below).

| block | source on this machine | what was read | where |
|---|---|---|---|
| `table_ii` | `~/Uploads/12_arxiv-tabletop-classic-experiments/gravitational-constant/G_recent-measurements-table_1505.01774.pdf` (Schlamminger, Gundlach and Newman, arXiv:1505.01774v2, published as Phys. Rev. D 91, 121101) | all 21 rows of Table II: identifier, G, its standard uncertainty, device, mode, mean date of data taking | PDF page 5 |
| `table_ii.table_iii_straight_line` | the same file | Table III, row "straight line": the constant fitted to the 17 independent values, its chi-squared and degrees of freedom | PDF page 5 |
| `atom_interferometer` | `.../gravitational-constant/G_cold-atoms_Rosi_1412.7954.pdf` (Rosi et al., arXiv:1412.7954v1, published as Nature 510, 518) | G and its uncertainty (abstract, page 1; statistical and systematic parts, page 6), the isotope (page 3), the pulse separation (page 14), the separation of the clouds (pages 4 and 14), the source mass (page 5), the differential phase (page 5), the dates (page 5) | pages as listed in the file |

Things a checker should know:

- Table II prints G with a thin space after the third decimal ("6.674 255"); the file has no space.
- The LENS-14 row of Table II (6.67191, 0.00099) is the value of the abstract of Rosi et al.; the two files agree.
- Table II lists the two BIPM experiments three ways each. The rows ending in `s` and `c` are the two methods of one
  apparatus and are not independent of the row ending in `sc`; the eval uses the `sc` rows, as the paper's own fits do.
- The test `evals/cross/tests/test_big_g.py` recomputes the weighted mean and chi-squared of the 17 independent values and
  compares them with the printed Table III (6.67413, 335 for 16 degrees of freedom). A typing error in any precise row
  would show there.
- The other two files of the folder are the original papers of two rows and were not used for typing.
  Schlamminger et al. (gr-qc/0609027, abstract) print 6.674252(109)(54); Table II prints the UZH-06 row as 6.67425 ± 0.00012.
  Gundlach and Merkowitz (gr-qc/0006043, abstract and Eq. 7) print 6.674215 ± 0.000092; Table II prints the UW-00 row as
  6.674255 ± 0.000092. The two UW-00 numbers differ in the fifth decimal (6 ppm). The eval uses Table II as printed, because
  it is the source the eval names; no file on this machine explains the difference. Confirmed by the reviewer (audit-evals-a).
- Re-read by audit-evals-a on 2026-12-15 (PST): all 21 rows of Table II, the Table III line and every number of the
  `atom_interferometer` block identical to the reviewer's own extraction (review/typed_numbers_checked_3.md).
- Not on this machine: the 2018 measurements (HUST, two methods at 12 ppm) and any later atom-interferometer value.
