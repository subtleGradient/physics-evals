# Observable registry — nuclear pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md). Z and N are plain counts (integers);
energies in MeV, lengths in fm. "B" is the AME binding energy defined with atomic masses,
B(Z, N) = Z·M(¹H) + N·M(n) − M(atom).

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `nucleus.binding_energy` | `Z`, `N` | `binding_energy_mev` (total B, positive when bound) | nuclear/ame2020-binding-energies (A ≥ 17), nuclear/light-nuclei-binding (A ≤ 16) |
| `nucleus.charge_radius` | `Z`, `N` | `charge_radius_fm` (rms radius of the charge distribution) | nuclear/charge-radii |
| `nucleus.mirror_binding_difference` | `Z`, `N` of the neutron-rich partner (Z < N) | `mirror_difference_mev` = B(Z,N) − B(N,Z) | nuclear/mirror-energy-differences |
| `nucleus.separation_energies` | `Z`, `N` | `s_n_mev` = B(Z,N) − B(Z,N−1) or `s_p_mev` = B(Z,N) − B(Z−1,N); each case asks for one (see `ctx.outputs`) | nuclear/separation-energies |
| `nucleus.excitation_energy` | `Z`, `N`, `J` (spin), `parity` (+1/−1), `order` (1 = lowest state of that J^π, ground state included) | `excitation_energy_mev` | nuclear/excitation-energies |
| `nn.np_total_cross_section` | `t_lab_mev` (neutron kinetic energy, proton at rest) | `sigma_tot_mb` | nuclear/np-total-cross-section |
| `nucleus.shell_gaps` | `Z`, `N` | `gap_2n_mev` = 2B(Z,N) − B(Z,N−2) − B(Z,N+2), or `gap_2p_mev` = 2B(Z,N) − B(Z−2,N) − B(Z+2,N); each case asks for one | nuclear/shell-gaps |
| `nucleus.neutron_skin` | `Z`, `N` | `neutron_skin_fm` = R_n − R_p, rms radii of the point-neutron and point-proton distributions | nuclear/neutron-skin |
| `photon.spectrum_feature` | `feature` (single_escape, double_escape, compton_edge or annihilation), `photon_energy_kev` (the full-energy line the feature belongs to; absent for annihilation), `detector_Z` | `feature_energy_kev` (centroid of the peak, or midpoint of the fall of the edge, in the pulse-height spectrum) | nuclear/gamma-spectrum-features |
| `nucleus.gamma_line` | `Z`, `N` of the decaying (parent) nucleus, `rank` (1 = the most intense gamma ray of its ground-state decay, 2 = the next) | `gamma_energy_kev` | nuclear/gamma-lines |
| `nucleus.alpha_half_life` | `Z`, `N` of the decaying (parent) nucleus, `Q_alpha_MeV` (decay energy, atomic mass difference, ground state to ground state) | `log10_alpha_half_life_s` = log10 of the partial half-life for alpha decay in seconds | nuclear/alpha-decay-half-lives |
| `nucleus.magnetic_moment` | `Z`, `N`, `J` (ground-state spin, half-integer), `parity` (+1/−1) | `magnetic_moment_nm` (magnetic dipole moment with sign, nuclear magnetons) | nuclear/magnetic-moments-odd-a (shown, not counted) |
