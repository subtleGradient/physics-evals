# koide

Koide's relation between the masses of the charged leptons.

## What is claimed

    Q = (m_e + m_mu + m_tau) / (sqrt(m_e) + sqrt(m_mu) + sqrt(m_tau))^2 = 2/3

for the pole masses. That is all. It is an **unexplained empirical relation**: Koide arrived at it in
1981-83 from a composite model of leptons that has not survived, and no accepted theory derives it.
It is taken here as a postulate and declared as one (`status: postulated`), with a charge of 12 bits
for having been found by looking at the masses.

## What is computed here

Given the electron and muon masses, the relation is a quadratic equation for sqrt(m_tau)
(`modules/leptons.py`). The larger root gives

    m_tau = 1776.97 MeV          (measured, PDG 2025: 1776.93 +- 0.09 MeV; 0.4 standard deviations).

The theory reads no measured constant and no parameter; the two masses are inputs of the eval
`particle/tau-mass`, and the answer moves with them (1 part in 1000 of the muon mass moves it by
about 1 part in 1000).

## What is honest to claim

- The agreement, four parts in 1e5 with an error of five parts in 1e5, is real and is not
  explained.
- **The history is the fair argument for the row.** In 1982 the PDG value of the tau mass was
  1784.2 +- 3.2 MeV and the relation gave 1776.97 MeV: a miss by two standard deviations. The
  measurements of the 1990s (BES) moved the value down to the relation, and today's 1776.93 +- 0.09
  agrees with it to 0.4 standard deviations. A two-sigma miss that became a hit as the error shrank
  by a factor of thirty-five is a prediction in the usual sense. (Recalled from memory and marked so;
  no source on this machine.)
- It is one relation and one number. The relation holds for pole masses and fails for running
  masses at a high scale, where a fundamental relation would be expected to hold. Its analogues
  for quarks and neutrinos do not work without further choices. Numerology of this quality can
  occur by chance; how often depends on how many simple forms one allows oneself to try, which is
  what the declared charge stands for.
- The eval it passes was added because it passes it (see the eval's README).

## Out of scope

Everything else: the relation says nothing about any other observable on the board.

## References

Cited from memory; none is on this machine.

- Y. Koide, Lett. Nuovo Cimento 34, 201 (1982); Phys. Lett. B 120, 161 (1983); Phys. Rev. D 28, 252 (1983).

## Changelog

- 0.2 (2026-12-15): `invokes` (empty: the relation invokes nothing unobserved) and `stances` added.
