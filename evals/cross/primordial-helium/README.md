# cross/primordial-helium

**Asked.** Given the mass density of baryons today, the temperature of the microwave background, the lifetime of the free
neutron, the binding energy of the deuteron and three families of light neutrinos: what fraction of all nucleons was bound
in helium-4 before any star had formed? Observable `cosmo.primordial_helium`, one output, one scored case.

**Why it is in the cross pack.** One calculation needs three sectors. The expansion rate of a universe filled with
radiation is gravity (cosmology). The rates that turn neutrons into protons and back, and the neutrino background, are
the weak interaction (particle). The temperature at which the deuteron survives, and the fusion that follows, are nuclear.
Change the law of any one and the number changes. General relativity alone, the Standard Model alone and a nuclear model
alone each lack two of the three.

**Data.** Three analyses of the helium lines of metal-poor H II regions, as quoted in Sec. 7.6.1 of Planck 2018 results
VI (arXiv:1807.06209, PDF page 52): Aver et al. (2015) 0.2449 ± 0.0040, Peimbert et al. (2016) 0.2446 ± 0.0029, Izotov et
al. (2014) 0.2551 ± 0.0022. The target is their random-effects combination, **0.2486 ± 0.0039**. Typed in [data/primordial-abundances/planck2018_sec76.yaml](../../../data/primordial-abundances/planck2018_sec76.yaml),
with the page and the sentences in [PROVENANCE.md](../../../data/primordial-abundances/PROVENANCE.md). The abundance papers
themselves are not on this machine. Inputs: ω_b h² = 0.02237 (Planck 2018 Table 2) turned into 4.20 × 10⁻²⁸ kg/m³; T₀ =
2.7255 K; τ_n = 880.2 s (the value the source uses); the deuteron's binding 2.2245662 MeV (AME2020).

**The analyses disagree, and which one is scored would decide the verdict.** Izotov et al. is "2.2 σ to 2.9 σ" from the
other two, and the source says the standard prediction is in "3.6–3.8 σ tension" with it. The first version of this eval
(commit 289f85c) scored Aver et al. alone, because the source calls it the more conservative. The reviewer objected: that
chooses the verdict by choosing the reduction. Before any theory was run through the harness the target was changed to
the combination of all three by the rule already used for big G (DerSimonian and Laird, [../_shared.py](../_shared.py)):
χ² about the weighted mean 10.4 for 2 degrees of freedom, between-analysis scatter τ = 0.0060, mean 0.2486, standard
error 0.0039. The three are not independent (overlapping objects), so τ is a lower bound on what is unrecognized. The table
below gives each row's distance from each analysis as well.

**What the eval can and cannot show.**

- It reaches an epoch no other eval on the board reaches: temperatures of 1 MeV to 0.05 MeV, the first minutes. A theory
  with another expansion law there, another number of light species, or another weak interaction gets another number.
- It cannot distinguish theories that share the hot big bang with general relativity and the Standard Model.
- The baryon density handed out is a product of a ΛCDM fit to the microwave background. A rival cosmology may contest it;
  a row that answers with a baryon density of its own is answering another question and should say so.
- One number. No holdout. The wide error of the combination favours every row that lands between 0.237 and 0.260: the
  eval separates "a quarter of the nucleons" from rows that give no helium or twice as much. It does not test the third
  decimal.
- Who can earn the cell: a row that borrows the status quo's calculation or gives its number is drawn as a twin and does
  not count. A row with another expansion law or another weak interaction passes or fails on its own. Rows that should
  decline: general relativity alone, the Standard Model alone, a nuclear model alone, a cosmology with no hot dense phase.
- Deuterium (10⁵ D/H = 2.527 ± 0.030, Cooke et al. 2018, typed in the same file) is the sharper test of the baryon
  density and is not asked: it needs the network of nuclear reaction rates, which are measured cross sections that are
  not on this machine.

**Theory-laden.** See `theory_laden` in [eval.yaml](eval.yaml).

**Order of events, for the record.** The status quo's module ([nucleosynthesis.py](../../../theories/status-quo/modules/nucleosynthesis.py))
states an uncertainty of its own, which enters the score, so it matters when its choices were made. The fusion rate is set
to one tenth of the unitarity bound with the range from one hundredth to the bound propagated to the uncertainty; those
three numbers were in the first run of the module and have not been changed since. That first run was a prototype outside
the repository at 20:28 PST on 2026-12-15 and gave 0.2436, one minute before the reviewer asked for the target to be
changed from Aver et al. (0.2449) to the combination (0.2486). The author therefore knew the module's number when the
target was changed; the change moved the target away from the module's answer, not towards it. The module and the new
target were committed together (d292440) before the module was run through the harness.

**Scores (2026-12-15, own run without the board).** Distances are in standard deviations of the measurement alone.

| answer | value | verdict on the scored combination (0.2486 ± 0.0039) | Aver et al. | Peimbert et al. | Izotov et al. |
|---|---|---|---|---|---|
| status-quo (its own integration; stated uncertainty ± 0.0064) | 0.2436 | PASS, −1.3 σ (−0.7 σ with its stated uncertainty), flagged approximate | −0.3 | −0.3 | −5.2 |
| for comparison, not a row: the professional codes as printed in the source | 0.2467, 0.2471 | −0.5 σ, −0.4 σ | +0.5 | +0.7 | −3.8 |
| strained-spacetime (its own early elastic energy, 1.18 families; the status quo's integration borrowed) | 0.2582 | PASS by the 3 σ rule at +2.5 σ (+1.3 σ with the stated uncertainty), flagged approximate, implied, borrowed | +3.3 | +4.7 | +1.4 |
| milne, rh-ct, dirac-milne | out of scope | declined with the reason given below | | | |
| every other row | not answered | | | | |

What the status quo's number is and is not. It is an integration done in this repository: the Friedmann expansion, the
exact thermodynamics of the electron-positron pairs, six Born-level weak rates normalized to the neutron lifetime (they
satisfy detailed balance to 10⁻⁶ and reduce to free decay when cold: [tests](../tests/test_nucleosynthesis.py)), deuterium
at its equilibrium abundance, and D + D fusion at one tenth of the unitarity bound. It responds to the inputs as the
professional codes do (0.73 per cent per per cent of neutron lifetime, +0.0125 for a fourth neutrino family, 0.03 per
cent per per cent of baryon density). It is 1.3 per cent below the professional answer, inside its stated 2.6 per cent,
and most of that 2.6 per cent is the fusion rate, which is bracketed over two decades because no measured cross section
is on this machine. The cell is therefore flagged approximate and is not a firm unqualified pass. A nuclear reaction
network with measured rates would remove the flag; it is the largest thing missing here.

**Registered before the run: strained-spacetime.** The row [strained-spacetime](../../../theories/strained-spacetime/)
(built in this repository from Tartaglia and Radicella's elastic space-time) gains on the distance ladder through an early
radiation-like elastic energy worth about 1.2 extra neutrino families, and already fails cosmology/planck2018-radiation-density
for it. The same energy speeds up the expansion in the first minutes. Expected, written before its helium module was run:
the sign is more helium; the size is the status quo's response to one more family (+0.0125) times 1.18, about +0.015, so
about 0.258 against the status quo's 0.2436; that is about 2.5 σ above the target of 0.2486 ± 0.0039, inside the 3 σ
rule: a tension, not a failure. Helium is too coarsely measured to reject one extra family. Two things to read with
the cell: the module it borrows sits 1.3 per cent below the professional codes, so a professional calculation of this
row would land near 0.262 (3.4 σ); and of the three analyses the highest (Izotov et al., 0.2551) would favour this row
over the status quo. **Result of the run (after commit c1aab30):** 0.2582, +2.5 σ, as registered. The verdict word is PASS
because the rule is 3 σ; the row's closeness is 77 per cent against the status quo's 94. The same row fails the CMB's
count of radiation at 7.3 σ, so this cell does not rescue it; it shows that helium alone cannot exclude one extra family.

**Rows that decline, with the reason.** Three kinds of row could answer, and the eval was written to receive them:

- The coasting universes (`milne`, `dirac-milne`, `rh-ct`). The paper behind `dirac-milne` (arXiv:1110.3054, Sec. 4.1
  and Eq. 11, PDF page 5) computes helium in a linearly expanding universe and states that the observed abundance
  requires 8.8 × 10⁻⁹ ≤ η ≤ 9.6 × 10⁻⁹ baryons per photon, about 15 times the density handed out here; the row's manifest
  already declares that η as fitted to helium. So helium is an input of that theory, not a prediction, and at the
  density of this eval the paper prints no number (its Fig. 4 is a figure and was not read by eye). The status quo's
  module cannot stand in: in a universe 10⁸ times older at 1 MeV the slow reactions it leaves out (D + p → ³He + γ, and
  the steady conversion of protons to neutrons) decide the answer. The honest cell for these rows today is out of scope,
  with that reason.
- Rows with another early expansion rate or another number of light species (scalar-tensor gravity, early dark energy,
  extra radiation). The module takes the number of families as an input and would take another expansion law with one
  function changed; none of those rows has been given an answer by this helper.
- Cosmologies with no hot dense phase (`tired-light`, `lerner-static-euclidean`): no primordial helium, unless the row
  states a source.
