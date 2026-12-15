# Tests of gravity — numbers typed from papers, and orbital elements derived from ERFA

Every YAML file here except `orbital_elements.yaml` was typed by hand on 2026-12-15 from a PDF supplied by
the repository owner (`Uploads/35_reference-pdfs-3/` and `Uploads/38_reference-pdfs-4-invalidation-suite/`),
read with `pdftotext`. Each number carries the page, table or equation it came from as a comment or a
`where:` field. Nothing was typed from memory. The typing has been checked by machine against the extracted
text (`python3 evals/gravity/check_typed_numbers.py`: 84 of 84 entries found on the stated pages) by the
same context that typed it, and **has not yet been checked by a second person**, as docs/PROCESS.md requires.

| file | paper (sha256 of the PDF) | what is taken |
|---|---|---|
| `will2014.yaml` | C. M. Will, arXiv:1403.7377v1 (`87b6db17…ddaacf`) | Eq. (60) limb coefficient; VLBI values of γ (p.41); Cassini γ and geometry (p.43); Eq. (65) for Mercury, solar J2, β from ephemerides (p.45); Gravity Probe A limit (p.14); Gravity Probe B orbit and guide star (p.50); Table 4 |
| `fienga2023.yaml` | Fienga & Minazzoli, arXiv:2303.01821v2 (`a60b7381…b6aff2`) | Table 10 (1σ uncertainties of supplementary perihelion advances, six planets); Eq. (68); the authors' warnings against using such numbers; MOND quadrupole Q2 fit; dark-matter bound at Saturn |
| `gpb2011.yaml` | Everitt et al., arXiv:1105.3456v1 (`17bd737c…bf948d`) | joint and per-gyroscope drift rates (Table II), GR predictions, corrections applied, error budget (Table III) |
| `galileo2018.yaml` | Delva et al., arXiv:1812.03711v1 (`1ded2da1…f06bdd`); Herrmann et al., arXiv:1812.09161v1 (`c76148cb…08d410`) | redshift violation parameter α from each analysis, orbit description, what each quotes for Gravity Probe A |
| `eht.yaml` | EHT M87 Paper VI, arXiv:1906.11243 (`51bc4254…765e04`); EHT Sgr A* Paper VI, arXiv:2311.09484 (`12a674dc…e7b83d`); Psaltis et al., arXiv:2010.01055 (`f66f111f…580453`) | M87: ring diameter, θg by three methods, θg from stellar and gas dynamics (Table 7). Sgr A*: θg from VLTI and Keck, shadow diameter by three algorithms and three calibrations (Table 1), δ (Table 2) |
| `gw170817.yaml` | LVC + Fermi GBM + INTEGRAL, arXiv:1710.05834 (`bf06bd2a…60140a`) | arrival delay, distance used, assumed emission lags, bounds on (v_GW − v_EM)/v_EM |
| `binary_pulsars.yaml` | Weisberg & Huang, arXiv:1606.02744 (`5461a5ed…c91e0c1`); Kramer et al., arXiv:2112.06795 (`9d1b5b4d…bddc6a4`) | Keplerian and post-Keplerian timing parameters, kinematic corrections to the orbital period derivative, mass ratio of the double pulsar, observed/GR ratios |
| `llr.yaml` | Williams, Turyshev & Boggs, arXiv:gr-qc/0411113v2 (`569be464…21c9a53`); Biskupek, Müller & Torre, arXiv:2012.12032v1 (`e155fe46…49c3b9b`) | geodetic precession K_gp, equivalence-principle differences, Nordtvedt η, Ġ/G |

`orbital_elements.yaml` is generated, not typed: `python3 data/gravity-tests/make_orbital_elements.py`
derives mean semi-major axes, eccentricities and Kepler periods of the eight planets from `erfa.plan94`
(pyerfa 2.0.1.5; IAU SOFA routine PLAN94, planetary theory of Simon et al. 1994), because no paper on this
machine prints the orbital elements of Mercury. For Mercury it gives a = 0.3870983 au, e = 0.205632,
P = 87.96913 d; a linear fit to the heliocentric longitude gives 87.96915 d.

Known oddities in the sources, kept as printed and flagged in the files:

- The lead's brief lists Will's review as arXiv 1403.4658; the review on this machine is 1403.7377
  (1403.4658 is a paper on superfluid turbulence).
- Weisberg & Huang's Table 2 heads the Einstein-delay row "γ (ms)" and prints 0.004307(4); the value is in
  seconds (4.307 ms).
- Will quotes the Gravity Probe B predictions as 6630 and 38 mas/yr; the experiment's paper gives 6606.1 and
  39.2 mas/yr. The evals use the experiment's paper.
- Fienga & Minazzoli's Table 1 column "∆ϖ̇ as computed with general relativity" is not used: its entries for
  the planets other than Mercury do not match Eq. (68) of the same paper evaluated with the elements above.
- Fienga & Minazzoli's Table 10 gives uncertainties only. The fitted central values of the supplementary
  advances are not on this machine.
- Gravity Probe A is quoted three ways: "|α| < 2 × 10⁻⁴" (Will), "within 7 × 10⁻⁵" (Herrmann et al.) and
  "|α| ≤ 1.4 × 10⁻⁴" (Delva et al.). No central value is printed in any of them.
