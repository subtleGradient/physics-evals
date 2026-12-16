# quantum/molecule-diffraction

**What is asked.** Molecules of given mass and speed pass a grating of given period. At what angle is the first maximum beside the central one?

**Data.** T. Juffmann et al., arXiv:1402.1867: phthalocyanine PcH2 (514 u, 58 atoms) and its derivative F24PcH2 (1298 u, 114 atoms) through a 100 nm grating, each molecule located on the screen by fluorescence. The paper prints masses, the grating period and the distance to the screen (564 mm), and no positions of the orders. The targets are read off its Fig. 4c and 4d by `data/quantum-lab/digitise_juffmann_fig4.py`: first orders 26.2 and 10.9 micrometres from the centre. The speed, 150 m/s, is the centre of the band 160 to 140 m/s that the figure marks.

**Error model (written before any theory was run).** 1.0 micrometre for the reading, and 7.8 per cent for not knowing which speed within the band belongs to the maximum (the caption's band width 0.27 over √12). Both are ours; the eval is **not counted**.

**What the status quo scores, and why.** De Broglie's relation gives sin θ = h/(m v d): 29.2 and 11.6 micrometres on the screen. The readings are 10 and 6 per cent lower, within the error from the speed. The ratio of the two angles, which does not depend on the speed, is read as 2.40 and predicted as 2.53 (the mass ratio).

**Who is favoured by its existing.** Any theory with λ = h/p for composite bodies. The row `classical-particle` gives no side maximum and answers 0. The row `hydrodynamic-pilot-wave` declines: in the droplet system the guiding wavelength is a property of the bath, and nothing in the papers of the upload turns it into h/(m v).

**Weaknesses.** Two cases read off one figure; the speed known to 8 per cent and common to both. The polypeptide interferometer of Shayeghi et al. (arXiv:1910.14538, 1882 u, de Broglie wavelength 350 fm) is in the upload and is not used: its observable is a fringe visibility against pulse timing in a three-grating interferometer, whose prediction needs the molecule's optical polarisability and the beam divergence, and no table of it is printed.
