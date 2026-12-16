# Observables of the cross pack

Same columns as [../OBSERVABLES.md](../OBSERVABLES.md).

| observable | inputs (main) | outputs | evals |
|---|---|---|---|
| `star.white_dwarf_radius` | `mass_msun` (G M over the nominal G M_sun), `nucleons_per_electron` (2 for helium, carbon, oxygen), `effective_temperature_k` (for a theory that computes the thermal correction) | `radius_rsun` (photospheric radius in nominal solar radii, 6.957e8 m) | cross/white-dwarf-mass-radius (slot; no data yet) |

Conventions:

- Solar units are the IAU 2015 nominal ones. A mass in solar masses is a ratio of gravitational parameters,
  which is what an orbit measures; a theory that needs kilograms divides the nominal G M_sun by its G.
- The composition is given, not asked: the question is the structure of the star, not its history.
