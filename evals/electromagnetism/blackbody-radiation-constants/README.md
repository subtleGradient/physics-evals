# electromagnetism/blackbody-radiation-constants

**What is asked.** Two properties of the radiation of a black body, with no radiation measurement given:
how much more power a square metre emits at 373 K than at 273 K, and at what wavelength its spectrum
peaks at 1000 K. A theory has to bring its own account of heat, of light and of the quantum, in one
calculation. This is the first counted eval on the board that needs three sectors at once
(`sectors: [thermal, quantum, electromagnetism]`).

**Data.** The determinations printed in Planck's *Theory of Heat Radiation* (Masius's translation, 1914, of the
second edition of 1913): for the total emission, Kurlbaum 1898 (0.0731 W/cm^2 between 100 and 0 degrees C), his
own correction of 1912 (+2.5 %), Berlin in July 1912 and Westphal's final value of November 1912; for the peak,
Lummer and Pringsheim (lambda T = 0.294 cm K) and Paschen (about 0.292). Six numbers; two are scored as targets,
the others set the errors. The spectral measurements that decided between Wien's law and Planck's in 1900
(Rubens and Kurlbaum, Lummer and Pringsheim's isotherms) are cited in the book by reference only: there is no
table of them on this machine, so the shape of the spectrum is not tested here.

**Error model, stated before any theory was run.** Target: the value the book adopts (total emission), or the
mean of the printed determinations where it adopts none (peak). Sigma: the sample standard deviation of all the
determinations the book prints for that constant: 1.8 % (four values) and 0.5 % (two values).

**What was known when the rule was chosen, and what it does to the status quo.** The author of the eval knew
today's values of both constants. With today's h, k and c, Planck's law gives a total emission 2.3 % above the
1912 value and a peak 1.1 % below the 1899-1901 mean. Under the rule above that is 1.3 sigma and 2.3 sigma: a
tension. Had the superseded 1898 value been left out of the scatter, the total emission would be at 2.3 sigma as
well. No reasonable rule built from these six numbers makes the status quo a clean pass, and none was sought:
the measurements of that time were off by one to two per cent, each in one direction, by more than they
disagree with each other. The likely causes (the blackness of the receiver, the gas-thermometer scale above
1000 degrees C) are named in the book for the first and are our reading for the second. All three theories
that answer are named under `selected_for`.

**What it ranks.** Wien's law of 1896, with its two constants identified as today's h c and h c / k, gives a
total emission 7.6 % below Planck's (the integral is 6 instead of pi^4/15) and a peak 0.7 % shorter (x = 5
instead of 4.9651): about 3 and 3.7 sigma here, a FAIL. Classical equipartition (Rayleigh and Jeans) gives an
infinite total emission and no peak. So the order is Planck, Wien, Rayleigh-Jeans, but by a narrower margin
than the history suggests, because absolute radiometry of 1912 was a 2 % art.

**Weaknesses.** Two numbers. The errors come from the scatter of two to four determinations that are not
independent. The status quo is scored with constants fixed by definition in 2019, so the eval partly measures
the calibration of 1912. Case 2 at a nominal temperature is a constant in disguise.

Data: [data/planck-heat-radiation/](../../../data/planck-heat-radiation/PROVENANCE.md).
