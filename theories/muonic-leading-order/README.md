# muonic-leading-order

The Lamb shift of a muonic atom, E(2P1/2) − E(2S1/2), from two terms computed here:

1. the one-loop vacuum polarization of the electron field (Uehling potential) in first order with
   non-relativistic 2S and 2P states of the reduced mass;
2. the first-order shift of the 2S level by a nucleus of rms charge radius r.

For muonic hydrogen this is 205.0074 meV − 5.1975 meV/fm² · r². Nothing is quoted and nothing is
fitted. The postulates are the Schrödinger equation with a Coulomb potential, the Uehling potential
(taken as known from QED; its expectation values are computed in `modules/lamb_shift.py`), and that
the muon sees the nuclear radius that electrons measure.

**Why the row exists.** The status quo's answer to the muonic evals is a lookup of a published formula.
This row is the part of that answer that this repository derives, and it shows what the lookup hides:
the terms left out (two-loop polarization, the muon's self-energy, recoil, relativistic corrections)
come to about 1 meV in 202, thirty times the error of `atomic/muonic-hydrogen-lamb-shift`. It is a
truncation of the status quo (`same_physics_as: status-quo`), not a rival, and it was built knowing
that it fails.

**Known failures.** Every hydrogen and deuterium case. No uncertainty is stated; a truncation error of
order α/π times the leading term (0.5 meV) would have been the a-priori guess and is half of what is
actually missing.

**Out of scope.** Everything else on the board.
