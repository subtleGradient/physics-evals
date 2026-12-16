# evals/lorentz — the null tests that decide whether a medium is admissible

A theory in which the vacuum is a medium has to explain three things before anything else:

1. why nobody can detect motion through the medium;
2. why there is one speed for light of all energies;
3. why all bodies fall alike.

These are the cheapest and sharpest invalidations of continuum theories, so this pack is the gate:
eight evals, 28 measured numbers (recounted from the case lists on 2026-12-15; the last two rows of the
table were added in session 3 by pk-gravity2b, see [docs/session3/pk-gravity2b.md](../../docs/session3/pk-gravity2b.md)),
each a few lines of arithmetic for a theory to answer.

| eval | what is asked | data | points |
|---|---|---|---|
| [light-speed-isotropy](light-speed-isotropy/README.md) | anisotropy of the two-way speed of light for a laboratory moving through the medium, in three candidate rest frames | rotating cavities: Herrmann 2009, Nagel 2015 | 4 |
| [time-dilation-ives-stilwell](time-dilation-ives-stilwell/README.md) | the laser frequency that a fast ion's second transition needs, given the first | ⁷Li⁺ at 0.338 c, Botermann 2014 | 1 |
| [electron-isotropy](electron-isotropy/README.md) | anisotropy of the electron's kinetic energy in a moving atom | trapped ions: Pruttivarasin 2015 (Ca⁺), Sanner 2019 (Yb⁺) | 3 |
| [vacuum-dispersion-grb](vacuum-dispersion-grb/README.md) | arrival delay of photons per GeV and per GeV² over cosmological distances | four Fermi-LAT bursts, Vasileiou 2013 | 8 |
| [free-fall-universality](free-fall-universality/README.md) | difference of the free-fall accelerations of two compositions, towards the Earth and towards the galactic centre | Eöt-Wash Be–Ti, MICROSCOPE Ti–Pt | 3 |
| [gw-polarization](gw-polarization/README.md) | which polarizations gravitational waves from compact binaries carry | GWTC-5.0 null-stream Bayes factors | 3 |
| [vacuum-dispersion-lhaaso](vacuum-dispersion-lhaaso/README.md) | the same arrival delay per GeV and per GeV², asked at TeV energies on one burst | LHAASO, GRB 221009A (arXiv:2402.06009, Table I) | 2 |
| [fine-structure-drift](fine-structure-drift/README.md) | fractional rate of change of the fine-structure constant between a stated epoch and now | atomic clocks, the Oklo reactor, meteorites, quasar spectra, as compiled in Will 2014 (arXiv:1403.7377, Table 1) | 4 |

Observables and field names: [OBSERVABLES.md](OBSERVABLES.md).

## Asking a null question so that "zero" is not enough

An exactly symmetric theory answers zero whatever the inputs, and so does a table of zeros. The
jitter probe cannot tell them apart. Each null eval of this pack therefore carries a
**symmetry-breaking handle**: an input whose real-world value is the symmetric one and to which a
theory that *derives* the null must respond.

| eval | handle | real value | a derived null answers |
|---|---|---|---|
| light-speed-isotropy | `matter_to_light_speed_ratio` r | 1 | q − q² ≈ (β²/2)(1 − 1/r²) |
| electron-isotropy | the same, for electrons | 1 | 1/q² − 1 ≈ β²(1 − 1/r²) |
| free-fall-universality | `binding_energy_weight_ratio` | 1 | (1 − r) × difference of binding fractions |
| vacuum-dispersion-grb | none: an invariant vacuum has no scale to vary | | off-grid probes instead; an exact zero is flagged `insensitive` |

(q² = (1 − β²)/(1 − β²/r²).) A theory that responds to nothing is flagged `asserted-null` by the
harness (`probes.null_handle` in eval.yaml). The handle for the two kinematic evals is physics,
not bookkeeping: it is the statement that a rod or an atom is an equilibrium of fields, and that
its shape when moving follows from *their* characteristic speed. A theory that passes with the
handle has shown the mechanism by which its medium hides; a theory that passes without it has
said that the medium hides.

What the probe shows on the reference theories (2026-12-15):

| theory | light isotropy | electron isotropy | free fall |
|---|---|---|---|
| status-quo | PASS, responds to r | PASS, responds to r | PASS, responds (status `postulated`: general relativity assumes it) |
| ether-lorentz | PASS, responds to r | PASS, responds to r | — |
| ether-rigid, newton | FAIL; elasticity 2 in v | FAIL; elasticity 2 in v | newton: PASS, `asserted-null` |
| asymmetric-tensor | PASS, `asserted-null` | not stated in the manuscripts | PASS, `asserted-null` |

## The pair of ethers

[`ether-rigid`](../../theories/ether-rigid/README.md) and
[`ether-lorentz`](../../theories/ether-lorentz/README.md) share a preferred frame and Maxwell's
equations in it. The first leaves matter alone and fails three evals by 7 to 13 orders of
magnitude; the second lets matter be made of the same fields and passes all four that it answers.
The pack punishes a medium that is detectable, not the idea of a medium. Two further reference
failures isolate the other two questions:
[`ether-lattice`](../../theories/ether-lattice/README.md) (a medium with a grain fails
vacuum dispersion) and
[`defect-count-gravity`](../../theories/defect-count-gravity/README.md) (weight that counts
particles fails free fall).

## Data and reductions

All numbers are typed from seven papers into [`data/lorentz-tests/`](../../data/lorentz-tests/PROVENANCE.md)
with page references; the polarization Bayes factors are vendored from the collaboration's release
([`data/lvk-gwtc5-tgr-pol/`](../../data/lvk-gwtc5-tgr-pol/PROVENANCE.md)). Two scripts keep them honest:

    python3 evals/lorentz/check_typed_numbers.py    # every typed table row is found in the PDF as printed (96 of 96)
    python3 evals/lorentz/check_reductions.py       # published summary numbers are reproduced from the typed inputs
    python3 -m unittest discover -s evals/lorentz/tests   # reductions, ranking of the reference theories, handle behaviour

The builds need `astropy` (for the Earth's nominal radius) and its `erfa` (analytic ephemeris of the
Earth, no data files) in addition to the harness requirements.

Where an eval needs more than a published number, the reduction is in [`_shared.py`](_shared.py)
and is described under `theory_laden` and in the eval's README. The places where a choice was made:

- **Sign of the Robertson–Mansouri–Sexl parameter** of arXiv:1002.1284 (parameter convention followed; the formula in the paper reads the other way).
- **Direction of the CMB dipole**: not in any file on this machine; the right ascension printed in arXiv:1002.1284 is a suspected misprint. Marginalized over right ascension where needed.
- **Projection of published tensor components** (κ̃e−, c_MN) on a velocity tensor, errors taken as uncorrelated or as the published uncorrelated combinations.
- **Gaussian errors from one-sided limits** for the gamma-ray bursts (verdict by χ²/dof band).
- **Statistical and systematic errors in quadrature** for MICROSCOPE.
- **Alloy designations read as mass fractions.**
- **One-hot encoding** of a categorical answer for the polarizations.

## Not in the pack, and why

- **Kennedy–Thorndike** (velocity dependence of the cavity-versus-clock comparison) and the older
  Ives–Stilwell points: no source with the numbers on this machine.
- **Speed of gravitational waves** (GW170817) and **lunar laser ranging**: gravity pack.
- **Nuclear-spin anisotropy** (Hughes–Drever, comagnetometers), **birefringence**, **threshold
  effects** and the rest of the Data Tables for Lorentz and CPT Violation (arXiv:0801.0287, source
  in `Uploads/18_datasets-cosmology-addendum/`): several hundred bounds on coefficients of the
  Standard-Model Extension. They are usable only through a map from a theory to those
  coefficients; for the reference theories of this pack that map exists for the photon and
  electron sectors, which the evals above already use at their best published precision.
