# quantum/quantum-hall

**What is asked.** The Hall resistance of a two-dimensional electron gas on its plateau number i, in ohms.

**Data.** Table 1 of K. von Klitzing's review of thirty years of the effect (arXiv:1102.5250): the discovery value of 1980 and eight national laboratories' absolute measurements to 1988, each with its printed uncertainty, from 25 812.68(8) to 25 812.811(2) ohm. They led to the conventional value 25 812.807 ohm adopted in 1990.

**Reduction: one case.** All nine rows are printed as the resistance of the first plateau, so they answer one question and are one case. Its target is their weighted mean (weights one over the printed error squared), 25 812.8087 ohm. `python3 build.py` prints the combination.

**Error model.** The printed uncertainties, taken as one standard deviation and as independent. The error of the weighted mean is 0.0011 ohm; the nine rows scatter about the mean with chi-squared 12.3 for 8 degrees of freedom, so that error is multiplied by √(χ²/dof) = 1.24 and the target carries 0.0013 ohm, 5 parts in 10⁸.

**What the status quo scores, and why.** h/e² = 25 812.80745 ohm, 0.9 standard deviations below the mean: PASS. Against the nine rows taken singly it has chi-squared 13.6 for 9; the PTB value is 1.8 standard deviations below it and the National Physical Laboratory's 1.8 above.

**Who is favoured by its existing.** The status quo: the SI of 2019 fixed h and e because this measurement and the Josephson effect agreed with h/e² and 2e/h as far as anyone could test. No rival in the repository predicts a different plateau resistance, so the eval ranks nothing yet. It is here as a sharp number that a theory of electrons in matter must reach, and as the place where a theory that alters h/e² in a material would fail.

**What changed in the review of session 3.** The eval was first built as nine cases, one per laboratory, told apart by a `laboratory` label input that carried no physics. The independent review (audit-3, batch 2, item 1) pointed out that this asks one number nine times and counts it as nine cases, with 215 available bits for one constant. The nine rows are now one case with the mean as its target, the label input is gone, and no typed number was changed or dropped (the rows are listed in the case's `meta`). The verdict did not change: the status quo passed the nine cases at 1.5 standard deviations (chi-squared per case 1.51) and passes the one case at 0.9. The mean is more demanding than any single row (0.0013 ohm against 0.002 for the best two), so a rival that missed h/e² by 2 parts in 10⁷ would fail as before.

**Weaknesses.** One case: one constant measured nine times is one number. The dependence on the integer is asked only by off-grid probes without a measured answer. The error of a mean shrinks with the number of laboratories only if their errors are independent; several of them reached the ohm by the same kind of calculable capacitor, no correlation is published, and none is assumed. The old ohm and the present one differ by less than the errors but are not the same unit. The comparison between materials, which is the sharper modern test, is the separate eval `quantum/quantum-hall-universality`.
