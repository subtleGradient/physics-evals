# Session 3, helper pk-tabletop: table-top classics and the triboelectric series

Written 2026-12-16 (UTC) by the helper that built them. Numbers are from runs of single theories without
probes; the lead's full run supersedes them.

## What is committed

| eval | year | source on this machine | scored | status quo | rival rows |
|---|---|---|---|---|---|
| electromagnetism/cathode-rays-thomson-1897 | 1897 | Wikisource transcription, by script | 11 values of m/e, four apparatus | PASS, χ²/dof 1.78 (limit 2) | crookes-radiant-matter FAIL (442) |
| electromagnetism/fizeau-drag-1886 | 1886 | Wikisource transcription | 3 fringe shifts, one common error | PASS, 0.85 | hertz-electrodynamics FAIL (27 σ); fresnel-ether-drag PASS (0.67, selected) |
| electromagnetism/gyromagnetic-barnett-1915 | 1915 | scan, typed | 1 number | PASS, 1.1 σ | classical-orbital-magnetism FAIL (10.6 σ) |
| electromagnetism/photoelectric-millikan-1916 | 1916 | scan, typed | 6 potential differences | PASS, 0.34 | classical-wave-light FAIL |
| electromagnetism/stern-gerlach-1922 | 1922 | scan, typed | 1 count, 2 moments | PASS, 1.05 | classical-orbital-magnetism FAIL (count); sommerfeld-space-quantization FAIL (6.4, count) |
| electromagnetism/compton-shift-1923 | 1923 | scan, typed | 4 wavelengths | PASS, 0.60 | classical-wave-light FAIL (64); pk-radiation's newtonian-light-quanta FAIL (4.3) |
| electromagnetism/triboelectric-series-polymers | 2019 | publisher's spreadsheet, by script | 49 charge densities, 15 held out | out of scope (stated reason) | none exists |
| electromagnetism/triboelectric-sign-inorganic (not counted) | 2020 | publisher's spreadsheet, by script | 16 signs | **FAIL**, 9.9 | none |
| mechanics/cavendish-earth-density-1798 | 1798 | scan, typed | 1 number, G forbidden | out of scope | pk-history's newton-earth-density-guess PASS (selected) |

Data: `data/tabletop-originals/` (typed YAML with printed and PDF pages, two extraction scripts, PROVENANCE.md)
and `data/triboelectric-zou/` (extraction script, two CSV files, PROVENANCE.md). Status quo: additive
`theories/status-quo/modules/tabletop.py` and `observables.d/tabletop.yaml`. New historical rows, each with a
claims block: `classical-orbital-magnetism`, `classical-wave-light`, `hertz-electrodynamics`,
`fresnel-ether-drag`, `crookes-radiant-matter`, `sommerfeld-space-quantization`. The two ether rows also answer
pk-history's `electromagnetism/stellar-aberration-1729`: `fresnel-ether-drag` PASS (1.14, the status quo's number
to a part in 10⁸; its pass was known), `hertz-electrodynamics` FAIL (14 σ: a carried ether has no aberration). The reviewer
`audit-evals-a` re-read every typed number against the page images (review/typed_numbers_checked_3.md).

## What is honest to claim, and what is not

Honest:

- Six classic experiments are on the board with the numbers their authors printed, each with at least one
  historical rival that gave a definite different answer and fails by a wide margin. The suite ranks them.
- The status quo's calculation passes all six. Two passes are not comfortable: Thomson's cathode rays at
  χ²/dof 1.78 against a limit of 2 (his two methods disagree by a factor of three and the error model says so),
  and Barnett's field at 1.1 σ with an error of 12 % that is our guess.
- On the one question about contact charging where accepted physics says something definite (the sign from
  the work functions), the status quo's answer **fails** on the published data: 5 of 5 negative solids right,
  most of the 11 weakly positive ones wrong or undecided. The eval is not counted, and the failure says at least
  as much about literature work functions of insulators as about the rule.
- Nobody on the board computes the triboelectric series. The polymer eval is counted and is expected to be a
  dark column for every row.

Not honest to claim:

- That any of the six passes is a prediction that could have failed. Every one was added knowing the textbook
  answer and knowing that the rival fails.
- That the errors of Barnett, Compton and Thomson are measured. The papers print none; the models are ours,
  written into each `eval.yaml` before a theory was run, and those evals use a chi-squared band. The counts
  in stern-gerlach (2 beams) and the signs in triboelectric-sign are scored by a convention.
- That `fizeau-drag-1886` supports relativity over Fresnel's ether. It cannot tell them apart (3 % against an
  error of 4.6 %); `fresnel-ether-drag` passes it and is named under `selected_for`.
- That `stern-gerlach-1922` shows spin. Bohr's 1922 explanation gives the same two numbers.
- That "zero" is a printed prediction of the wave theory for the photoelectric slope, or "three beams" a printed
  prediction of Sommerfeld for silver, or "one charge per molecule" of Crookes: all three are our readings and are
  flagged `stated: false` (shown as `implied`).
- That this pack crosses sectors. By the board's rule quantum theory with electromagnetism is one domain.

Two departures from a source, both declared where they occur: the wavelength of Michelson and Morley 1886 is
transcribed as 0.00057 cm and used as 0.000057 cm; Cavendish's printed mean 5.48 is replaced by the mean of his
own table, 5.448.

## Not built, and why

- **Michelson and Morley 1887** (the table of fringe readings is in the uploads, twice). Turning sixteen
  azimuth readings into an anisotropy needs a harmonic fit with a drift removed, the azimuth of the marks is
  not stated, and the light path is in air, for which the existing rows of `lorentz.light_speed_anisotropy`
  decline. An hour of careful work; the modern versions in `evals/lorentz` are a billion times more precise.
- **Kaufmann 1901 to 1906** (deflections of fast electrons; in Planck's 1906 paper in the Wikisource folder,
  nine points with the predictions of Abraham's and of Lorentz's electron). The one classic where the data at
  first favoured the wrong theory. The question needs the field integrals of the apparatus as inputs; they are
  in Planck's paper and take a day to reduce honestly.
- **Millikan's oil drops 1913** (scan in the uploads). The elementary charge is exact by definition in the SI
  the harness uses, so it cannot be "forbidden" as G is; the eval would be a test of Millikan's viscosity of
  air. A version that asks only for the ratios of charges on one drop (integers) would be sound and was not built.
- **Franck and Hertz 1914**, **Hall 1879**, **Faraday 1846**: one number or none in old scans. The two arXiv
  papers on Verdet constants in the tabletop folder would give a Faraday-rotation eval (Becquerel's formula needs
  dn/dλ, available from the refractive-index database); not started.
- **Modern measurements of G** (the table in arXiv:1505.01774 in the tabletop folder): a second eval with G
  forbidden, on a dozen modern values that famously disagree with each other. Not started.
- **Quantum Hall resistance** (graphene against GaAs to parts in 10¹¹; papers in the tabletop folder) and the
  **Sagnac** ring laser GINGERINO: not started.
- **Einstein and de Haas 1915 itself**: not in the uploads. Barnett 1915 measures the same ratio.
- **The 2025 paper on a triboelectric series of identical materials** (in the europepmc folder): not read
  beyond its title. If contact history orders identical samples, the premise of a fixed series per material is
  weaker than the polymer eval assumes; its README should be revisited by whoever reads that paper.
- **A part of the status quo as its own row**: not built, to avoid a second copy of the same answers. See the
  last section.

## Data wish list

1. Einstein and de Haas (1915), Barnett's later papers (1917 to 1925) and a review table of the gyromagnetic
   factor g′ of iron, cobalt, nickel and alloys with errors (G. G. Scott, Rev. Mod. Phys. 34, 102, is cited in
   the uploads but not present). With them the eval would test the few-percent orbital contribution, not only
   the factor of two.
2. Barnett-effect data for gadolinium, terbium and dysprosium as numbers (arXiv:2211.02241 in the uploads shows
   them as figures only). They would test Landé's g for 4f shells: 2, 3/2 and 4/3.
3. Compton's second paper (Phys. Rev. 22, 409, 1923) with the resolved shifted and unshifted lines at several
   angles, and Zeeman's measurements of the Fizeau coefficient with monochromatic light (1914 to 1916), which
   separate Lorentz's dispersion term from Fresnel's formula.
4. The scan of Michelson and Morley 1886 (to settle the wavelength slip and recover the individual readings).
5. For triboelectricity: work functions measured on the same samples that were charged; the same series against
   a second counter-body; the composition of the commercial polymers. Without the first, the sign eval tests
   the literature as much as the rule.
6. The owner's list also named Davisson and Germer, Rutherford scattering (Geiger and Marsden's counts) and
   Coulomb: none is in the four folders given to this helper.

## What a classical continuum model of space would have to say about each eval

A model in which space is a continuous medium and matter and light are motions of it (`fluid4d`, the
asymmetric-tensor fork) meets these evals as follows. None of this is implemented; other helpers own those rows.

- **fizeau-drag-1886.** The most direct question to a medium. If flowing water carries the medium with it, light
  is dragged fully and the row fails like `hertz-electrodynamics`. If the medium ignores the water, the
  answer is zero. The measured 0.44 follows only if water is itself a pattern of waves of the medium obeying
  the same Lorentz-invariant equations as light, so that velocities add relativistically; then the model's
  answer is the status quo's, with the dispersion term, and must be declared as such.
- **gyromagnetic-barnett-1915.** Any circulating charged fluid whose charge and mass are distributed alike has
  moment over angular momentum e/2m and fails by a factor of two, as `classical-orbital-magnetism` does. The
  model needs an electron whose magnetic moment per unit angular momentum is e/m: either a derivation (charge
  and mass distributed differently in the vortex, which then has to survive the other evals) or Dirac's g = 2
  adopted as a postulate and named.
- **stern-gerlach-1922.** A classical vortex or gyroscope in a field precesses at whatever angle it arrived
  with: one broadened beam. The model must give exactly two orientations for a single silver atom and nothing in
  between; continuum mechanics has no such statement. Without a spinor structure this eval is a FAIL, not an
  out of scope, if the model claims to describe the electron.
- **photoelectric-millikan-1916.** A continuous wave must hand over energy to one electron in amounts hν,
  independent of intensity, with the same h for every metal. A threshold of the medium (say, for shedding a
  vortex ring) could give lumps; it has to give this lump, proportional to frequency, from the same constant
  that sets atomic levels. Otherwise the answer is `classical-wave-light`'s.
- **compton-shift-1923.** The same lump must carry momentum h/λ and collide with one electron, and the
  electron must recoil with relativistic energy: pk-radiation's row with a light quantum and a Newtonian
  electron already fails on the gamma-ray points (χ²/dof 4.3). A driven charged fluid re-radiates at the
  driving frequency and gives no shift.
- **cathode-rays-thomson-1897.** The model must have one kind of charged excitation with one ratio m/e whatever
  the gas. If it takes the electron's mass and charge from experiment its answer is the status quo's; if it
  derives either, this is where the number is checked, to a factor of two only.
- **triboelectric-series-polymers and -sign-inorganic.** Nothing, unless the model is also a theory of
  condensed matter. Out of scope, as for every other row; a claim to the contrary would be the most surprising
  cell on the board.
- **cavendish-earth-density-1798.** The eval forbids G. A medium theory that derives the strength of gravity
  from properties of the medium (a density, a compressibility, a length) without consuming G answers here for
  the first time; one that takes G from experiment is out of scope like the rest.

## What the parts of the status quo need at integration

- **standard-model** is the natural part for this pack. One entry in the CUT of
  `derivations/sync_from_status_quo.py` makes it answer: lender `status-quo`, module `modules/tabletop.py`,
  fragment `tabletop`, excluding `contact.charge_density` and `contact.charge_sign` (condensed matter, not
  the Standard Model). Constants h, e, c, m_e; no parameters.
- **general-relativity, lambda-cdm, strong-phenomenology** need a one-line reason for the pack
  `electromagnetism` ("no quantum theory of matter and light"). `light.moving_medium_fringe_shift` is special
  relativity alone, so general-relativity could take that one observable.
- **Rows owned by others that have a real answer here**, for their owners: `bohr` (two beams and one magneton
  for silver: a pass for a reason later found wrong; nothing on the others); `quantum-mechanics` without spin
  (an s-state has no moment: one undeflected beam on stern-gerlach, and g = 1 on barnett: two instructive
  failures); `dirac` (g = 2: passes both); `ether-rigid` (an undragged ether gives zero on fizeau-drag, a
  failure of 22 σ, if its owner reads the theory that way; Fresnel's own stationary ether is `fresnel-ether-drag`).
- **pk-radiation** added `modules/gamma_rays.py` and `observables.d/gamma_rays.yaml` to
  `theories/classical-wave-light`; they are that helper's files.
- **mechanics/cavendish-earth-density-1798** uses `forbidden_constants: [G]`. If the harness lists forbidden
  constants per eval on the page, this is the second eval of that kind after `atomic/fine-structure-constant`.
- The pack README (`evals/electromagnetism/README.md`) has my table first and pk-history's section after it;
  the two should be merged into one table at integration.
