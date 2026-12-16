# cross/primordial-helium

**Asked.** Given the mass density of baryons today, the temperature of the microwave background, the lifetime of the free
neutron, the binding energy of the deuteron and three families of light neutrinos: what fraction of all nucleons was bound
in helium-4 before any star had formed? Observable `cosmo.primordial_helium`, one output, one scored case.

**Why it is in the cross pack.** One calculation needs three sectors. The expansion rate of a universe filled with
radiation is gravity (cosmology). The rates that turn neutrons into protons and back, and the neutrino background, are
the weak interaction (particle). The temperature at which the deuteron survives, and the fusion that follows, are nuclear.
Change the law of any one and the number changes. General relativity alone, the Standard Model alone and a nuclear model
alone each lack two of the three.

**Data.** 4 n_He / n_b = 0.2449 ± 0.0040 (Aver et al. 2015), as quoted in Sec. 7.6.1 of Planck 2018 results VI
(arXiv:1807.06209, PDF page 52). Typed in [data/primordial-abundances/planck2018_sec76.yaml](../../../data/primordial-abundances/planck2018_sec76.yaml),
with the page and the sentences in [PROVENANCE.md](../../../data/primordial-abundances/PROVENANCE.md). The abundance papers
themselves are not on this machine. Inputs: ω_b h² = 0.02237 (Planck 2018 Table 2) turned into 4.20 × 10⁻²⁸ kg/m³; T₀ =
2.7255 K; τ_n = 880.2 s (the value the source uses); the deuteron's binding 2.2245662 MeV (AME2020).

**The analyses disagree, and the eval says so instead of hiding it.** The same page quotes Peimbert et al. (0.2446 ±
0.0029, consistent) and Izotov et al. (0.2551 ± 0.0022, "2.2 σ to 2.9 σ" from the other two, attributed to modelling).
The eval scores the analysis the source takes as its baseline, with its published error and no floor; the table below
gives each row's distance from all three.

**What the eval can and cannot show.**

- It reaches an epoch no other eval on the board reaches: temperatures of 1 MeV to 0.05 MeV, the first minutes. A theory
  with another expansion law there, another number of light species, or another weak interaction gets another number.
- It cannot distinguish theories that share the hot big bang with general relativity and the Standard Model.
- The baryon density handed out is a product of a ΛCDM fit to the microwave background. A rival cosmology may contest it;
  a row that answers with a baryon density of its own is answering another question and should say so.
- One number. No holdout. The error of the measurement is itself in dispute (Izotov et al.).
- Deuterium (10⁵ D/H = 2.527 ± 0.030, Cooke et al. 2018, typed in the same file) is the sharper test of the baryon
  density and is not asked: it needs the network of nuclear reaction rates, which are measured cross sections that are
  not on this machine.

**Theory-laden.** See `theory_laden` in [eval.yaml](eval.yaml).

**Scores.** None yet: this is the red commit. No theory answers `cosmo.primordial_helium`.
