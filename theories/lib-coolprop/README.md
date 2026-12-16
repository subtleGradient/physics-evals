# lib-coolprop: CoolProp's water

**What the code is.** [CoolProp](http://www.coolprop.org) 8.1.0 (Bell, Wronski, Quoilin and Lemort 2014):
an open-source C++ library of thermophysical properties of 120-odd fluids, each a reference equation of
state fitted to measurements. Its 'Water' is the IAPWS-95 formulation of Wagner and Pruss.

**Who uses it.** Refrigeration, heat-pump and power-cycle engineers; it is the free counterpart of NIST
REFPROP and is called from Python, MATLAB, Excel and Modelica.

**What it is asked.** The two water questions of the matter pack, with the temperature and the pressure
of each case and nothing else (modules/water.py): the speed of sound, and the slope of the saturation line.
The evals give density, heat capacities, expansion coefficient, latent heat and volume change so that a
theory can compute the answer from thermodynamics; the library does not use them, it has its own water.
The questions do not name the fluid: this row answers for water whatever is described, and abstains where
the state is outside the formulation's range (some of the made-up off-grid states).

**Last run (no probes, 2026-12-15).** matter/water-sound-speed: PASS, chi2/dof 0.00003 (30 cases; agreement
to the rounding of the table). matter/water-clausius-clapeyron: PASS, chi2/dof 0.92 (37 cases).

**What the row shows, and what it does not.** The targets of both evals are the NIST WebBook table, which
is computed from the same IAPWS-95 function. The cells are identities: two implementations of one fitted
formula agree. They are declared with status 'lookup', both evals are uncounted for this very reason, and
nothing here tests thermodynamics or water. What the row does show is the status quo of engineering: a
fitted equation of state with some fifty coefficients per fluid answers the question to five figures,
and answers it only for the fluids it was fitted to.

**A cell that is not an identity (connected 20:49, 2026-12-15).** thermal/hist-latent-heat-steam asks the same
observable of water at 373.0 K with Regnault's nineteenth-century calorimetry as inputs and the measured
slope of the vapour-pressure curve as target (3627.8 +- 10.1 Pa/K). The library, given the temperature alone,
answers 3603.3 Pa/K: PASS at 2.4 sigma, closeness 87%, where the status quo's Clausius-Clapeyron relation
with the eval's inputs is at 1.4 sigma. The modern formulation and the old measurement differ by 0.7 per
cent here, about what the eval's rounded temperature (373.0 for 100 C) accounts for.

**What it cannot do.** Anything but fluid properties. It would answer a measured pipe-friction, heat-transfer
or cycle-efficiency eval together with lib-fluids; none exists yet (docs/ENGINEERING_CODES.md).

**What it costs.** libraries: [coolprop]: the compiled library and its fluid tables, charged whole as
opaque files: 87.1 million bits of description length.

**Who is favoured.** Nobody: the same content as the table the evals are built from.
