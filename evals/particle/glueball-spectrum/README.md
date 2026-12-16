# particle/glueball-spectrum (shown, not counted)

**What is compared with what.** On one side, the *measured* masses of seven resonances that the
Particle Data Group's 2026 review of light mesons (review 63, Secs. 63.3 and 63.4.1) names as
glueball candidates and whose listings are in the upload folder. On the other, a theory's answer
to "what is the mass of the lightest meson made of gluons alone with these J, P, C?". The lattice
masses are **not** data and are nowhere in the targets: they are the answer of one row
(`lattice-qcd`), typed from the paper with page references.

**The candidates** (typed in [data/glueballs-typed/typed.yaml](../../../data/glueballs-typed/typed.yaml)
with file, page and printed string; `check_typed_numbers.py` finds all 33 strings):

| case | J^PC | measured mass (MeV) | why it is a candidate (PDG review) |
|---|---|---|---|
| `f0-1370` | 0⁺⁺ | 1250–1440 (pole, PDG estimate) → 1345 ± 95 | "One of the three isoscalars, the f0(1370), f0(1500) or f0(1710), appears to be supernumerary" |
| `f0-1500` | 0⁺⁺ | 1430–1530 → 1480 ± 50 | same |
| `f0-1710` | 0⁺⁺ | 1680–1820 → 1750 ± 70 | same |
| `f2-2300` | 2⁺⁺ | 2297 ± 28 | seen in J/ψ → γφφ and π⁻N → φφn, "could be due to the production of the 2⁺⁺ glueball" |
| `f2-2340` | 2⁺⁺ | 2346 +21 −10 | same; BESIII's rate claimed compatible with the lattice production rate |
| `eta-1405` | 0⁻⁺ | 1408.0 +1.8 −1.2 | "a candidate for the 0⁻⁺ glueball in the fluxtube model" |
| `eta-2370` | 0⁻⁺ | 2377 ± 9 | the X(2370) of BESIII; J^PC = 0⁻⁺ since 2024; "would be a candidate for the ground state pseudoscalar glueball" |

**Why it is not counted.** That a resonance *is* the glueball is an identification, not a
measurement. Rival candidates share each J^PC, so no theory can match every case and the verdict
line is FAIL by construction. A real glueball mixes with quark–antiquark mesons and is shifted by
an amount nobody has computed. And a miss can always be read as "that one is not the glueball".
The cases are there to be read one by one.

**Error model.** PDG errors; for the three scalars, where the PDG gives only a range for the
pole, the middle of the range with half its width as one standard deviation (this eval's choice).

**Results (2026-12-15, first run).** One row answers. `lattice-qcd` carries Athenodorou and
Teper's 2020 masses for SU(3) gauge theory without quarks (1653 ± 26, 2376 ± 32, 2561 ± 40 MeV
for 0⁺⁺, 2⁺⁺, 0⁻⁺; "errors are statistical only"). The status quo declines (no lattice is run
here). Distance of each candidate from the lattice mass, in standard deviations of the
measurement and the lattice's printed error combined:

| candidate | measured | lattice (AT 2020) | distance | with the 1999 and 2006 calculations and their full errors |
|---|---|---|---|---|
| f0(1370) | 1345 ± 95 | 1653 ± 26 | 3.1σ | |
| f0(1500) | 1480 ± 50 | 1653 ± 26 | 3.1σ | 2.3σ (1730 ± 50 ± 80), 2.2σ (1710 ± 50 ± 80) |
| f0(1710) | 1750 ± 70 | 1653 ± 26 | 1.3σ | 0.2σ, 0.3σ |
| f2(2300) | 2297 ± 28 | 2376 ± 32 | 1.9σ | |
| f2(2340) | 2346 ± 16 | 2376 ± 32 | 0.8σ | 0.4σ (2400 ± 25 ± 120), 0.4σ (2390 ± 30 ± 120) |
| η(1405) | 1408 ± 2 | 2561 ± 40 | 29σ | |
| η(2370) | 2377 ± 9 | 2561 ± 40 | 4.5σ | 1.6σ (2590 ± 40 ± 130), 1.5σ (2560 ± 35 ± 120) |

(The last column uses Morningstar and Peardon 1999, Table VII, and Chen et al. 2006, Table XXI,
with statistical and scale errors in quadrature; typed in the same file.)

**What is honest to claim.**

- The lattice spectrum without quarks puts its three lightest states near three measured
  resonances: the scalar near the f0(1710) (and 3σ from the f0(1500), the other favourite), the
  tensor at the f2(2340), the pseudoscalar 184 MeV above the X(2370).
- Whether the X(2370) "is" the pseudoscalar glueball is **not** decided by this comparison. The
  most recent lattice number misses it by 4.5 of its own (statistical) standard deviations; the
  older calculations, which carry a 5% uncertainty for the scale, are 1.5σ away. The difference
  between those two statements is the uncertainty of assigning MeV to a theory without quarks,
  which the 2020 paper says it does not include. Nobody has computed what quarks do to the mass.
- The η(1405) is not the lattice's pseudoscalar glueball; it is a candidate only in models that
  put that state 1 GeV lower.
- The lattice row is a table of someone else's results. It shows what QCD is believed to predict;
  it does not show that this repository can predict anything.

**Who is favoured by this eval existing.** Lattice QCD: the candidates are, in part, candidates
*because* they lie near lattice masses (the review's own reasoning for the f0(1710), the f2(2340)
and the X(2370)), so agreement is partly selection. A theory with glueballs elsewhere would find
no candidate listed near its masses. `selected_for: [lattice-qcd]`.

**Known weaknesses.** Seven numbers; the list of candidates is the reviewers' (and cut to the
listings on this machine: f2(1950), f2(2010), η(1760) are missing); the X(2370)'s mass moved by
54 MeV between two BESIII analyses (2341.6 in K K̄η′, 2395 in K_S K_S η′), more than the 9 MeV
error of the average used; the review's text prints its mass as 2317 ± 9 where the listing has
2377 ± 9 (the listing is used); widths are not asked; there is no probe worth the name.

**Selftest (2026-12-15).** noise: FAIL, closeness −14%. oracle: PASS at 100% and flagged
`lookup-like`. Mutation detected (χ²/dof 26). Provenance verified.
