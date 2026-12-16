# radiation/compton-cross-section-xcom (shown, not counted)

**Asked.** The cross section for Compton (incoherent) scattering of a photon, per electron, in a
given element at given energies from 0.1 to 100 MeV.

**Not counted, and why.** XCOM is not a measurement. Its incoherent cross section is the
Klein–Nishina formula multiplied by a computed incoherent scattering function, with radiative
corrections. A theory that passes here agrees with another calculation. The eval is drawn on the
board and moves no total.

**Why it is here at all.** The owner asked what the photon cross sections say against Z and energy.
Thomson's classical cross section, 0.665 barn per electron at every energy, is what a wave theory of
light gives; the table falls to 0.21 barn at 1 MeV and 0.05 barn at 10 MeV. The eval ranks a theory
with that physics against one without.

**Data.** `data/nist-xcom/xcom_elements.csv`, parsed by script from the saved XCOM pages of 14
elements (H to U); Z/A from Table 1 of the NIST X-ray attenuation tables. 41 energies per element,
574 numbers. Nothing is typed.

**Error model (ours, fixed before any theory was run).** 1 % of each value, uncorrelated; verdict by
χ²/dof band.

**Who answers (first run, 2026-12-16, no probes; both outcomes were expected by the builder).**
`status-quo` (Klein–Nishina for a free electron, integrated numerically): FAIL, χ²/dof 4.8, closeness
98 %. The misfit is the binding of electrons in heavy atoms below 1 MeV, which the module does not
compute and says so; in the elements up to silicon it is within 1 % above 0.2 MeV.
`classical-wave-light` (Thomson, 0.665 barn at every energy): FAIL, χ²/dof 6 × 10⁴, closeness 6 %.

**What the other columns of XCOM would need, and why they are not asked.**

- *Pair production.* The table is zero below 1.022 MeV because the calculation puts the threshold
  there. Asking for the threshold would test the table's input. The measured version of that question
  is `radiation/pair-escape-peaks-hpge`.
- *Photoelectric absorption.* Its steep dependence on Z and energy is a calculation with atomic wave
  functions for every shell. No row here has one, and a power law read off the table would be a fit to
  the table.
- *Total attenuation.* The sum of the above. Measured attenuation coefficients exist in the literature
  XCOM was checked against; none are in the upload.
