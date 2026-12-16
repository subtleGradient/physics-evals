# eng-thermo-pr: the Peng-Robinson equation of state asked about water

**What it is.** The Peng-Robinson equation (1976) is the cubic equation of state inside most process
simulators: refineries, gas plants and pipelines are designed with it or its relatives. It needs three
numbers per substance (critical temperature, critical pressure, acentric factor) and an ideal-gas heat
capacity. Here it is evaluated by [thermo](https://github.com/CalebBell/thermo) 0.6.1 (MIT), an
open-source chemical-engineering library with its own database of those numbers.

**What this row is.** Not a theory, and a deliberate misuse: Peng-Robinson was made for hydrocarbon
vapour-liquid equilibria and is known to be poor for liquid densities, worst for polar liquids. The row
asks it about liquid water anyway, as a calibration: an engineering model outside the range it was built
for. The adapter calls the library's flash and reads the speed of sound; the slope of the vapour-pressure
curve is a central difference of the library's bubble-point pressure.

**Results** (run of 2026-12-16 UTC, no probes):

| eval | eng-thermo-pr | eng-iapws97 | eng-coolprop |
|---|---|---|---|
| matter/water-sound-speed | **FAIL**, closeness 76 % | PASS | PASS |
| matter/water-clausius-clapeyron | **FAIL**, closeness 57 % | PASS | PASS |

| | Peng-Robinson | the eval's table |
|---|---|---|
| sound in liquid water, 290 K | 3777 m/s | 1472.3 |
| sound in liquid water, 340 K | 3110 m/s | 1554.0 |
| liquid density, 290 K | 853 kg/m^3 | 998.8 |
| sound in steam, 380 K and 590 K | 479.2, 593.77 m/s | 477.1, 593.8 |
| slope of the vapour-pressure curve, 278 K | 50.9 Pa/K | 60.9 |
| the same, 328 K | 700.4 Pa/K | 755.9 |

**How to read them.** In steam the cubic equation is within half a per cent. In the liquid its speed of
sound is two to two and a half times too large and falls with temperature where water's rises: a
two-parameter attraction-repulsion model has no hydrogen bonds and no density maximum. Its vapour
pressure curve is 16 % too flat near the triple point and converges to the right one towards the
critical point, which is where its parameters were tied down. Every process engineer knows not to use
it for this; the row shows that the board ranks three professional descriptions of one substance
correctly (a reference formulation, its industrial approximation, a generic cubic), and that "used by
professional engineers" is a statement about a range of use.

**Reproduce.** `uv pip install --python .venv-eng/bin/python --only-binary :all: thermo`, then
`./pe run -t eng-thermo-pr -e 'matter/water*' --no-probes --no-board` (about 20 s).
