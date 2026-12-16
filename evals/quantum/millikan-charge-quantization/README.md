# quantum/millikan-charge-quantization

**What is asked.** One oil drop is watched for four hours while its charge changes. Its total charge is
measured in thirteen states, and so is the change of charge when it catches one ion. Divide the totals by
that smallest change. How far from whole numbers are the quotients?

If electricity comes in atoms, the quotients are whole numbers and the distance is zero. If charge is a
continuous quantity with no unit, thirteen quotients spread over thirteen units fall anywhere between whole
numbers, and the mean square distance is 1/12.

**Data.** Millikan, *The Electron*, chapter IV, Table VII: "Observed Charge" for n = 4 to 14, 16 and 17 (sums
of the drop's speed of fall and speed of rise in the field, proportional to the total charge), beside the
column 4.917 × n, where 4.917 "is merely a number obtained precisely as above from the change in speed due to
the capture of ions". One case. Typed from the proofread text of the second edition (1924) in
`data/hist2-millikan-electron/charge_ladder.yaml`, machine-checked, and each of the thirteen charges read
again on the page image of the first edition (1917, p. 75), where the OCR text has one digit wrong (83.23 for
83.22) and the page has 83.22; the numbers of Table V and of the paragraph after it were read on pp. 69-70 of
the same scan.

**Era.** Einstein's (1895 to 1930): the measurement is of 1909 to 1913.

## What is input, what is predicted, what is measured

| | quantity | from |
|---|---|---|
| input | 13 states; quotients from 4.0 to 16.9 | the table |
| predicted | mean square distance of the quotients from the nearest whole numbers, in a perfect measurement | the theory |
| measured, Table VII | 0.0016 (root mean square 0.039; the thirteen distances run from −0.075 to +0.049) | thirteen printed charges divided by the printed 4.917 |
| measured, Tables IV-V | 0.0002 (root mean square 0.015; quotients 5.002, 6.001, 6.994, 7.975, 9.021) | five totals (speed of fall + speed of rise) divided by the printed .00891 |

No viscosity, no Stokes's law, no size of the drop: everything is a ratio of speeds of one drop. The absolute
size of the unit is **not** asked. It needs Stokes's law and its correction, and Millikan's value is used once
already, as the target of `thermal/radiation-constants-to-electron-charge`.

## Error model (written before any theory was run)

A real measurement does not give zero even when the charges are exact multiples. The book states the accuracy
of one charge measurement: "we cannot measure v₂′ − v₂ with an accuracy greater than one-half of 1 per cent".
Read as one standard deviation proportional to the charge, it produces by itself a mean square distance of
0.005² × mean(n²) = 0.0030 for these thirteen states. That is the error of the target. The measured 0.0016 is
inside it: the table is as close to whole numbers as its stated accuracy allows. For the five states of the
second drop the same rule gives 0.0013, and 0.0002 is measured.

**What was added after the first run.** The second case. In the first run of all rows the noise row passed
the single case (0.7 σ) by a blind draw: a uniform draw on [0, ¼] lands within three errors of the first
target 4 % of the time. The second drop was then added by the same rule, without touching the first case;
a blind pair now passes about once in a thousand. The verdicts of the two rows that answer did not change
(table below).

The eval is counted: the error is the source's stated accuracy, applied by a rule fixed beforehand. Two
choices in that rule are ours and are stated in `eval.yaml`: the stated limit is read as one standard
deviation, and the comparison is made on the mean square, not on its root.

## Results (2026-12-15, first run)

| row | answer | first run: one case, 0.0016 ± 0.0030 | two cases (adds 0.0002 ± 0.0013) |
|---|---|---|---|
| status-quo (charge is carried by particles with whole numbers of e) | 0 | 0.5 σ, PASS | χ²/dof 0.15, 0.2 σ, PASS |
| continuous-charge (historical; no unit of charge) | 1/12 = 0.083 (± 0.021 and ± 0.033, its own scatter for thirteen and five states, not used in the score) | 27.5 σ, FAIL | χ²/dof 2503, 70.7 σ, FAIL |
| every other row | | out of scope (rows that contain the electron could borrow the status quo's answer; none was edited) |

For the first case alone: on the scale of the root mean square the second line would be 4.6 σ; with the row's
own scatter added to the error it would be 3.9 σ; the exact probability of thirteen evenly spread quotients lying this close to whole
numbers is about 10⁻¹¹ (Known weaknesses). Whichever number is preferred, the row fails.

## Who is favoured by its existing

The atomic theory of electricity, and so the status quo and every row that contains the electron. The eval is
Millikan's own argument, from the drop he chose to print, added by someone who knew how it comes out
(`selected_for`). The row that fails, `continuous-charge`, is the view Millikan wrote the chapter against;
it was added for this eval.

## Known weaknesses

- Two drops, chosen by the author of the book from "scores" of tables. A table of a bad drop would not have
  been printed. In the second, the unit comes from the differences between the same five states, so it adds
  one independent number (the frictional charge, 9.02 units) and the captures of two units, not five. The 58 drops of the 1913 paper are on this machine as a scan and were not typed.
- The unit 4.917 comes from captures on the same drop, which are not printed; only Millikan's word says it
  was not adjusted to the thirteen totals. If it had been fitted to them, the mean square would be smaller than
  an honest one, but a fit of one number cannot bring thirteen arbitrary quotients within 0.08 of whole numbers.
- The verdict of a row that answers 1/12 depends on the scale: 28 errors on the mean square, 4.6 on the root
  mean square. The probability itself does not: thirteen quotients spread evenly between whole numbers have a
  mean square distance of 0.0016 or less with a probability of about 10⁻¹¹ (the volume of a 13-dimensional
  ball of radius √(13 × 0.0016) = 0.14 inside the unit cube).
- The weaker rival is not excluded by one drop: ions in units, but an arbitrary frictional charge. Then all
  thirteen quotients share one fractional part; here it is −0.009 ± 0.011, which has a probability of about
  4 % by chance. Millikan's claim that frictional charges are multiples too rests on many drops.
- The distances grow with n (−0.068 and −0.075 at n = 16 and 17, half a per cent low): a small error of scale
  in the unit or in the large charges. It is inside the stated accuracy.
- No jitter probe; the answer is a pure number (`probes_note`).
