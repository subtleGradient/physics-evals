# cauchy-dispersion

Cauchy's formula of 1836 for the refractive index of a transparent medium,

    n(λ) = A + B/λ² + C/λ⁴ + …

with constants found by measuring n at as many wavelengths as there are constants.  It is the textbook
description of "normal" dispersion (the index falls smoothly towards the red) and it contains no
absorption at all.

## Why it is here

It is the known-wrong answer of [matter/kramers-kronig](../../evals/matter/kramers-kronig/README.md).
That eval gives four measured indices and the whole measured absorption spectrum and asks for the index in
between.  Cauchy's series uses the four indices and ignores the absorption: it is what a smooth
interpolation through the anchors achieves.  The difference between its score and that of
[linear-response-causality](../linear-response-causality/) is what the measured absorption adds.

## What is claimed, what is fitted

One postulate (the series).  Four constants per material, adjusted to the four anchors of each question,
which are inputs; nothing is fitted to answers.

## Where it fails

Wherever the medium absorbs inside the band: the index of a real material rises on the red side of an
absorption band and falls through it, which no sum of positive powers of 1/λ² through four points can
follow.  Historically this was the discovery of anomalous dispersion in the 1860s and 1870s.
