# quantum/double-slit-electrons

**What is asked.** Electrons go one at a time through two slits of given width and separation. The pattern with one slit closed has a full width at half maximum W. How many fringe spacings of the two-slit pattern fit in W?

**Data.** R. Bach, D. Pope, S.-H. Liou and H. Batelaan, arXiv:1210.6243: 600 eV electrons, two slits 50 nm wide and 280 nm apart, and a movable mask that closes either slit. The paper is Feynman's thought experiment carried out, and it prints no fringe spacing, no angle and no scale for its detector. The target is therefore a ratio of two lengths read off the bitmaps of its Fig. 2 (all panels on one scale) by `data/quantum-lab/digitise_bach_fig2.py`: fringe spacing 21.4 pixels in panel P12, one-slit width 85 pixels in panels P1 and P2, ratio 3.97.

**Error model (written before any theory was run).** The images are false-colour and saturated in the middle. The fringe spacing does not care (21.0 to 21.6 pixels however it is read); the width does (77 to 92 pixels over reasonable choices of rows and colour channel). The ratio gets an error of 0.5 from that spread. It is ours; the eval is **not counted**.

**What the status quo scores, and why.** Adding amplitudes gives 0.886 d/a = 4.96 for the nominal geometry, two standard deviations above the reading (TENSION on a one-case band). Either the reading of the width is low by a fifth, or the slits transmit over more than their nominal 50 nm (the reading corresponds to 62 nm). We do not know which, and the eval as built cannot tell. What is not in doubt in the figure is that there are fringes with both slits open and none with one.

**Who is favoured by its existing.** Any theory in which matter propagates as a wave of amplitudes. The row `classical-particle` says the two-slit pattern is the sum of the two one-slit patterns, no fringes, and answers 0. The row `hydrodynamic-pilot-wave` declines: the droplet experiments it is built on found no fringe law to compute from.

**Weaknesses.** One case, read off a figure, against a nominal slit width. The electron's wavelength cancels in the ratio, so de Broglie's relation itself is not tested here; it is tested, also from a figure, in `quantum/molecule-diffraction`. A table of fringe positions in angle from the authors would make this a counted eval.
