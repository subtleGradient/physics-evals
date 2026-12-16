# Observables of the cross pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md).

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `star.white_dwarf_radius` | `mass_msun` (G M over the nominal G M_sun), `nucleons_per_electron` (2 for helium, carbon, oxygen), `effective_temperature_k` (for a theory that computes the thermal correction) | `radius_rsun` (photospheric radius in nominal solar radii, 6.957e8 m) | cross/white-dwarf-mass-radius (slot; no data yet) |
| `matterwave.newton_constant` | `g_bulk_m3_kg_s2` (G as measured with macroscopic bodies), `probe_z`, `probe_n`, `probe_mass_u`, `pulse_separation_s`, `cloud_separation_m`, `source_mass_kg` | `g_read_m3_kg_s2` (the G that a light-pulse atom gradiometer obtains from its phase with the standard reduction) | cross/big-g-matter-wave |
| `cosmo.primordial_helium` | `baryon_density_kg_m3` (today), `cmb_temperature_k`, `neutron_lifetime_s`, `deuteron_binding_energy_mev`, `neutrino_families` | `helium_nucleon_fraction` (4 n_He / n_b before stellar processing) | cross/primordial-helium |

Conventions:

- Solar units are the IAU 2015 nominal ones. A mass in solar masses is a ratio of gravitational parameters,
  which is what an orbit measures; a theory that needs kilograms divides the nominal G M_sun by its G.
- The composition is given, not asked: the question is the structure of the star, not its history.
