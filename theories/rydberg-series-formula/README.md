# rydberg-series-formula

Rydberg's law of 1890: the terms of a spectral series are N0/(m + μ)², with one universal constant N0 and one number μ per series. In modern words, a binding energy Ry/(n − δ)² with a quantum defect δ that does not change along the series.

The row answers `atom.series_member_binding_energy` (eval atomic/sodium-series-terms). It takes δ from the nearest lower member that the question gives and ignores the second. N0 is computed from the measured constants (α, m_e, c, e and the mass of the ion); Rydberg had it from the spectra. Nothing is stored or fitted offline.

What is borrowed: the value of the Rydberg constant from today's constants. What is postulated: the form. What is not claimed: any account of δ. It states no uncertainty, because the formula has no rule for how much δ drifts; the drift is what Ritz's formula (the status quo's answer on this eval) adds.
