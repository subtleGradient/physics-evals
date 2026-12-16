# hydrodynamic-pilot-wave

The walking-droplet system taken as a theory of the electron. A millimetre droplet bouncing on a vibrated oil bath is pushed along by the waves it made on earlier bounces; Couder and Fort reported in 2006 that such "walkers" sent one at a time through slits build up diffraction and interference statistics. If that were how electrons work, quantum mechanics would have a classical, local, deterministic picture underneath it. This row asks what that picture predicts, and scores it on what the droplet experiments in the owner's upload actually found.

It is **not** the de Broglie–Bohm theory (row `pilot-wave`). There the guiding wave is the wave function, it lives in the configuration space of all particles, and it reproduces every quantum statistic by construction. Here the wave is a real wave in ordinary space, made by the particle.

## Postulates

- **H1.** A particle has a definite position at all times.
- **H2.** It moves deterministically, pushed by the local slope of a wave in a medium. The wave is the sum of what the particle excited along its past path (the "memory") and of reflections from boundaries.
- **H3.** The wave spreads through the medium at a finite speed.

## What the papers in the upload conclude

- **Andersen et al. 2014 (arXiv:1405.0466), a comment on Couder and Fort.** The 2006 double-slit result rests on 75 passages; a Gaussian fits the data as well as the interference pattern; the single-slit envelope shown was for other slit widths; the authors could not reproduce the result with their own set-up. They argue that a system in which the particle passes one slit cannot in general give the quantum result: with a long splitter plate between the slits the wave on the side not taken has no source and dies away, and the pattern becomes the sum of the two single-slit patterns.
- **Ellegaard and Levinsen 2020 (arXiv:2005.12335).** With a closed container and tight control of temperature, drop size and acceleration, "the situation is strictly causal with a sharp correlation and no sign of the randomness claimed by Couder and Fort". The angular distributions can be made to resemble single-slit diffraction for some parameters, and scanning the parameters gives "a zoo of radically different" distributions. An extra effect with two slits is traced to backscatter of the wave from the outlet of the slit the drop did not pass.
- **Richardson et al. 2014 (arXiv:1410.1373), a simulation.** A model without back-action after the slits gives patterns that resemble the quantum ones, with "evident differences": the fringe visibility is imperfect (their fit tops out at 0.87(4)), and fringes need a minimum of memory.
- **Frumkin et al. 2022 (arXiv:2205.10628).** Walkers show the "surreal" trajectories of Bohmian mechanics in an analogue of the Englert–Scully–Süssmann–Walther set-up: a statement about paths, not about statistics that differ from quantum mechanics.
- **Papatryfonos et al. 2022 (arXiv:2208.08940), a simulation.** Two walkers in coupled cavities give a CHSH value of 2.49 ± 0.04 in a *static* Bell test. The authors attribute the violation to wave-mediated coupling between the two stations and say that a test in which that communication is eliminated and the settings are changed dynamically remains to be done.

## What follows, and how the row is scored

| observable | answer | why |
|---|---|---|
| `bell.chsh` | the local bound (at most 2), by the model borrowed from `local-hidden-variables` | H1–H3 with the stations separated so that no wave passes: outcomes are functions of local settings and of what was carried from the source |
| `matterwave.two_slit_fringes` | declines | the experiments give no fringe law; the statistics depend on memory, drive and slit depth |
| `matterwave.grating_first_order_angle` | declines | the guiding wavelength is the bath's Faraday wavelength, not h/(m v) |

The Bell answer is our inference (`stated: false`): no paper in the upload prints a prediction for a loophole-free test, though Papatryfonos et al. name it as the test that matters. On `quantum/bell-chsh` the row lands where `local-hidden-variables` lands and fails wherever a violation was measured with space-like separation. That failure is the content of the row: a pilot wave that lives in ordinary space and travels at a finite speed cannot be the whole story for two particles.

The two interference cells are out of scope, and that is a finding too. For electrons and molecules the fringe positions follow from λ = h/(m v) to the accuracy anyone has measured; the droplet system, which inspired the idea, has not produced a law that could be put in its place.

## What is honest to claim

The analogy is real and instructive for single-particle orbits, tunnelling and path statistics in confined geometries. As a theory of the electron it has no derivation of h/(m v), no account of spin or of atoms, and it is local. Nothing here shows that *no* hydrodynamic theory can work; it shows that this one, as the experiments stand, fails the Bell tests and does not answer the interference questions.

## Stances and what it invokes

Local, deterministic, no signals faster than the wave. It invokes a medium that fills space and a drive that keeps the medium near its wave-forming threshold; neither has been observed for electrons.
