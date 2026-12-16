# lorentz-electron-theory

The classical electron theory of light in matter: Lorentz's bound electrons, with Becquerel's formula for
the Faraday rotation as its consequence.

## Postulates

1. Matter contains electrons of charge e and mass m, each bound to a place of rest by an elastic force.
   Different kinds of binding give different resonance frequencies.
2. The electrons obey Newton's equation with the Lorentz force of the light's field and of any applied
   field. Maxwell's equations hold between them.
3. Ions are bound in the same way and are thousands of times heavier.

## What follows

The refractive index is a sum of resonance terms (the Sellmeier formula). In a magnetic field every
electronic resonance is split by the Larmor frequency, and the plane of polarization of light turns by
V·B per unit length with V = (e/2mc)·(−λ dn/dλ), the dispersion being that of the electronic resonances.
The derivation is in the docstrings of `modules/magnetooptics.py`.

| observable | answer |
|---|---|
| `magnetooptic.verdet_constant` | Becquerel's formula from the supplied dispersion formula |

## Known failures

`electromagnetism/faraday-rotation`: the measured rotation of SF57 flint glass is 0.80 of the classical
value at 632 nm and 0.63 at 1547 nm; of fused silica, 0.72 to 0.78. The missing factor is the
magneto-optic anomaly, the failure of real atoms to split as classical oscillators do (the anomalous
Zeeman effect), which needs spin and quantum mechanics.

## What is not claimed

The row answers one observable. The same theory gives 1 for the gyromagnetic ratio (the row
`classical-orbital-magnetism`) and Fresnel's coefficient for the drag of light (added to `ether-rigid`);
those are kept where they are and not repeated here.
