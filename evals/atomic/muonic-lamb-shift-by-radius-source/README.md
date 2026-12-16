# atomic/muonic-lamb-shift-by-radius-source (a view, not counted)

**Question.** The question of [muonic-hydrogen-lamb-shift](../muonic-hydrogen-lamb-shift/README.md),
asked once for each electron-side radius printed in the owner's papers, and once for muonic
deuterium.

| case | input radius, fm | printed in | year |
|---|---|---|---|
| muH-from-codata-2006 | 0.8768(69) | Bernauer et al. (Mainz A1), p. 4, quoting CODATA 2006 | 2006 |
| muH-from-mainz-2010-scattering | 0.879(5)(4)(2)(4), total 0.0078 | Bernauer et al., p. 1 | 2010 |
| muH-from-codata-2010 | 0.8775(51) | Pohl et al. 2016, Eq. 2, p. 1 | 2010 |
| muH-from-hydrogen-spectroscopy-2010 | 0.8764(89) | Pohl et al. 2016, Eq. 6, p. 2 | 2010 |
| muH-from-prad-2019-scattering | 0.831(7)(12), total 0.0139 | PRad-II proposal, p. 5 | 2019 |
| muH-from-electronic-spectroscopy-2022 | 0.8529(43) | CODATA 2022, Table XVI, p. 22 (the counted case) | 2022 |
| muD-from-electronic-spectroscopy-2022 | 2.1326(17) (deuteron) | CODATA 2022, Table XVI, p. 22 | 2022 |

Targets: 202.3706(23) meV for muonic hydrogen and 202.8785(34) meV for muonic deuterium (CODATA
2022, Table XIV, items C1 and C3, p. 21).

**Why it is not counted.** Six cases share one measured target, and the inputs overlap (CODATA 2006
and 2010 adjust largely the same hydrogen data; "hydrogen spectroscopy 2010" is a subset of CODATA
2010; the Mainz result entered CODATA 2010). The deuteron radius of 2022 is tied to the proton radius
of 2022 by the isotope shift. The summed χ² of the eval therefore means nothing. Each case is read
alone.

**Error model, stated before any theory was run.** As in the counted eval: the measured error combined
with the printed uncertainty of the input radius times the slope 2 C r of CODATA's Table XV. Separate
printed error components are added in quadrature.

**What it shows.** Which electron-side radii agree with what the muon measures, under the published
formula. The papers themselves print the expected outcome: 4.0 σ for hydrogen spectroscopy alone and
about 7 σ for CODATA 2010 (Pohl et al. 2016, pp. 1 and 5), 2.8 σ for both 2022 cases (CODATA 2022,
p. 22). The eval makes those statements reproducible from the typed numbers; it discovers nothing.

**Known weaknesses.** Three radii are secondary printings. The three hydrogen measurements made
after 2016 are not printed with numbers in any paper on this machine, so they appear only inside the
2022 adjustment. The Mainz and PRad radii contradict each other by three of their own sigma, and the
eval cannot say which is right.
