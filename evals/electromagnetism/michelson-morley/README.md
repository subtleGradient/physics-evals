# electromagnetism/michelson-morley (shown, not counted)

**Status.** `counts: false` (the reviewer's finding, accepted): this is the question of
`lorentz/light-speed-isotropy` on the instruments of 1887 and 1907. The targets are the authors' verbal
bounds around zero, not a fitted amplitude with a published error, and counting it would hand a second
pass, at chi-squared zero, to every row that already passes the modern eval for the same claim. It is
shown as history.

**What is asked.** The question of `lorentz/light-speed-isotropy`, put to the two interferometer
experiments that first answered it: Michelson and Morley's of 1887 (arms of 11 m by repeated reflection,
on a stone slab floating on mercury) and Morley and Miller's larger instrument on a hill near Cleveland,
reported in 1907. By what fraction does the two-way speed of light across the laboratory's motion exceed
that along it?

**The data.** Each paper states the displacement of the fringes that a stationary ether would produce
(0.4 and 1.53 fringe widths) and bounds the observed displacement as a fraction of it: "certainly less
than the twentieth part of this, and probably less than the fortieth part" (1887); "probably certain to
one eightieth part of the whole" (1907). The targets are zero with those "probable" bounds as standard
errors.

**What is scored by whom.** The eval reuses the observable of the Lorentz pack, so every row that answers
that eval answers this one.

| theory | answer | expected |
|---|---|---|
| status-quo and the rows that borrow its Lorentz module; ether-lorentz | 0, with the right response to the handle | pass |
| ether-rigid | (v/c)²/2 = 5·10⁻⁹ | fail, 40 and 80 standard errors |

**Who is favoured by this eval existing.** Special relativity and Lorentz's contracting ether, equally.
It was added knowing their answers and the rigid ether's (they are named under `selected_for`): this is the
most famous null result in physics, and it is here because the board's historical rows should face the
experiments of their own time, not only the cavities of 2009.

**Does a verdict depend on the reading of the errors?** No; see `eval.yaml`. The passes could not have
failed (the targets are zero and so are the answers); what the eval shows is the failure of the rigid
ether on the experiment built to detect it.

**What is not here: Miller's positive result.** The lead's brief asked whether Dayton Miller's later claim
of a small positive drift (Mount Wilson, 1921-26; his 1933 review) can be an eval. It cannot be built from
the owner's files: the file named "Final Report on Ether-drift Experiments" is the Morley-Miller note of
1907, which reports no drift, and Miller's own papers are not there. Posing his claim from memory, with the
later re-analyses that explained it away, would be judging him from hindsight without his numbers.

**Known weaknesses.**
- The targets are the authors' summaries, not their tables. The 1887 paper prints its readings (noon and
  evening, six days); they were not typed.
- The "sun" frame is the only one asked. Against the frame of the cosmic background the same bounds are
  150 times stronger in units of the expectation, but no experimenter of 1887 could have said so.
- The light travelled in air.
