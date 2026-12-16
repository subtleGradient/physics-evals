# electromagnetism/kaufmann-1906 (a historical record: shown, not counted)

**What is asked.** Kaufmann sent the β rays of radium through crossed electric and magnetic fields and
photographed the curve they drew. The magnetic deflection of a ray measures its momentum per unit charge;
the electric deflection then measures its speed. The eval gives the first for nine points of the curve
and asks for the second.

**Why it is here.** It was the first experiment on how the inertia of a body grows with its speed, and in
1906 it was read as a refutation of Lorentz's and Einstein's theory in favour of Abraham's rigid electron.
Planck recomputed the experiment from Kaufmann's published apparatus constants and showed that the data
fitted neither theory, and that the fastest rays came out faster than light. The eval is Planck's table.

**The data.** `data/classic-experiments/kaufmann_planck_1906.yaml`: nine observed pairs of deflections
(Kaufmann's Table VI as Planck quotes it), Planck's apparatus constants, and his two theoretical columns.
`build.py` turns the magnetic deflection into a rigidity and the electric deflection into a speed; how,
and what that assumes, is in its docstring and in `eval.yaml`. No theory of the electron's mass and no
value of e/m enters the reduction.

**Why it is not counted.** The source prints no errors, so the error model is ours (3.4 % of the speed:
the amount by which the data contradict themselves at the fast end). And the data are known to be
wrong: they put the fastest rays at 1.03 c. An eval that every theory fails because the measurement is
off says nothing about the theories. It is shown so that a reader can see what the famous disagreement
looked like, and how much closer "twice as good" (Abraham, in the discussion Planck's paper records) was.

**What is scored by whom** (with today's e/m; expected before running, from the table in `build.py`'s check).

| theory | stiffest ray (observed 1.03) | softest ray (observed 0.594) | expected |
|---|---|---|---|
| status-quo, classical-electrodynamics (relativistic momentum) | 0.924 | 0.527 | fail, 3 standard errors per point |
| abraham-rigid-electron | closer to the points than relativity by about 4 % of the speed | | fail or tension |
| constant mass (no row answers this) | 2.42 | 0.621 | fails at the fast end by a factor 2.3 |

**Who is favoured by this eval existing.** Abraham's theory, which is wrong, is favoured over special
relativity, which is right. That is the reason the eval is not counted and the reason it is worth showing:
a board that only kept the experiments its favourite passed would be hiding this one.

**Known weaknesses.**
- The error model is ours and the verdicts depend on it; with 10 % every electron theory would pass and
  only a constant mass would fail.
- Kaufmann's own paper, with his estimate of errors, is not in the owner's files. Neither are the later
  experiments that agreed with relativity.
- One apparatus calibration is common to the nine points, which are scored as independent.
- The translation's table has one entry with a missing digit (u = 1,23 in the seventh row); it is not used.
