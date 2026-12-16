# lib-scikit-rf: circuit theory as shipped to radio engineers

**What the code is.** [scikit-rf](https://scikit-rf.org) 2.2.0 (Arsenovic and others): the open-source
Python library for RF and microwave engineering: network parameters, calibration of network analysers,
transmission lines and lumped elements, circuit assembly. Pure Python on numpy and scipy, installed from PyPI.

**Who uses it.** Microwave and antenna engineers, in the laboratory (de-embedding and calibration of
measurements) and in design.

**What it is asked.** The two resonance questions of the devices pack. modules/circuits.py builds a coil in
series with a condenser, closed on itself, from the library's lumped elements, asks the library for the
impedance of the loop, and finds the frequency at which its reactance is zero by root-finding. No circuit
formula is written in the adapter.

| eval | last run (no probes, 2026-12-15) |
|---|---|
| devices/hist-tesla-oscillator-frequency (shown) | 251.6 kHz against Tesla's 240 +- 11: PASS, 1.0 sigma |
| devices/hist-condenser-discharge-wavelength (shown) | eight coils, common factor free: PASS, chi2/dof 0.78 |
| devices/hist-coupled-circuit-wavelengths (shown) | abstains: the library's lumped elements have no mutual inductance |

**What the row shows.** The same answers as the status quo's formula for a ringing circuit, obtained from
an engineering library by building the circuit. It is the only engineering row of the devices pack.
The natural code for that pack is SPICE; ngspice is not a pip package and is on the wish list
(docs/ENGINEERING_CODES.md), and the one pure-Python SPICE on PyPI (ahkab 0.18) no longer imports on
this Python.

**What it cannot do.** Coupled coils (without an equivalent circuit written by hand), anything nonlinear
(spark gaps, tubes, semiconductors), anything outside circuits.

**What it costs.** libraries: [scikit_rf], charged whole (its Python source and the example data it ships).

**Who is favoured.** Nobody new: linear circuit theory, which theories/status-quo and
theories/classical-electrodynamics have.
