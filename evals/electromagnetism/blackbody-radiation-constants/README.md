# electromagnetism/blackbody-radiation-constants

**What is asked.** Two properties of the radiation of a black body, with no radiation measurement given:
how much more power a square metre emits at 373 K than at 273 K, and at what wavelength its spectrum
peaks at 1000 K. A theory has to bring its own account of heat, of light and of the quantum, in one
calculation (`sectors: [thermal, quantum, electromagnetism]`).

**Shown, not counted** (`counts: false`). The error model of the second number was changed once after a first
run, on review, and the change turns the status quo's TENSION into a PASS; an eval in that state moves no total.
It becomes countable when an error model exists that nobody here set: the published calibration uncertainty of
the original papers (Kurlbaum 1898 and 1912 and Westphal 1912 for the bolometer and its blackness; Lummer and
Pringsheim 1899-1901 and Paschen 1901 for the temperature scale of the spectral peak), or a later radiometric
measurement with an error budget. None of those papers is on this machine.

**Data.** The determinations printed in Planck's *Theory of Heat Radiation* (Masius's translation, 1914, of the
second edition of 1913): for the total emission, Kurlbaum 1898 (0.0731 W/cm^2 between 100 and 0 degrees C), his
own correction of 1912 (+2.5 %), Berlin in July 1912 and Westphal's final value of November 1912; for the peak,
Lummer and Pringsheim (lambda T = 0.294 cm K) and Paschen (about 0.292). Six numbers; two are scored as targets,
the others set the errors. The spectral measurements that decided between Wien's law and Planck's in 1900
(Rubens and Kurlbaum, Lummer and Pringsheim's isotherms) are cited in the book by reference only: there is no
table of them on this machine, so the shape of the spectrum is not tested here.

**Error model.** Total emission (fixed before any theory was run): the target is the value the book adopts
(Westphal, November 1912); sigma is the sample standard deviation of all four determinations the book prints,
1.8 %. Peak: the target is the mean of the two printed determinations; sigma is their sample standard deviation
(0.5 %) and an allowance of 1 % for the temperature scale, in quadrature: 1.1 %.

**The peak's error was changed once, on review, and here is what that did.** The first committed version used
the 0.5 % scatter alone. The author knew today's values of both constants when he wrote it, said so, and wrote
down that the status quo would come out in tension: with today's h, k and c, Planck's law gives a total
emission 2.3 % above the 1912 value and a peak 1.1 % below the 1899-1901 mean. It was run once that way:

| rule for the peak's sigma | status quo | wien-1896 | rayleigh-jeans |
|---|---|---|---|
| scatter of two values, 0.5 % (first version, run once) | TENSION, chi2/dof 3.43 (1.3 and 2.3 sigma) | FAIL, 11.65 | FAIL |
| scatter and a 1 % scale allowance, 1.1 % (adopted) | PASS, chi2/dof 1.30 (1.3 and 1.0 sigma) | FAIL, 5.97 (3.0 and 1.6 sigma) | FAIL |

The independent reviewer (audit-evals-a, finding H1) objected that a verdict set by the scatter of two readings
measures the thermometers of 1899, pointed to the scale error that this file's own `theory_laden` names and to
the book's third value of the product (0.289 cm K via the Reichsanstalt's c2, 1.4 % below the target), and
proposed the allowance. It is adopted. Both people knew the answers; the 1 % is an allowance, not a measurement;
the status quo's pass on this eval rests on it and should be read that way. Had the superseded 1898 value been
left out of the scatter of the total emission, that case would be at 2.3 sigma. `selected_for` is empty by the rule of the board (it lists rows other than the status quo whose pass was known;
neither historical row passes); what was known is recorded under `known_when_added` in eval.yaml.

**What it ranks.** Wien's law of 1896, with its two constants identified as today's h c and h c / k, gives a
total emission 7.6 % below Planck's (the integral is 6 instead of pi^4/15) and a peak 0.7 % shorter (x = 5
instead of 4.9651): about 3.0 and 1.6 sigma here, a FAIL on the total emission. Classical equipartition (Rayleigh and Jeans) gives an
infinite total emission and no peak. So the order is Planck, Wien, Rayleigh-Jeans, but by a narrower margin
than the history suggests, because absolute radiometry of 1912 was a 2 % art.

**Weaknesses.** Two numbers. The errors come from the scatter of two to four determinations that are not
independent. The status quo is scored with constants fixed by definition in 2019, so the eval partly measures
the calibration of 1912. Case 2 at a nominal temperature is a constant in disguise.

Data: [data/planck-heat-radiation/](../../../data/planck-heat-radiation/PROVENANCE.md).
