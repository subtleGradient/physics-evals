# pk-optics2: optical constants of real materials as measured (third session)

Source: `~/Uploads/02_refractiveindex-info-optical-constants` (the refractiveindex.info database, CC0, 4198 files).
Started 04:41 UTC on 2026-12-16; red commit `2127bc6` at 04:45, before any theory was run.

## What is committed

| what | where | commit |
|---|---|---|
| 47 database files, unchanged (the reviewer compared them byte for byte with the upload), and a provenance file | `data/refractiveindex-info/` | 2127bc6 |
| number densities of He, Ar, Kr, Xe gas and of the three liquids from reference equations of state, with the script that writes them | `data/coolprop-noble-fluids/` | 2127bc6 |
| four evals, each with eval.yaml, build.py, README.md; two shared helpers | `evals/matter/{helium-refractivity-1976, noble-liquids-clausius-mossotti-1969, noble-condensed-dispersion-1969, gas-dispersion-vacuum-uv-1976}`, `evals/matter/_optics.py`, `_optics_rows.py` | 2127bc6, later edits listed below |
| the status quo's answers, additive | `theories/status-quo/modules/optics.py`, `observables.d/optics.yaml`, `derivations/helium_polarizability_check.{py,out}` | 0cf8eb7 |
| five historical rows | `theories/{newton-emission-refraction, gladstone-dale-1863, non-dispersive-ether, cauchy-dispersion-1836, independent-electron-atom}` | 22596eb |
| registry lines, pack README section, wish-list lines | `evals/matter/OBSERVABLES.md`, `evals/OBSERVABLES.md`, `evals/matter/README.md`, `docs/DATA_WISHLIST.md` | 2127bc6 and the last commit |

## The ruling, and what is honest to claim

The independent reviewer (audit-evals-a) ruled all four **shown, not counted**: no file prints an uncertainty, the
error models are this repository's, and the data show one of them to be too tight. I agree with the ruling; the
`counts_note` of each eval carries it.

Honest to claim:

- The four questions are well posed and theory-agnostic, use only values the database marks as tabulated
  measurements, and pass `./pe selftest`.
- Helium's refractivity is computed in this repository from the two-electron Schrödinger equation (no quoted
  polarizability), checked against closed forms, and lands within 0.2 % of the 1976 table at every wavelength.
  The eval needs quantum mechanics and electromagnetism in one calculation.
- The ranking by closeness of three historical rules for a liquid's index (Lorentz–Lorenz about 1 %, Gladstone–Dale
  4 to 9 %, Newton 13 to 21 %) is robust against any plausible error of the inputs.
- For the shape of dispersion in the condensed rare gases, the Lorentz–Lorenz transfer with the atom unchanged is
  not the best rule; the empirical Gladstone–Dale rule is closer in four of six cases.

Not honest to claim:

- Any PASS, FAIL or TENSION of these evals as a measurement of a theory. Under the stated errors nearly every
  row fails, and the errors are invented by rule.
- That the status quo "fails Clausius–Mossotti". Its answer there is the unchanged-atom approximation, flagged
  approximate; a calculation of the liquid's electronic structure is not in this repository.
- That the +1.1 % (argon) against −0.5 % (krypton) and −0.4 % (xenon) pattern is physics. The gas tables come from
  two laboratories; Koch's krypton sits 0.3 to 0.5 % above two other laboratories' formulas.
- That the helium table has a 0.35 % slope error. The calculation says so, and the comparison with the
  Mansfield–Peck formula in the visible (a constant −0.22 % offset, no slope) supports it, but the paper and its
  stated uncertainty are not on this machine.

## Numbers of the last run (2026-12-16 04:52 UTC, with probes; status quo and the five rows only)

| row | helium-refractivity | noble-liquids | noble-condensed-dispersion | gas-dispersion-vacuum-uv |
|---|---|---|---|---|
| status-quo | TENSION, χ²/dof 2.94, closeness 100 % | FAIL 26.5, 79.7 % | FAIL 55.8, 86.5 % | FAIL 89.7, 84.0 % |
| gladstone-dale-1863 | – | FAIL 100, 38.1 % | FAIL 26.6, 88.2 % | – |
| newton-emission-refraction | – | FAIL 449, 22.0 % | FAIL 196, 78.0 % | – |
| cauchy-dispersion-1836 | – | – | – | FAIL 1.0e4, 52.5 % |
| non-dispersive-ether | declines | declines | FAIL 4445, 54.2 % | FAIL 9.2e4, 31.1 % |
| independent-electron-atom | FAIL 5600, 12.2 % | – | – | – |

Per-case deviations are in the eval READMEs and in the pack README.

## What changed after the red commit (all disclosed in commit messages)

1. The unscored probe of the two dielectric evals had four gas points; the status quo needs five to fit
   resonances, declined the probe and was flagged lookup-like. The probe now has eight. No case, target or error
   changed.
2. The status quo's helium answer: the first run had no finite-nuclear-mass correction and stated 5 parts in 10⁴
   as uncomputed (χ²/dof 2.97; 2.00 with the stated uncertainty). The reduced-mass factor was then computed
   (+4.1 parts in 10⁴) and the stated uncertainty lowered to 1 part in 10⁴ (2.94; 2.89). The reviewer counts
   this change as a second reason not to count the eval.
3. `noble-condensed-dispersion-1969` no longer jitters the gas table (a uniform factor on it is invisible to the
   Gladstone–Dale rule, which the probe read as a rough response).
4. `selected_for` lists corrected to the rows that answer each eval; `counts: false` and notes after the ruling.
5. The error models were **not** changed after any run, although the first run led me to a data-against-data
   comparison that shows the gas-scale allowance (0.12 %) to be too small for Koch's krypton and xenon tables.

## Not built, and why

- **Drude model with the measured DC conductivity.** The database has infrared n and k of metals (gold by Olmon
  et al. 2012 on three samples to 25 µm by ellipsometry; Ordal et al. to 286 µm, a compilation) and no DC
  conductivity or resistivity of any sample (a search of all 4180 data files for "resistivity" and "dc
  conductivity" finds three material descriptions and one doped oxide). Nothing else on this machine tabulates the
  resistivity of gold, and a number from memory is not allowed. Without it the test reduces to "does one
  infrared point predict the others", which can be built (Olmon's three samples) but has no errors in the file
  and would be a fifth shown eval; I stopped at four.
- **Fresnel reflectance at normal incidence against measured reflectance.** The database stores n and k, never a
  measured reflectance; 26 files mention reflectance in their notes, as the quantity n and k were derived from.
- **Kramers–Kronig consistency of n and k of one sample.** 919 files tabulate n and k together. Where the notes say
  how they were obtained, it is mostly from one measured spectrum and its Kramers–Kronig transform (circular), or
  from ellipsometry over a band too narrow to integrate over without assuming the rest of the spectrum. A test
  would need k over the whole absorbing range and n measured independently (a prism); the database does not
  mark which files are of that kind, and the papers are not here.
- **A glass.** Every optical-glass entry (folder `glass/`) is a manufacturer's dispersion formula, not tabulated
  measurements.
- **Liquid water from its vapour or at several temperatures.** Water's tabulated entries are Kramers–Kronig
  compilations; the precise index at 19 to 24 °C (Daimon and Masumura) is given as fitted formulas.

Three files do print an uncertainty and could support counted evals if a question with a computable answer is
found: silicon (`Si/nk/Schinke.yml`, tabulated n and k with relative uncertainties of the absorption
coefficient), germanium (`Ge/nk/Burnett.yml`, a formula with standard uncertainties of 2 to 8 × 10⁻⁵) and
GaAs (`GaAs/nk/Perner.yml`, a formula, 3.3 × 10⁻⁴). I did not find a question for them that a row here can answer
from its postulates rather than by fitting the same formula.

## What a classical continuum model of space would have to say

A model in which light is a wave of a continuous medium filling space has to say, for each eval, what matter does
to that medium. (1) **Helium's refractivity**: it needs an atom. The number to reproduce is the helium atom's
polarizability, 1.383 a₀³, and its growth with frequency; a medium with no account of two bound electrons must
decline, and one that models the atom as a defect of fixed size must say what sets the size and stiffness, since a
rigid or unscreened atom is 2.5 times too stiff. (2) **Liquid from gas**: it needs a rule for how the loading of
the medium adds up when the atoms are close. Loading proportional to density alone, in the form n² − 1
(Newton, and Fresnel's ether-density hypothesis) or n − 1, misses by 13 to 21 % or 4 to 9 %; the measured answer
requires that each atom respond to the field of its neighbours as well as to the wave (the 1/3 local-field term),
which in a continuum picture is an interaction between the defects mediated by the medium itself. (3) **Dispersion
in the condensed phase**: it needs resonances, and it needs them to shift when atoms are packed together; a
medium whose wave speed is independent of wavelength fails outright, and one that moves the free atom's resonances
unchanged into the dense phase overshoots the blue end by 0.4 to 0.8 %. (4) **Vacuum ultraviolet from the
visible**: it needs the dispersion of a gas to rise towards a pole at the atom's absorption lines; a granular
medium without resonances (Cauchy) falls 5 to 8 % short at 0.17 µm, and the pole's position has to come out at the
wavelengths where the atom is seen to absorb. In short: the vacuum part of such a model is not tested by any of
the four; its model of the atom and of the atom's coupling to the medium is tested by all of them.

## Data I wish the owner would supply

- The papers behind the four evals, with their tables and stated uncertainties: Smith, Huber and Parkinson,
  Phys. Rev. A 13, 1422 (1976); Sinnock and Smith, Phys. Rev. 181, 1297 (1969) (with the densities they used,
  solids included); Leonard, At. Data Nucl. Data Tables 14, 21 (1974) (Koch's data and their conditions);
  Larsén, Z. Physik 88, 389 (1934); Mansfield and Peck, J. Opt. Soc. Am. 59, 199 (1969) and Bideau-Mehu et al.,
  JQSRT 25, 395 (1981) with the measured points behind their formulas. With them the helium eval could be
  counted first.
- A modern absolute refractivity of helium with its uncertainty (refractive-index gas thermometry reaches parts
  in 10⁶), which would turn the helium eval into a test at the level of the relativistic corrections.
- For metals: DC resistivity and infrared n, k of the same sample (the Hagen–Rubens and Drude test); a measured
  normal-incidence reflectance spectrum with independently measured n, k (Fresnel); for Kramers–Kronig, a
  transmission-derived k over the full band with a prism-measured n.
- Densities of solid argon, krypton and xenon against temperature, so that the solids can join the
  Clausius–Mossotti eval.

## What I would do next

1. Give the status quo the positions of the first absorption lines (NIST ASD, on this machine for some atoms) as a
   declared measured input of the vacuum-ultraviolet continuation, and see whether krypton's −0.74 % closes.
2. Build the gold infrared eval (one reference point predicts the rest; Maxwell's frequency-independent
   conductivity against Drude's relaxation time) as a shown eval, ready for a resistivity when one arrives.
3. Ask whether the maxwell-electrodynamics part should own the three fitted-table answers and the standard-model
   part the helium calculation (put to fixer-2, who assigns modules to parts).
