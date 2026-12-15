# preferred-frame

Does gravity single out a rest frame?  A continuum ("medium", "aether") model of gravity
generically has one.  In the post-Newtonian limit the consequences are collected in the
parameters alpha1, alpha2, alpha3 (preferred frame) and xi (preferred location) of the
`gravity.ppn` capability (spec/capabilities.d/solar.yaml).  Each eval here is one published
bound on one of them, scored as a Gaussian null test (zero, with sigma = limit / 1.96).

| eval | parameter | limit | bodies | field | confidence level in the sources |
|---|---|---|---|---|---|
| alpha1-lunar-laser-ranging | alpha1 | 1e-4 | Earth-Moon | weak | not stated |
| alpha1-binary-pulsar | alpha1 | 7e-5 | PSR J1738+0333 | strong | not stated for this number |
| alpha2-solar-spin-alignment | alpha2 | 4e-7 | Sun | weak | not stated |
| alpha2-millisecond-pulsars | alpha2 | 2e-9 | PSR B1937+21, J1744-1134 | strong | 95 per cent |
| alpha3-pulsar-spin-down | alpha3 | 4e-20 | 21 millisecond pulsars | strong | not stated |
| xi-millisecond-pulsars | xi | 4e-9 | PSR B1937+21, J1744-1134 | strong | not stated |

Where the sources state no confidence level, 95 per cent is assumed (each SOURCES.md says so).
No number was typed from memory; all come from Will's 2014 review (Table 4), Jacobson's 2008
status report and Oost, Mukohyama & Wang 2018, all in ~/Uploads.

Read before trusting a verdict:

* These are bounds on parameters of a framework (metric theory, post-Newtonian limit), not raw
  observables, and they assume the preferred frame is the rest frame of the cosmic microwave
  background.  A theory outside the framework, or with a frame that moves with the solar
  system, should not answer `gravity.ppn`; it then has no prediction here, which is the honest
  state until capabilities for the raw observables exist.
* The pulsar bounds are on strong-field analogues of the parameters (Will 2014, p. 48).
* Standard general relativity answers exactly zero and passes trivially; the evals earn their
  place by what they do to theories with a medium.  The related bounds on the speed and
  polarization of gravitational waves are in evals/strong/ (gw170817-speed, gwtc5-polarization).
* `_tools/aether_limits.py` turns the evals into upper limits on the couplings of
  theories/einstein-aether (see its README).
