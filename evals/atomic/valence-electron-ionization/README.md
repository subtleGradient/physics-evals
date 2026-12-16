# atomic/valence-electron-ionization

**What is asked.** The ionization energy of six atoms and ions with one electron outside closed subshells:
Li I, Be II, B III, C IV (2s outside 1s2) and B I, C II (2p outside 1s2 2s2).

**Why this eval.** [sodium-term-values](../sodium-term-values/README.md) asks one atom about 46 levels; this asks
one level of six atoms. It uses the same observable and was written after the status quo's sodium calculation
existed, to see whether that calculation carries over to other nuclear charges and another core with nothing
changed (one line was added: a core of four electrons is allowed). The two 2p cases are there because the shell
picture is at its worst for them.

**Data.** Six rows of the NIST ASD table of ionization energies, H to C (ver. 5.12), vendored in the first
session under [data/nist-asd](../../../data/nist-asd/PROVENANCE.md) and not used by any eval until now (the older
evals use its hydrogen-like and helium-like rows). All six are flagged by the database as measured. Nothing was
typed. This table is not in the folder the eval's author was assigned (08); it is used because the question is
the sodium question asked of lighter atoms.

**Error model, stated before any theory was run.** The database's uncertainties, independent.

## Results (first run, 2026-12-16 UTC, with probes)

| row | verdict | closeness | what it is |
|---|---|---|---|
| status-quo | FAIL | 36.0 % | frozen-core Hartree-Fock, the module written for sodium; nothing fitted |
| bohr | FAIL | 13.1 % | complete screening, Ry (Z - N_core)^2 / n^2; flagged `implied` |
| rydberg-1890 | out of scope | | its constants were fitted for sodium |

| species | measured, eV | sigma | bohr | status-quo | status-quo minus measured |
|---|---|---|---|---|---|
| Li I | 5.39171 | 2.2e-08 | 3.401 | 5.3413 | -0.94 % |
| Be II | 18.21115 | 4.0e-05 | 13.605 | 18.1234 | -0.48 % |
| B III | 37.93059 | 7.0e-05 | 30.611 | 37.8138 | -0.31 % |
| C IV | 64.49352 | 1.9e-04 | 54.420 | 64.3463 | -0.23 % |
| B I | 8.29802 | 3.0e-06 | 3.401 | 7.5090 | -9.51 % |
| C II | 24.38314 | 1.2e-05 | 13.605 | 23.5361 | -3.47 % |

What the table shows.

- Along the lithium sequence the Hartree-Fock answer is low by 0.9 % at Z = 3 and by 0.2 % at Z = 6: the missing
  correlation energy is nearly constant in eV (0.05 to 0.15) while the binding grows as Z squared.
- For a 2p electron outside 1s2 2s2 it is low by 9.5 % (boron) and 3.5 % (C+). A single determinant with a
  closed 2s2 subshell is a poor description of a four-electron core whose 2s and 2p levels nearly coincide; the
  eval said so before the run (`theory_laden`), and the size of the miss was not known.
- Complete screening is low by 16 to 59 %.

**Weaknesses.** Six numbers. The references behind the measured values are codes that no file on this machine
resolves. The closeness of every row is low in absolute terms because the data are good to seven or eight
digits and no calculation here has more than three.
