# electromagnetism/hist-cathode-ray-crossed-fields

**What is asked.** Cathode rays pass between plates of length l. An electric intensity F deflects them by a
small angle θ; a magnetic force H over the same length is adjusted to deflect them by the same angle. Given
F, H and l, what is θ?

**Data.** The second table of J. J. Thomson's "Cathode Rays" (1897): seven runs in one tube (air, hydrogen,
carbonic acid; aluminium and platinum cathodes). Inputs and target are raw columns (F, H, l; θ as a scale
reading over 110). Same data file as `hist-cathode-ray-rigidity`.

**Era.** Einstein's: the discovery of the electron, by the method of the textbooks.

**Not counted.** It is the same paper as `hist-cathode-ray-rigidity`, one apparatus, and that apparatus is
one of the four replicates of the shared error model. It is shown because it is the famous measurement and
because the modern electron does not fit it well, which the board should not hide.

## Error model (written before any theory was run)

Thomson prints no errors. The paper has four apparatus (three tubes for the first method, one for the
second) and 33 runs. For every run m/e is formed by Thomson's own formula from the raw cells of the table.

- **Within an apparatus:** the scatter of log10(m/e) of the runs about the mean of their apparatus, pooled
  over the four apparatus: 0.068 in the decimal logarithm (17 %).
- **Between apparatus:** the sample standard deviation of the four apparatus means: 0.23 in the decimal
  logarithm (a factor 1.7).
- A measured quantity that goes as (m/e)^p is given |p| times the first on each run and |p| times the second
  in common to all runs of one apparatus.

The second number is large because Thomson's apparatus disagree: the means are 0.41, 0.52 and 0.90 × 10⁻⁷
g per electromagnetic unit for the three tubes and 1.30 × 10⁻⁷ for the crossed fields. He names the causes
(leak of charge, loss of heat, the stray field of the coils) and corrects none. The error model lets his
own disagreement say how well he knew the answer.

The model assumes that m/e is one number for all runs. That is Thomson's conclusion, and a theory with
carriers that differ from gas to gas is judged with errors that call its differences scatter.

Here p = -1: 17 % on each run and a factor 1.7 in common. One case, seven numbers.

## What the theories say

- **The status quo:** θ = (e/m) H² l / F, with the measured e/m of the electron. Thomson's seven runs give an
  m/e 2.3 times the modern value, so the prediction is 2.3 times the measured angle. Thomson says in the
  paper which way his error goes: the field of the coils outside the plates is opposite to the field
  between them and was not allowed for, so "the values of m/e are larger ... than would be if this
  correction were applied".
- **Atoms that are not divided** (row `indivisible-atom`): with the hydrogen ion the angle would be 1800
  times smaller than the status quo's.

## Who is favoured by this eval existing

The electron. Added knowing the answer (cells `selected`).

## Known weaknesses

- One apparatus with an uncorrected systematic error of a factor of two. The verdict on the status quo is
  decided by the between-apparatus term of the error model, which has three degrees of freedom.
- The scan of the Philosophical Magazine is not on this machine; the source is a proofread transcription.
