# lib-iapws: the steam tables as a Python package

**What the code is.** The Python package [iapws](https://pypi.org/project/iapws/) 1.5.5: the formulations
of the International Association for the Properties of Water and Steam. IAPWS95 is the reference
formulation (Wagner and Pruss 2002), one Helmholtz free energy fitted to the measured properties of water;
the package also has the industrial formulation IF97, ice, heavy water and seawater.

**Who uses it.** Power-plant and process engineers, for whom "the steam tables" are the IAPWS formulations.

**What it is asked.** The two water questions of the matter pack with temperature and pressure only
(modules/water.py): IAPWS95(T, P).w for the speed of sound and IAPWS95._dPdT_sat(T), the library's
auxiliary saturation equation, for the slope of the saturation line. The evals' other inputs are not used.
This row answers for water whatever state is described and abstains outside the formulation's range.

**Last run (no probes, 2026-12-15).** matter/water-sound-speed: PASS, chi2/dof 0.00003.
matter/water-clausius-clapeyron: PASS, chi2/dof 0.90.

**What the row shows, and what it does not.** The evals' targets are the NIST WebBook table, which is
computed from this very formulation: both cells are identities, declared with status 'lookup', on evals that
are uncounted for that reason. The row and lib-coolprop agree with each other to nine figures on the speed
of sound (one formula, two implementations) and to one part in ten thousand on the saturation slope (this
package uses the auxiliary saturation equation, CoolProp the full equal-Gibbs-energy condition).

**A cell that is not an identity (connected 20:49, 2026-12-15).** thermal/hist-latent-heat-steam (Regnault's
measurements at 373.0 K; target 3627.8 +- 10.1 Pa/K): the package answers 3603.2 Pa/K from the temperature
alone: PASS at 2.4 sigma, closeness 87%. See lib-coolprop's README for the reading.

**What it cannot do.** Anything but water.

**What it costs.** libraries: [iapws, scipy.constants]: the package imports scipy.constants (for the
Boltzmann constant in its ammonia module), which the sandbox hides, so the row declares and pays for both.

**Who is favoured.** Nobody.
