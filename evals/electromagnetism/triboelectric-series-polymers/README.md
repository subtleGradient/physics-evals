# electromagnetism/triboelectric-series-polymers

**Asked.** Press a named insulator onto liquid mercury, lift it off, repeat until the charge is steady. How much
charge per area is on it, and of which sign?

**Why.** Charging by contact is the oldest electrical experiment and the everyday one (a shoe on a carpet, a
balloon on hair). Materials can be put in an order, the triboelectric series, such that each charges positive
against those after it. The order is empirical. Whether any theory predicts the order, or even the sign, from
what the materials are is a fair question to put to a board of theories of everything.

**Data.** H. Zou et al., Nat. Commun. 10, 1427 (2019): 50 materials (polymers, rubbers, leathers, wood, paper)
against mercury in dry nitrogen at 20 °C, three samples each; the publisher's source-data spreadsheet,
extracted by script (`data/triboelectric-zou/`). Values run from −148 µC/m² (a fluoroelastomer) to +3 µC/m² (a
nitrile rubber); 47 of the 49 used are negative. PDMS is left out (it sticks to the mercury).

**Error model (stated before any theory was run).** The printed standard deviation of three samples, and 10 % of
the value in quadrature for everything the paper does not measure (another laboratory, another supplier).
Verdict by chi-squared band. Three in ten materials are held out by hash.

**Who answers.** Nobody, as far as we know. The status quo declines with a stated reason: it has no calculation
from the name of a commercial polymer to a charge density. No historical rival is offered either, because we
know of no theory that printed numbers for these materials.

**Weaknesses.** The inputs are labels. A theory that answered would need a model of each material, and the
materials are commercial sheets of unstated composition; an honest answer may be impossible in principle for
some of them. A regression on chemical groups would be a fit and has to be declared as one.
