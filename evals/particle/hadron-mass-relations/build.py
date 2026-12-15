"""Given the other members of a flavour multiplet, the mass of the remaining one.

Three cases: the Lambda from the rest of the spin-1/2 baryon octet, the Omega
from the rest of the spin-3/2 decuplet, the eta from the pion and the kaon.
Particles are described by quantum numbers (baryon number, spin, strangeness,
isospin); masses of charge states are averaged within an isospin multiplet.

The target's error is its own measurement error combined with the errors of the
input masses, carried through the first-order (linear in the masses, or in their
squares for mesons) relation.  That relation is used for nothing else here.
"""
import math

# Monte Carlo numbers of the charge states of each isospin multiplet.
NUCLEON, LAMBDA, SIGMA, XI = (2212, 2112), (3122,), (3222, 3212, 3112), (3322, 3312)
DELTA, SIGMA_STAR, XI_STAR, OMEGA = (2224,), (3224, 3214, 3114), (3324, 3314), (3334,)
PION, KAON, ETA = (211, 211, 111), (321, 311), (221,)      # pi+, pi-, pi0; K+ (or K-), K0

# id, particle, baryon number, spin, (strangeness, isospin) of the target, its states,
# known members: (name, strangeness, isospin, states), weights of the first-order relation for the error budget
CASES = [
    ("lambda-from-octet", "Lambda", 1, 0.5, (-1, 0.0), LAMBDA,
     [("N", 0, 0.5, NUCLEON), ("Sigma", -1, 1.0, SIGMA), ("Xi", -2, 0.5, XI)], (2 / 3, -1 / 3, 2 / 3), 1),
    ("omega-from-decuplet", "Omega-", 1, 1.5, (-3, 0.0), OMEGA,
     [("Delta", 0, 1.5, DELTA), ("Sigma(1385)", -1, 1.0, SIGMA_STAR), ("Xi(1530)", -2, 0.5, XI_STAR)], (-2 / 3, 1 / 3, 4 / 3), 1),
    ("eta-from-pion-and-kaon", "eta", 0, 0.0, (0, 0.0), ETA,
     [("pi", 0, 1.0, PION), ("K", 1, 0.5, KAON)], (-1 / 3, 4 / 3), 2),
]


def build(ctx):
    shared = ctx.pack_module()
    masses = shared.pdg_mass_table(ctx.data("pdg-2025/mass_width_2025.txt"))
    cases = []
    for name, particle, baryon, spin, (strangeness, isospin), states, known, weights, power in CASES:
        target, target_error = shared.isospin_average(masses, states)
        inputs = [shared.isospin_average(masses, member[3]) for member in known]
        # d(target^power) = sum w_i d(m_i^power)  ->  d target = sum w_i (m_i/target)^(power-1) d m_i
        from_inputs = math.sqrt(sum((weight * (mass / target) ** (power - 1) * error) ** 2
                                    for weight, (mass, error) in zip(weights, inputs)))
        cases.append({
            "id": name,
            "inputs": {
                "particle": particle, "baryon_number": baryon, "spin": spin,
                "strangeness": strangeness, "isospin": isospin,
                "known_strangeness": [member[1] for member in known],
                "known_isospin": [member[2] for member in known],
                "known_mass_mev": [mass for mass, _ in inputs],
            },
            "targets": {"mass_mev": target},
            "sigma": {"mass_mev": math.hypot(target_error, from_inputs)},
            "meta": {"known": [member[0] for member in known], "measurement_error_mev": target_error,
                     "error_from_inputs_mev": from_inputs},
        })
    return {"cases": cases}
