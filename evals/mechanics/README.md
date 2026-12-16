# evals/mechanics — mechanics and gravitation before 1800

Three evals on numbers printed in Newton's *Principia* (third edition, 1726, in Motte's translation;
Project Gutenberg ebook 76404, in the owner's uploads), and one, added by another helper, on Cavendish's
weighing of the Earth (1798). They are the oldest measurements on the board, and the three from the *Principia*
are here for two reasons: the board should be able to rank the rivals of 1687 as well as those of today, and
each eval asks something the modern packs do not.

| eval | observable | what is scored | cases | counted |
|---|---|---|---|---|
| [principia-third-law](principia-third-law/README.md) | `orbit.distance_from_period` | distances of Jupiter's and Saturn's moons and of the planets from their periods, as measured by Borelli, Townly, Cassini, Pound, Kepler and Boulliau | 8 cases, 31 distances (+2 off-grid) | yes |
| [moon-test](moon-test/README.md) | `gravity.surface_fall_from_orbit` | the fall of a stone in one second at Paris, from the Moon's distance and period | 1 (+2) | yes |
| [sound-speed-air](sound-speed-air/README.md) | `gas.sound_speed` | the speed of sound in air from its pressure and density | 1 (+2) | yes |
| [cavendish-earth-density-1798](cavendish-earth-density-1798/README.md) | `gravity.body_mean_density` | the mean density of the Earth from Cavendish's torsion balance (1798), asked without the constant of gravitation: every row that takes G from experiment is out of scope (added by pk-tabletop; data in [data/tabletop-originals/](../../data/tabletop-originals/PROVENANCE.md)) | 1 (+1) | yes |

The observables and their fields are in [OBSERVABLES.md](OBSERVABLES.md). The typed numbers, with the line of the
source for each, are in [data/principia/](../../data/principia/PROVENANCE.md).

## What the three evals from the Principia can and cannot show

- The book prints no errors. Every error model here is ours, was written into the eval before any theory was run,
  and is derived from numbers in the same pages (the disagreement between observers; the spread of the quoted
  lunar distances; the rounding of the density ratios). Every verdict is therefore a band in chi-squared.
- Newton selected these data and printed his own answers beside them; two of the three evals name him under
  `selected_for`, and the third names his theory of sound, whose failure was known. A pass by `newton` here is a
  check of the row against the book. What the pack adds to the board is the ranking of the rivals: the
  Cartesian vortex, an attraction with the wrong exponent, and isothermal sound.
- Two of the three evals have one number each. They are counted because each is a measurement with an error
  stated in advance and each separates theories by a wide margin; they carry little weight in any average and
  should not be read as more.
- `sound-speed-air` is filed here because it is a result of the *Principia*; its sector is `thermal`
  (the missing factor is the ratio of heat capacities).

## Not built, and why

- Pendulum lengths against latitude (Book III, Prop. XX: Richer at Cayenne, des Hayes at Goree and in the
  Antilles, Couplet, Feuillee). The numbers are in the book, but the observers disagree by as much as the effect
  (1 1/4 to 2 2/3 lines at the equator against Paris), and the rival predictions (Newton's homogeneous Earth,
  Huygens' central attraction) differ by less than that scatter. It would rank nothing.
- Galileo's *Two New Sciences* (in the uploads): the law of fall is stated with prose descriptions of the
  inclined-plane experiment and no table of measured times.
