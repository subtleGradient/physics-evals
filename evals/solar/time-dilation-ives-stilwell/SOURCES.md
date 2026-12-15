# time-dilation-ives-stilwell: sources

File: ~/Uploads/35_reference-pdfs-3/1409.7951_Botermann-Ives-Stilwell-time-dilation.pdf
(Botermann et al., "Test of Time Dilation Using Stored Li+ Ions as Clocks at Relativistic Speed",
PRL 113, 120405 (2014)), text extracted with 'pdftotext -layout'.

| number | where |
|---|---|
| beta = v/c = 0.338 | abstract; p. 2 |
| epsilon(beta) = sqrt(nu_a nu_p/(nu_1 nu_2)) - 1 = (1.5 +- 2.3) x 10^-9 | Eqs. (3), (4), p. 3 |
| earlier experiment at beta = 0.03 and 0.064 (TSR Heidelberg): "|alpha| <= 8.4 x 10^-8 [11]", alpha = epsilon/beta^2 | p. 2 |

The four frequencies behind the first number are in Table I of the paper (nu_1 = 546 455 143.0 MHz,
nu_2 = 546 474 960.7 MHz, and the two laser frequencies with their error budget); the eval uses
the published epsilon.

## What is compared

The theory is asked for the rate of a clock moving at speed v, as the deficit 1 - d tau/dt.
The eval turns it into the Ives-Stilwell observable, assuming only that light moves at c in
both directions in the laboratory:  nu_a nu_p/(nu_1 nu_2) = (d tau/dt)^2/(1 - beta^2), so

    epsilon = (d tau/dt)/sqrt(1 - beta^2) - 1.

Special relativity gives 0; absolute time (d tau/dt = 1) gives +6.3e-2 at beta = 0.338.

## Model dependence and judgment calls

* The ion velocity is not measured independently to 1e-9; it is fixed by the resonance
  conditions themselves, and the observable is built so that beta cancels in special relativity.
  In the eval beta is an input, and the prediction depends on it only through the theory's
  clock rate and the factor sqrt(1 - beta^2); for a theory close to special relativity an error
  d(beta) in the stated 0.338 shifts epsilon by (deviation from SR) x O(d beta), which is negligible.
* "Light moves at c in both directions in the laboratory" is the operational assumption of the
  experiment; a theory with an anisotropic one-way speed of light would need the full
  Robertson-Mansouri-Sexl treatment (see light-speed-isotropy for the two-way question).
* Second point: the TSR limit is published for the reduced quantity alpha, obtained from two
  velocities "assuming a polynomial dependence up to second order" (Botermann et al., p. 3).  We
  place it at beta = 0.064 as epsilon = 0 +- 8.4e-8 x 0.064^2 = 0 +- 3.4e-10.  The original paper
  (Reinhardt et al., Nature Phys. 3, 861 (2007)) is not in ~/Uploads, so its central value is
  not available; bound centred on zero by the convention of this suite.
