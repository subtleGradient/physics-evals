# thermal/hist-brownian-charge-per-mol

**What is asked.** An oil drop in air jitters. Its mean displacement in a given time is measured, and on the
same drop the change of speed in an electric field for each elementary charge it gains. With the gas constant
and the temperature these make a number with the dimensions of charge per mol, in which neither the size of
the drop nor the viscosity of the air appears. What is that number, given the charge of a gram-equivalent in
electrolysis?

**Why it is in the pack.** It is the test of the molecular theory of heat that needs least: if heat is the
motion of molecules and a drop shares it (mean kinetic energy fixed by the temperature alone), the number is
the Faraday constant. The same measurement joins three laboratories: gas thermometry, electrolysis and a
microscope.

**Data.** Millikan, *The Electron* (2nd edition, 1924), chapter VII, Table XIV: the nine drops of Harvey
Fletcher's paper of 1911, √(Ne) for each with the number of displacements used (84 to 411; 1,735 in all), and
the electrolytic value printed beside the result (2.8896 × 10¹⁴ electrostatic units). One case. Typed numbers
in `data/hist2-millikan-electron/`, checked against the source.

**Era.** Einstein's (1895 to 1930).

## What is input, what is predicted, what is measured

| | quantity | from |
|---|---|---|
| input | charge per gram-equivalent, 2.8896 × 10¹⁴ esu | electrolysis |
| predicted | (4/π) R T (v₁+v₂)₀ τ / (F (mean \|Δx\|)²) | the theory |
| measured | 2.8875 × 10¹⁴ esu (nine drops, weights ∝ n); Millikan prints 2.88 × 10¹⁴ | Brownian displacements and speeds of oil drops in air |

## Error model (written before any theory was run)

The nine drops are one quantity measured nine times, so they are one case. The target is the mean of the nine
values weighted by the number of displacements (the book's own weights), and its error is the weighted
standard deviation of that mean, from the scatter of the nine: 2.3 %. The electrolytic value is taken as exact.

The eval is counted: the error comes from the replicates printed in the source.

## Results (2026-12-15, first run)

The status quo answers with the input, 2.8896 × 10¹⁴, against 2.8875 × 10¹⁴ ± 0.066 × 10¹⁴: 0.03 standard
deviations, PASS (0.02 with the counting error of 3.6 %; with the first edition's electrolytic value,
2.896 × 10¹⁴, 0.13). Every other row is out of scope. An agreement this close with an error of 2.3 % is
partly luck: a second set of nine drops would be expected to land one standard deviation away.

## Who is favoured by its existing

The kinetic theory of heat with atoms of electricity, and so the status quo. The author knew the outcome
(Millikan prints "about as good as one-half of 1 per cent"): `selected_for: [status-quo]`. No row on the
board gives another number; a theory without molecules has none to give and is out of scope. A row that
failed here would be one in which a suspended particle does not share the thermal energy of the gas, or in
which gaseous ions and electrolytic ions carry different units of charge.

## Known weaknesses

- One case. The status quo's answer **is** the one input (Ne is the Faraday constant), so the eval tests one
  equality, at 2.3 %. A theory that returns the input unchanged passes; the eval cannot tell a derivation
  from the assertion (as in `electromagnetism/hist-light-speed-from-units`), and the status-quo cell is
  rightly marked `selected`.
- **The scatter of the nine drops is smaller than counting alone allows.** A mean of 1,735 absolute Gaussian
  displacements is good to 1.8 %, and the combination goes as its inverse square: 3.6 %. The rule fixed
  beforehand gives 2.3 %. Either the nine happen to agree better than chance (χ² about 3 for 8 against the
  counting errors), or the printed values were rounded or selected. With 3.6 % the verdicts are the same.
- The input is the second edition's "2.8896 × 10¹⁴"; the first edition (1917, scan on this machine) prints
  "2.896 × 10¹⁴" in the same sentence. The two differ by 0.2 %, a tenth of the error used.
- `thermal/hist-ion-diffusion-charge` tests the same relation (drift over diffusion is charge over kT) on
  gaseous ions; the two are not independent confirmations of two laws.
- Second-hand: Millikan's table of Fletcher's results, not Fletcher's paper; the raw displacements are not on
  this machine.
- The factor 4/π assumes Gaussian displacements, and "per elementary charge" assumes the ladder of charges.
- Later determinations that the same chapter quotes are not used: Fletcher 1914 (N = 60.3 × 10²² ± 1.2, which
  "cannot be regarded as altogether independent" of Millikan's own value, in his words), Eyring 1915 (within
  0.6 %, probable error 2 %), Weiss (11 % high), Westgren 1915 in liquids (N = 60.5 × 10²² ± 0.3). They would
  be a second case of this eval, not another eval.
