# wien-radiation-law

Wien's law as the whole truth about black-body radiation: a gas of independent light quanta with
Boltzmann's statistics. It is the law that Planck defended until October 1900 and the law in whose domain
Einstein found the light quantum in 1905.

**What it computes.** From the measured Stefan-Boltzmann constant and displacement constant, Boltzmann's
constant, hence the number of molecules in a mol and the elementary charge
(`thermal/radiation-constants-to-electron-charge`). The integral of its spectrum is 6 where Planck's is
π⁴/15 = 6.494, and its peak is at 5 where Planck's is at 4.9651, so the same two measurements give a
charge 10.5 % larger.

**What is borrowed.** Nothing.

**What fails.** That eval: about 5.3 × 10⁻¹⁰ electrostatic units against Millikan's 4.774 × 10⁻¹⁰.

**What is not fair to it.** The chain from Wien's two constants to the charge of the electron was not
drawn by Wien or by Planck in 1899; the identification of the constants with R/N is Einstein's (1905).
The historical refutation of Wien's law was direct (the long-wave measurements of Rubens and Kurlbaum),
and those data are not on this machine; the row is scored on a consequence instead. The verdict depends on
the error of the Stefan-Boltzmann constant of 1912 (see the eval's README).
