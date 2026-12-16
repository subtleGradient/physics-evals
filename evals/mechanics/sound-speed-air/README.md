# mechanics/sound-speed-air

**What is asked.** Air at the pressure of 30 inches of quicksilver, 870 times lighter than rain-water: how
fast does sound travel in it? Measured, as the *Principia* reports it: about 1142 English feet per second
(348 m/s). One number.

**Why it is here.** It is the most famous wrong number in the *Principia*. Newton's own mechanics of an
elastic fluid gives 979 feet per second, 14 % low; he closed the gap with two corrections invented for the
purpose. Laplace's explanation, more than a century later, is thermodynamic: the compressions are too fast for
heat to flow, so the air is stiffer by the ratio of its heat capacities. The eval therefore needs mechanics and
heat in one calculation, and it ranks Newton's theory of sound (the existing row `newton-sound`) below
thermodynamics on a measurement, which the counted board could not do before (the water eval of the matter
pack uses a computed table and is not counted).

**Error model, stated before any theory was run.** 2 % of the target (7 m/s). The book gives no errors and no
temperatures; 2 % covers the rounding of its density ratios and a 10 K mismatch between the air that was
weighed and the air the sound crossed. See `theory_laden`.

**Who is favoured.** Any theory with adiabatic sound. The failure of `newton-sound` and the near-agreement of
the status quo were known when the eval was added (`known_when_added` in eval.yaml; `selected_for` is empty
because, by the rule of the board, it lists only rows other than the status quo whose pass was known). The status quo's pass
rests on the temperature allowance: its answer is 1.4 % above the target (353 against 348 m/s), which is
chi-squared 0.5 with the 2 % error and would be 5.6, a FAIL, with only the 0.6 % that the printed ratios
support (finding H2 of the independent review). What a theory knows about air (that its molecules are diatomic, that their vibrations are
frozen) is not given; a theory without it cannot get the factor.

**Expected, written before running.** Isothermal: 298.4 m/s, 7 sigma low, FAIL. Adiabatic with 7/5: 353.1 m/s,
0.7 sigma high, PASS. Adiabatic with the classical equipartition value 9/7 (vibration counted): 338.4 m/s,
1.4 sigma low, PASS: the eval does not tell 7/5 from 9/7, and says so.

**Weaknesses.** One number with an error we set. The density ratio in the book is for cooler or denser air than
a modern table gives for the stated barometer height, which is why the adiabatic answer lands above the
measurement; a theory is scored on the inputs as printed. The measured number was revised between editions.

Data: [data/principia/](../../../data/principia/PROVENANCE.md).
