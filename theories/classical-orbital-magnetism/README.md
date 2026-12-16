# classical-orbital-magnetism (historical)

**Claimed.** The magnetism of iron is the magnetism of electrons circulating in its atoms. Moment and angular
momentum of such an orbit are in the ratio e/2m, so magnetizing a rod must make it turn (Einstein and de Haas)
and turning it must magnetize it (Barnett), each by a computable amount.

**Derived here.** One observable, `magnetism.rotation_field`: the field equivalent to rotation, 2(m/e)Ω, from
the orbit's ratio and Larmor's theorem (chain in `modules/magnetism.py`). It is Barnett's own eq. (9).

**Borrowed.** Nothing. Constants: e and the electron mass.

**Fails.** `electromagnetism/gyromagnetic-barnett-1915`: Barnett measured half of this. The effect exists and
has the predicted sign, which in 1915 was counted as a success of the electron theory; the factor of two was
not understood until spin.

**Out of scope.** Everything else on the board.
