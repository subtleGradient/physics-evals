# geiger-nuttall-1911

The empirical Geiger–Nuttall law as a row: **log10 T = a + b log10 Q**, one straight line for all alpha
emitters, with a and b fitted on the dev split of `nuclear/alpha-decay-half-lives` (93 nuclides).

It is here as the baseline for that eval. The decay energy is an input there and carries most of the 33
decades of half-life, so any monotonic rule in Q gets a high closeness. This row shows how much: what the
tunnelling formula (the status quo's answer, with no number fitted to alpha decay) adds over it is the
dependence on the charge of the nucleus, which takes the scatter from 3.7 decades (this row, all 133 cases; 4.1 on the
holdout) to 0.4 decades around a constant offset of 1.1 decades (the status quo: half-lives too short by a
factor of 13, the formation probability it does not compute). Closeness: 24 % for this row, 34 % for the
status quo. This row's stated verdict passes because its stated error is its own scatter, 3.6 decades; that
pass says the line is honest about being vague and nothing more.

What is claimed: nothing beyond the line. What is fitted: both numbers and the stated error, on the data
the eval asks about; the dev cells are in-sample and the holdout is the honest reading. What fails: the
strict verdict, by a very large factor. The law as published (1911) was one line per radioactive series in
the range of the particles in air; this row uses one line in all and the energy in place of the range
(Geiger's rule, range ∝ v³). The reference is from memory and unchecked; the paper is not in the uploads.
