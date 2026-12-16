"""The Lande g-factor of a level of a many-electron atom in a weak magnetic field.

Chain.

1.  The magnetic moment of the electrons is  mu = -mu_B (L + g_s S),  mu_B = e hbar / 2m.  The orbital
    part is the classical e/2m; g_s = 2 comes from the Dirac equation and the quantized electromagnetic
    field raises it to 2 (1 + alpha / 2 pi + ...) (Schwinger's term; only this first term is used here,
    the next is 2e-6).

2.  A weak field B along z adds  -mu_z B.  Within a level of total angular momentum J any vector
    operator is proportional to J (projection theorem), so  <mu_z> = -g mu_B M  with

        g J(J+1) = <L.J> + g_s <S.J>.

    LS designation (L, S, J):  L.J = [J(J+1) + L(L+1) - S(S+1)] / 2,  S.J = [J(J+1) + S(S+1) - L(L+1)] / 2,

        g = 1 + (g_s - 1) [J(J+1) + S(S+1) - L(L+1)] / (2 J(J+1)).

    J1K designation (core level J1 with its own g_1 from the formula above, outer electron l, K = J1 + l,
    then J = K + s):  the same projection twice,

        g_K = { g_1 [K(K+1) + J1(J1+1) - l(l+1)] + [K(K+1) + l(l+1) - J1(J1+1)] } / (2 K(K+1)),
        g   = { g_K [J(J+1) + K(K+1) - 3/4] + g_s [J(J+1) + 3/4 - K(K+1)] } / (2 J(J+1)).

3.  Mixing of singlet and triplet in a configuration (s)(nl), l >= 1.  With the spin-orbit interaction
    zeta l.s of the outer electron and one exchange integral, the three triplet levels and the singlet are

        E(3L, J=l+1) = A + l zeta / 2,          E(3L, J=l-1) = A - (l+1) zeta / 2,
        J = l:  the eigenvalues of  [[a, w], [w, b]],  a = A - zeta / 2,  w = (zeta / 2) sqrt(l(l+1)),

    b being the singlet's energy before mixing.  From the measured energies:  zeta from the outer two
    triplet levels, A from the upper one, b from the trace (a + b = sum of the two measured J = l
    energies).  The level named after the triplet then contains the share

        x = (1 - |b - a| / sqrt((b - a)^2 + 4 w^2)) / 2

    of the singlet and the level named after the singlet the same share of the triplet, and g, being
    diagonal in S, is the weighted mean of the two pure values.

Uncertainty returned.  Step 3 has three parameters and four measured energies.  The mixing can also be
read from the measured distance D of the two J = l levels, x' = (1 - sqrt(D^2 - 4 w^2) / D) / 2 (one half
where D < 2|w|, which the model cannot produce).  |x - x'| times the difference of the two pure g values is
returned as the uncertainty of a mixed level: it is the inconsistency of the one-configuration model
with the energies it was given.  For unmixed levels nothing is returned.  Not computed and not covered:
relativistic and diamagnetic corrections to g, and mixing with other configurations (which is large
for the 5d9 6s2 6p levels).
"""
import math

from pe_theory import Abstain, observable

ELECTRON_SPIN = 0.5


def spin_g(ctx):
    return 2.0 * (1.0 + ctx.constants["alpha"] / (2.0 * math.pi))


def lande(orbital, spin, total, g_s):
    """g of a level of definite L, S, J."""
    if total <= 0.0:
        raise Abstain("a level with J = 0 does not split")
    jj, ll, ss = total * (total + 1.0), orbital * (orbital + 1.0), spin * (spin + 1.0)
    return 1.0 + (g_s - 1.0) * (jj + ss - ll) / (2.0 * jj)


def projected(g_first, first, g_second, second, total):
    """g of J = J_a + J_b from the g values of the two parts."""
    if total <= 0.0:
        raise Abstain("a level with J = 0 does not split")
    jj, aa, bb = total * (total + 1.0), first * (first + 1.0), second * (second + 1.0)
    return (g_first * (jj + aa - bb) + g_second * (jj + bb - aa)) / (2.0 * jj)


def singlet_triplet_share(l, triplet, singlet):
    """(x, x'): share of the other multiplicity in a J = l level of (s)(nl), two ways (see the module text)."""
    zeta = 2.0 * (triplet[2] - triplet[0]) / (2.0 * l + 1.0)
    centre = triplet[2] - l * zeta / 2.0
    a = centre - zeta / 2.0
    b = triplet[1] + singlet - a
    w = 0.5 * zeta * math.sqrt(l * (l + 1.0))
    share = 0.5 * (1.0 - abs(b - a) / math.hypot(b - a, 2.0 * w))
    distance = abs(singlet - triplet[1])
    other = 0.5 * (1.0 - math.sqrt(distance ** 2 - 4.0 * w ** 2) / distance) if distance > 2.0 * abs(w) else 0.5
    return share, other


@observable("atom.lande_g")
def lande_g(inputs, ctx):
    g_s = spin_g(ctx)
    total = inputs["j"]
    if inputs["coupling"] == "J1K":
        core_spin = (inputs["core_multiplicity"] - 1.0) / 2.0
        g_core = lande(inputs["core_l"], core_spin, inputs["core_j"], g_s)
        g_k = projected(g_core, inputs["core_j"], 1.0, inputs["l"], inputs["k"])
        return {"g_factor": projected(g_k, inputs["k"], g_s, ELECTRON_SPIN, total)}
    if inputs["coupling"] != "LS":
        raise Abstain(f"out of scope: no formula here for the designation {inputs['coupling']}")
    l = inputs["l"]
    spin = (inputs["multiplicity"] - 1.0) / 2.0
    own = lande(l, spin, total, g_s)
    if l < 1.0 or round(total) != round(l):
        return {"g_factor": own}
    other = lande(l, 1.0 - spin, total, g_s)
    share, share_alternative = singlet_triplet_share(l, inputs["triplet_energies_ev"], inputs["singlet_energy_ev"])
    g = (1.0 - share) * own + share * other
    return {"g_factor": g}, {"sigma": {"g_factor": abs(share - share_alternative) * abs(own - other)}}
