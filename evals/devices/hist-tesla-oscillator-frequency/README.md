# devices/hist-tesla-oscillator-frequency

**What is asked.** A condenser of known capacity discharges through a circuit of known inductance and
negligible resistance. How many times per second does it oscillate?

**Data.** Tesla's patent 645,576 (1900), the "particulars of a model plant which has been long in use": a
condenser "of about four one-hundredths of a microfarad", a primary circuit of total inductance
"approximately ten thousand centimeters", which "vibrated generally, according to adjustment, from two
hundred and thirty thousand to two hundred and fifty thousand times per second". One case. Typed in
`data/hist-tesla-patent-645576/numbers.yaml`; the phrases were read on the page images.

**Era.** Electric: Tesla's high-frequency oscillators.

## Error model (written before any theory was run)

From the wording only: the frequency uniform over the stated range (2.4 %); the capacity known to one
figure (7.2 %, half of which reaches the frequency); the inductance rounded to a thousand centimetres
(2.9 %, half of which reaches the frequency). Total 4.6 %. **Not counted**: a patent, no errors, our
rounding rule, and no way to know whether the frequency was measured or computed.

## What the theories say

- **The status quo (circuit theory):** f = 1 / (2π √(LC)).
- No other row has a theory of circuits.

## Who is favoured by this eval existing

Nobody is disfavoured. It is the absolute form of Kelvin's formula on numbers from a Tesla patent, next to
`hist-condenser-discharge-wavelength`, which tests how the formula scales on a laboratory table.

## Known weaknesses

- One case; every number is a round figure in words; the frequency may have been computed by the inventor
  from the other two. The eval then checks his arithmetic and nothing else.
- **A blind draw from the prior is not a FAIL about one time in 50.** In detail: one number with an error of
  4.6 per cent on a logarithmic prior ten decades wide, so 2 per cent of the prior is PASS or TENSION and
  1.2 per cent is PASS (computed from the window and checked with 20 000 draws through the scoring code; the
  independent reviewer's Monte Carlo gave 2.3 per cent for not-FAIL). The prior was not widened to hide
  this. A PASS on this eval alone is weak evidence.
