# electromagnetism/hist-cathode-ray-rigidity

**What is asked.** Cathode rays deliver heat W and negative charge Q to a collector; W/Q is given for each
run. A magnetic field bends the same rays into a circle. What is the field times the radius, I = Hρ?

**Data.** The first table of J. J. Thomson's "Cathode Rays" (Phil. Mag. 44, 293, 1897): 26 runs in three
tubes, in air, hydrogen and carbonic acid. Input and target are both raw columns of the table (W/Q and I).
Thomson's derived columns (m/e and v) are not targets. The table is in
`data/hist-thomson-cathode-rays/tables.yaml`, generated from the cells of the Wikisource transcription
and checked row by row against it.

**Era.** Einstein's (1895 to 1930): the discovery of the electron.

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

Here p = 1/2: 8 % on each run and 26 % in common to a tube. Three cases (the tubes), 26 numbers. Counted.

## What the theories say

- **The status quo:** the carriers are electrons in every gas; Hρ = p/e with p from the kinetic energy.
- **Atoms that are not divided** (row `indivisible-atom`): the carriers are charged atoms, and the lightest
  is the hydrogen ion of electrolysis, for which Thomson quotes m/e = 10⁻⁴. The rigidity would be 43 times
  larger in hydrogen and larger still in air. This was the expectation the experiment overturned.
- A theory in which cathode rays are waves in the ether (Hertz, Lenard) has no momentum per charge to offer
  and is out of scope.

## Who is favoured by this eval existing

The electron, and every theory that has it. Added knowing the answer (cells `selected`).

## Known weaknesses

- It is a test to a factor of two, because the apparatus of 1897 agree to a factor of two. It separates the
  electron from the ion by three orders of magnitude and cannot see the relativistic correction (1 to 2 %).
- Two values of W/Q are taken with a corrected power of ten (the rows' own m/e and v require it). Three
  other rows are internally inconsistent by 8 to 16 % and are used as printed.
- The scan of the Philosophical Magazine is not on this machine; the source is a proofread transcription.
