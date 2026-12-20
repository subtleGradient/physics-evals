# quantum-hydrodynamics

> **Turn 5.** `theories/status-quo` is retired. This row no longer borrows from it: the modules it answered with are
> copied into its own `modules/` and `observables.d/` (trimmed to the answers this row gives where a module served
> several rows), its fit scripts into `derivations/`, and the row is charged for them. `observables.d/out_of_scope.yaml`
> is now kept by hand. What follows, written when the row was a generated part of the status quo, is kept as history;
> the current scope and tags are in `theory.yaml` and [docs/BLESSED.md](../../docs/BLESSED.md).


The quantum theory of a dilute superfluid on its own: the Gross-Pitaevskii equation for a Bose-Einstein
condensate and Bogoliubov's theory of its small oscillations. It is one part of the status quo, in the
same sense as `thermodynamics` or `general-relativity`: its one answer is computed by a module of
`theories/status-quo` (`modules/quantumfluids.py`), borrowed unchanged and shown on the board as such.

## What is claimed

- The condensate is one complex field ψ = √n e^{iθ}; the fluid velocity is (ħ/m)∇θ.
- So the flow is irrotational except at lines where ψ vanishes, the circulation round such a line is a
  whole multiple of h/m, and the core of a vortex has the size of the healing length ħ/√(2mμ).
- Small disturbances are phonons with Bogoliubov's dispersion relation.

Consumed: one measured constant, ħ, and one number quoted from the literature (next section).

## The one answer: matter/bec-vortex-dipole

For vortices far apart compared with their cores the field theory reduces to equations of motion for
points: each vortex drifts round the centre of the trapped cloud at Ω(r) = Ω₀/(1 − r²/R²), and is carried
by the flow of the others. The drift formula (Fetter and Svidzinsky 2001) and the equations of motion are
**quoted**, not derived in this repository. From them the module derives where two opposite vortices rest
and how fast they oscillate about it; `derivations/vortex_dipole_check.py` confirms the two closed forms
against a numerical linearization of the equations of motion (differences below 10⁻¹⁰).

Last run (2026-12-15, with probes): **PASS, χ²/dof 4.23 for 2 numbers (p = 0.014)**.

| output | this theory | measured | pull |
|---|---|---|---|
| rest separation / radius | 0.4353 | 0.432 ± 0.017 | +0.2σ |
| oscillation / precession frequency | 1.521 | 1.66 ± 0.05 | −2.9σ (the eval scores this output in the logarithm; −2.8σ linearly) |

What is honest to say about this result:

- **It is not an independent test.** The model is the one in the paper that reports the data (Middelkamp
  et al. 2011), and the paper prints the same two numbers (0.436 and 1.52). The pass on the separation is
  the authors' own comparison, reproduced.
- **It contains a number from that paper.** The strength of the interaction between the two vortices is
  multiplied by b/2 with b = 1.35, where a uniform fluid has b = 2. The authors attribute 1.35 to a
  numerical study of the Gross-Pitaevskii equation for such clouds (their Ref. 18, not on this machine).
  It was not fitted in this repository and is declared as a parameter with the status word `postulated`
  and a note saying where it comes from. With b = 2 the theory gives 0.525 and 1.57 and **fails** (the
  separation is 5.4σ off). The first-principles answer of Gross-Pitaevskii theory would be a numerical
  solution of the field equation in the trap, which is not done here.
- **The frequency misses by nearly three standard deviations.** The authors ascribe this to the large
  amplitude of the observed motion; the theory computes the small-amplitude frequency. No allowance was
  added for it on either side.
- The quantum of circulation h/m cancels from both answers. ħ enters through the vortex core only, inside
  a logarithm. The eval does not measure h/m.

## What it does not answer

Every other observable on the board is out of scope and is declared so with a reason
(`observables.d/out_of_scope.yaml`, generated like the other parts' by
`derivations/sync_from_status_quo.py`; see [docs/BLESSED.md](../../docs/BLESSED.md) (formerly docs/PARTS.md)).

The same theory says that a flow which passes the speed of sound emits phonon pairs spontaneously with a
thermal spectrum at T = ħκ/(2πk_B), κ being the flow's analogue of surface gravity (Unruh 1981). No
observable is declared for it: an eval needs a measured temperature next to a measured κ in numbers, and
the two papers on this machine print one or the other only in figures (see
evals/matter/bec-vortex-dipole/README.md, last section).
