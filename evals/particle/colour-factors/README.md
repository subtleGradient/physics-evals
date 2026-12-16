# particle/colour-factors

**What is asked.** In electron-positron annihilation into four jets, three kinds of process contribute:
a quark radiates two force quanta, one radiated quantum splits into two quanta, or it splits into a
quark-antiquark pair. Their weights are written C_F², C_F·C_A and C_F·T_F per quark flavour. The eval
asks for C_A/C_F and T_F/C_F (three analyses), for C_A/C_F alone (one analysis of gluon-jet
fragmentation), and for C_A and C_F separately in the normalisation T_F = 1/2 (one analysis).

**Why these data.** They are the measurements that show the gluon carries colour charge. A theory in
which the force quantum is neutral, like the photon, has C_A = 0; the records were made to tell the two
apart. Eight numbers from five analyses at the Z resonance, all from HEPData tables in the owner's
upload `03_hepdata-gluons-jets-alphas` (vendored under `data/hepdata-qcd-jets/`).

| case | analysis | numbers as printed |
|---|---|---|
| four-jet-angles | DELPHI 1991 | N_C/C_F = 2.55 ± 0.55 ± 0.4 ± 0.2; T_R/C_F = 0.1 ± 2.4 |
| four-jet-angles | ALEPH 1992 | 2.24 ± 0.32 ± 0.24; 0.58 ± 0.17 ± 0.23 |
| four-jet-angles | ALEPH 1997 | 2.20 ± 0.09 ± 0.13; 0.29 ± 0.05 ± 0.06 |
| gluon-jet-scaling | DELPHI 2000 | C_A/C_F = 2.26 ± 0.09 ± 0.06 ± 0.12 |
| four-jet-absolute | OPAL 2001 | C_A = 3.02 ± 0.25 ± 0.49; C_F = 1.34 ± 0.13 ± 0.22 (statistical error from the abstract, see below) |

**Error model, fixed before any theory was run.** The published components of each number are added in
quadrature. The two numbers of one fit are scored as uncorrelated, because no record gives the
correlation. Nothing is held out: there are eight numbers and nothing a theory could fit
to them. Analyses that ask the same question are entries of one case (a theory gives one answer).

**What is theory-laden.** Everything: a colour factor is a parameter of a gauge-theory matrix element,
and the correction from hadrons to partons uses shower programs built on SU(3). The eval cannot test a
theory that has no quarks and no force quantum; it says so in `eval.yaml`. Such a theory is out of scope
here until someone supplies the measured angular distributions (they are not in these records).

**One number not taken from its table.** The OPAL table in HEPData prints ±0.25 as the statistical error
of C_F; the abstract stored in the same record prints "CF = 1.34 +/- 0.13 (stat.) +/- 0.22 (syst.)" and
0.25 for C_A. The abstract is used, and `build.py` fails if the abstract file changes.

**One column not understood.** The ALEPH 1997 table has a column headed NF with the value 5.67 and no
error, next to n_f·T_F/C_F = 1.63 and T_F/C_F = 0.29 (1.63/5.67 = 0.29). The eval scores the column
headed T_F/C_F and does not use the other two.

**Who answers.** The status quo (SU(3): 9/4, 3/8, 3, 4/3; exact). The historical row
`abelian-gluon-model` (three quark charges, a neutral vector quantum: C_A = 0, T_F/C_F = 3), which the
experiments were designed to exclude. Both answers were known to the author; `selected_for` names the
rows other than the status quo whose pass was foreseeable (`standard-model`, which borrows the status quo).

**Known weaknesses.** Eight numbers. Unknown correlations inside each fit. The ALEPH samples may overlap.
The number C_A/C_F = 2.246 ± 0.062 ± 0.080 ± 0.095 that DELPHI obtained from the multiplicity of
three-jet events (record ins495414, abstract only) is not scored, because it uses the same events as
the DELPHI 2000 case.
