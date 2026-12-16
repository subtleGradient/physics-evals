# hydrino-gutcp

R. Mills's "grand unified theory of classical quantum mechanics" (CQM, GUT-CP) and its hydrino states, as far as the
one source on this machine allows: A. Rathke, *A critical analysis of the hydrino model*, New J. Phys. 7, 127 (2005),
arXiv:quant-ph/0505150 (`~/Uploads/09_arxiv-hydrino-critique/hydrino-gutcp/`). Page numbers are of that PDF.
**None of Mills's own texts is on this machine.** The row scores what the critique reports him to claim and nothing
recalled from elsewhere.

## What is claimed (as reported, p. 2-4)

- The electron of an atom is a classical charge density on a sphere of fixed radius, the "orbit sphere", obeying a
  classical wave equation with a quantisation condition like Bohr's. The theory is presented as deterministic and
  Lorentz invariant.
- For the known states of hydrogen the radius of the sphere is the radius of the corresponding Bohr orbit.
- Hydrogen has further states, **hydrinos**, of radius q a_H and binding energy W_q = W_1 / q^2 for fractions q, with
  W_1 = 13.6 eV. The ordinary ground state is metastable and decays to them without radiation in a collision with
  a "catalyst". The lowest state is set by the orbital speed not exceeding c.

`derivations/hydrino_table.py` prints what that means: 54.4 eV for q = 1/2, 122.4 eV for q = 1/3, up to 255 keV
for q = 1/137 (our arithmetic from the reported formula and the harness's constants; the limit p <= 1/alpha is
the speed p alpha c of a Bohr orbit of radius a_H / p).

## What is computed here, and whose it is

| observable | answer | whose |
|---|---|---|
| levels of hydrogen, different shells | Bohr's formula with reduced mass | **borrowed** from `theories/bohr` |
| ionization energy, one electron | Z^2 W_1 / n^2 | **borrowed** from `theories/bohr` |
| fine structure, Lamb shift | declined | the source reports no formula of Mills for them |
| two-electron atoms | declined | Mills's formulas are not in the source |
| Bell and GHZ tests, delayed choice | declined | the source has no statement by Mills on locality, free settings or Bell tests |
| alpha, mass ratios, lepton moments | declined | Mills's books give closed formulas; none is on this machine |

Nothing in this row is an answer of its own. That is the finding: **on the questions this board asks, the hydrino
theory as reported cannot be told apart from Bohr's atom**, because its distinguishing claim is about states the
board has no measurement of.

## Results (run of 2026-12-15, no probes)

| eval | verdict |
|---|---|
| atomic/hydrogen-levels | FAIL, closeness 46.6% (Bohr's answer; the measurement is far more precise than the formula) |
| atomic/hydrogenlike-ionization | FAIL, closeness 41.8% (the same) |
| atomic/hydrogen-fine-structure, hydrogen-lamb-shift, helium and helium-like evals | out of scope |
| the five evals of the quantum pack | out of scope |

## What the critique found (and what the row does with it)

1. The wave equation is not Lorentz invariant for a phase velocity other than c (p. 3).
2. With the stated quantisation condition 2 pi r_n = lambda_n, "the ground state of Bohr's model is the only
   solution"; the excited states need 2 pi r_n = n lambda_n instead (p. 4).
3. The claimed charge densities with angular momentum are not solutions of the wave equation (p. 5).
4. The claimed radial solution delta(r - r_n)/r is not a solution of the radial equation "for any r_n", so "there
   is no way of deriving the existence of hydrinos from the wave equation" (pp. 5-6).
5. In standard quantum mechanics solutions with n < 1 are not square integrable, and the binding energy of
   isolated non-relativistic hydrogen is bounded by about 20 eV (p. 6).

Because of 2 to 4 the levels are declared `postulated` and borrowed, not `derived`: according to the critique the
theory does not produce them from its own equation. The hydrino states are recorded under `claims` as an untested
prediction, which is what they are on this board, and the critique's point 4 says they are not a consequence of
the theory's equation either.

## What is honest to claim, and what is not

- The row's failures on the hydrogen evals are Bohr's failures, at the level of the fine structure. They say
  nothing about hydrinos.
- The Bell tests are out of scope. A theory that is deterministic, local in Bell's sense and leaves the settings free
  takes local realism's failures there (5.7, 5.7, 59 and 100 sigma on this board; version 0.1 of this row borrowed
  them as our inference). The critique reports the theory as "deterministic" and "Lorentz invariant" and nothing
  more; whether Mills's theory is local in Bell's sense, or denies free settings, the source does not say. On the
  independent reviewer's ruling (audit-evals-a, 2026-12-15) a theory known here only through its critic is not
  charged failures on a sentence of the critic's. The cells can be revisited if Mills's own text is supplied.
- We do not score Mills's claimed closed formulas for ionization energies, lepton mass ratios or the anomalous
  magnetic moment, which would be the natural cells for this theory (`atomic/helium-ionization`,
  `particle/tau-mass`, `particle/electron-anomaly`). They are not in the source, and a formula typed from memory
  into someone else's theory would be our prediction, not his.

## The measurement that would decide it

An independent measurement of what Mills et al. report (refs. [1-22] of the critique): extreme-ultraviolet emission
lines from hydrogen plasmas with a catalyst at the energies q^2-spaced levels imply (for example 40.8 and 108.8 eV
released from the ordinary ground state to q = 1/2 and 1/3, our arithmetic), and the calorimetric excess that goes
with them. No such data set is on this machine. Data wished for: Mills's own text (for the formulas) and a
replication data set by a group without a stake.
