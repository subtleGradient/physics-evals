# Observable registry: particle pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Field names carry units.

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `collider.r_ratio` | `sqrt_s_gev[]` | `r_hadrons[]`: σ(e⁺e⁻ → hadrons)/(4πα(s)²/3s), radiatively corrected as in the PDG compilation | particle/r-ratio-continuum |
| `qcd.alpha_s_running` | `scale_gev[]` | `alpha_s[]`: MS-bar coupling at the scale, five flavours above the bottom mass | particle/alpha-s-running |
| `collider.total_cross_section` | `projectile` ("p", "pbar"), `target` ("p"), `sqrt_s_gev[]` | `sigma_tot_mb[]`: total hadronic cross section | particle/total-cross-section-pp |
