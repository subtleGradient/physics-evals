# Radiation constants as printed in Planck's *Theory of Heat Radiation* (1914)

Source on this machine: `Uploads/19_gutenberg-history-of-physics-books/Planck_The-Theory-of-Heat-Radiation_pg40030.pdf`
(sha256 `88646a2be6c640d451be0271258469ac991efeb7d496295e75ecd27825302d73`), Project Gutenberg ebook 40030: Max Planck,
*The Theory of Heat Radiation*, authorised translation by Morton Masius (P. Blakiston's Son & Co., 1914) of the second
edition of *Waermestrahlung* (1913). Read with `pdftotext -layout`. Nothing was typed from memory.

| number | where (PDF page; printed page) | how to re-read |
|---|---|---|
| S100 - S0 = 0.0731 watt/cm^2 (Kurlbaum 1898), a = 7.061e-15 | 88-89; 74-75, Sec. 64, eq. (79) | `pdftotext -layout -f 88 -l 90 <pdf> -` |
| Kurlbaum's increase of 2.5 per cent, a = 7.24e-15 | 89; 75 | same |
| sigma = 5.46e-12 watt/(cm^2 degree^4) (Berlin, July 1912), a = 7.28e-15 | 89-90; 75-76 | same |
| a = 7.39e-15 from sigma = 5.54e-5 (Westphal, final, Nov. 1912) | 217; 203, footnote to Sec. 162 | `pdftotext -layout -f 217 -l 217 <pdf> -` |
| b = 0.294 cm degree (Lummer and Pringsheim), "about 0.292" (Paschen) | 116; 102, eq. (110) | `pdftotext -layout -f 116 -l 116 <pdf> -` |
| not scored: b = 0.289 computed (eq. 291), c2 = 1.436 (eq. 277), h and k (eq. 293) | 213, 217-218 | |

In the extracted text exponents are flattened ("7.061 × 10−15", "373^4" as "3734") and the units of eq. (79) are spread
over three lines. The unit of the final Westphal value is not printed next to it; from "a = 7.39e-15 obtained from sigma = ac/4"
it is erg/(cm^2 s degree^4), i.e. 5.54e-8 W m^-2 K^-4.

The typing was checked against the extracted text by the context that typed it; it was then re-read in the PDF by the
independent reviewer (audit-evals-a): all match (`review/typed_numbers_checked_3.md`, rows 35-36). The book names six other determinations (Fery, Bauer and Moulin, Valentiner, Fery and Drecq,
Shakespear, Gerlach) "with in some cases very divergent results" and gives no numbers for them; they are not here.

Year assigned to the eval: 1912 (the latest determination scored; the others are of 1898 to 1901).
