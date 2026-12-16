# dynamics/graviton-mass-bound

**Question.** Is the carrier of gravitational waves massless? If it had a rest mass m, waves of lower
frequency would travel slower, v/c = 1 − (m c²)²/(2E²) for quanta of energy E, and a chirp that sweeps from
tens to hundreds of hertz would arrive stretched. The theory returns m in eV/c².

**Why it is here.** Massive gravity and bimetric gravity (de Rham, Gabadadze and Tolley, arXiv:1011.1232;
Hassan and Rosen) give the graviton a mass on purpose; the test paper in
`~/Uploads/03a_arxiv-gravity-tests-lorentz-extra-dims/massive-bimetric-gravity` is the LIGO–Virgo–KAGRA
analysis of the third catalogue.

**Data** (typed in `data/modified-gravity-tests/graviton_mass.yaml`, page 23 of the PDF, machine-checked):

| | |
|---|---|
| 90% credible upper bound, 43 events combined | 2.42 × 10⁻²³ eV/c² |
| the same from the previous catalogue (GWTC-2) | 3.09 × 10⁻²³ eV/c² |
| Solar System bound quoted by the paper | 3.16 × 10⁻²³ eV/c² |

**What the theory sees.** The Hubble constant (73 km/s/Mpc, the value `dynamics/g-dot` already gives), so that
a theory whose mass is tied to cosmic acceleration has an input to respond to. Two more values are asked and
not scored.

**Error model (fixed before any theory was run; it is ours).** A Gaussian centred on zero whose one-sided 90%
point is the published bound: σ = 2.42 × 10⁻²³ / 1.2816 = 1.89 × 10⁻²³ eV/c². PASS for χ² ≤ 2, TENSION to 4,
FAIL beyond.

**Counted?** No (`counts: false`): a one-sided limit made into a Gaussian centred on the status quo's answer.

**Who is favoured by this eval existing.** General relativity and every row that borrows its waves answer
zero and pass. A graviton mass of the order of ħH₀ ≈ 1.6 × 10⁻³³ eV also passes, by ten orders of magnitude:
the bound does not touch the theories the folder is about. It would fail a theory that needed a mass above
about 3 × 10⁻²³ eV (a Compton wavelength shorter than about 4 × 10¹⁶ m, 1.3 parsec). A blind draw from the
prior (uniform to 10⁻²⁰ eV) is not a FAIL about 0.4% of the time.

**Not counted twice.** This is a different measurement from `dynamics/gw170817-speed` (one neutron-star
merger, the speed of gravitational waves against light); here 43 black-hole mergers test the dependence of
the speed on frequency. Both are used once.

**Weaknesses.** One number from a Bayesian analysis with general-relativity templates; no handle to tell a
derived zero from an asserted one; the Solar System bound quoted for comparison is nearly as strong and rests
on entirely different assumptions (a Yukawa fall-off of the Sun's field), and is not scored.
