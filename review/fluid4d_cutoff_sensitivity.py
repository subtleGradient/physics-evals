#!/usr/bin/env python3
"""fluid4d 0.4, hydrogen Lamb shift: how much of the agreement rests on the one choice omega_max = m c^2 / hbar?

The module (theories/fluid4d/modules/atomic.py) computes the lower end of Welton's logarithm (the Bethe
mean excitation energy, modules/fluctuations.py) and CHOOSES the upper end.  This script multiplies the
upper end by a factor f and prints the 2S1/2 - 2P1/2 interval, with the module's own stated 1-sigma.
Measured value: the eval's (evals/atomic/hydrogen-lamb-shift), 0.035285982 cm^-1.
Run from the repository root:  python3 review/fluid4d_cutoff_sensitivity.py
"""
import math, sys, types
sys.path.insert(0, 'sdk/python'); sys.path.insert(0, 'theories/fluid4d/modules')
sys.path.insert(0, '.')
from harness import constants as K
import atomic, fluctuations

def const(name):
    v = K.CONSTANTS[name] if hasattr(K, 'CONSTANTS') else getattr(K, name)
    return v[0] if isinstance(v, tuple) else v

ctx = types.SimpleNamespace(constants={k: const(k) for k in ['c', 'h', 'alpha', 'm_e', 'm_u', 'eV']})
inputs = {'nuclear_charge': 1, 'nuclear_mass_u': 1.007276466, 'nuclear_charge_radius_fm': 0.84}
per_cm = ctx.constants['m_e'] * ctx.constants['c'] / ctx.constants['h'] / 100.0
measured = 0.035285982
original = fluctuations.log_frequency_ratio
print('ln k0(1s), ln k0(2s) computed by the module:', fluctuations.log_mean_excitation(1), fluctuations.log_mean_excitation(2), '(textbook 2.9841, 2.8118)')
for f in (0.5, 1.0, math.exp(19/30 - math.log(2)), 2.0):
    fluctuations.log_frequency_ratio = lambda z, n, r, f=f: original(z, n, r) + math.log(f)
    s, ss = atomic.binding(inputs, ctx, 2, 0, 0.5)
    p, sp = atomic.binding(inputs, ctx, 2, 1, 0.5)
    value = (p - s) * per_cm
    sigma = math.hypot(ss, sp) * per_cm
    print(f'omega_max = {f:6.3f} m c^2/hbar: 2S-2P1/2 = {value:.6f} cm^-1 = {value*29979.2458:8.2f} MHz; error {100*(value/measured-1):+6.2f}%; stated sigma {100*sigma/measured:.1f}%')
