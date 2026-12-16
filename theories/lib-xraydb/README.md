# lib-xraydb: the X-ray table of the beamlines

**What the code is.** [XrayDB](https://xraypy.github.io/XrayDB/) 4.6.2 (Newville and others): reference
data for X-ray interactions with matter (absorption edges, emission lines, cross-sections, scattering
factors) as one SQLite file with a Python interface. Its emission lines are the compilation of Elam,
Ravel and Sieber (2002). Installed from PyPI with SQLAlchemy, which it needs; it also imports
scipy.constants, so the row declares and pays for that as well.

**Who uses it.** Synchrotron beamline scientists and X-ray fluorescence and absorption software (Larch and
many analysis scripts): it is the table one looks a line up in.

**What it is asked.** atomic/xray-k-lines: the energy of K-alpha-1 and the K-alpha doublet splitting for
72 elements. modules/lines.py looks up the two lines and returns one energy and one difference. A lookup
(status 'lookup'), in a different compilation from the eval's source (the direct wavelength measurements
of the NIST X-ray Transition Energies database).

**Last run (no probes, 2026-12-15).** FAIL strictly (chi2/dof 4700: the table rounds to 0.1 eV or worse
where the measurements are good to 0.01 eV; magnesium's splitting is 0.39 eV in the table against
0.251 +- 0.017 measured), closeness 88.6%. The best row that computes anything, the status quo's
Thomas-Fermi calculation, has 52%. It abstains on quantum/photon-attenuation (its cross-sections stop at
1 MeV; the eval runs to 100 MeV).

**What the row shows.** What an engineering table of measurements scores against better measurements of
the same lines: most of the bits, and a strict failure from its rounding. The gap between 88.6% and the
computing rows is the measure of how far the theories here are from replacing the table; the gap between
88.6% and 100% is the table's own age.

**What it cannot do.** Predict anything: every number in it was measured or interpolated.

**What it costs.** libraries: [xraydb, scipy.constants], charged whole (the SQLite file is opaque data).

**Who is favoured.** Nobody; a calibration of the board by something people use.
