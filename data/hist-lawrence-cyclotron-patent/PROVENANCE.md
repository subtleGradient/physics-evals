# data/hist-lawrence-cyclotron-patent

**Source.** E. O. Lawrence, U.S. Patent 1,948,384, "Method and apparatus for the acceleration of ions"
(1934): `Uploads/22_google-patents-electricity-radio-computing/US1948384_1934_Lawrence_cyclotron.pdf`
and `.html` (Google's OCR of the same pages).

**What was typed** (`numbers.yaml`, by pk-eras, 2026-12-15): the wavelength of the oscillator, the two
magnetic fields at which ions reached the collector, the width of the resonance, and the constants the
patent lists (from Birge 1929).

**How it was read.** The OCR text loses exponents and the fraction in "37½". Page 7 of the PDF was rendered
and read by eye: "37½ meter oscillations", "5250 gauss", "10,500 gauss", "37.5 meters wave length",
"e/m (proton) = 2,875 × 10¹⁴ ab. esu", "e/m (H₂⁺ ion) = 1.4375 × 10¹⁴ ab. esu (calc.)". The checker finds
the OCR strings in the HTML; the exponents rest on the page image.

**What the patent claims about these numbers.** "It is seen that collector currents are obtained for
magnetic fields in two very restricted regions only, that of 5250 and 10,500 gauss. These magnetic fields
are those calculated from the theory to cause protons and H₂⁺ ions respectively to resonate with the
oscillating electric field of 37.5 meters wave length." So the patent reports the observed fields and says
they equal the calculated ones; it gives no separate observed and calculated values and no error.

**Check.** `python3 data/hist-lawrence-cyclotron-patent/check_typed_numbers.py`.

**Used by** evals/devices/hist-cyclotron-resonance.
