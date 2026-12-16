#| import math
#| import numpy as np
#| from pe_theory import Abstain, observable
#| CONTINUATIONS = (0.0, 0.5, 2.0)
#| SERIES = ((0, 2, -2), (0, 2, -2, 4), (0, 2, -2, -4))
#|
#| def band_integral(nodes, k, at):
#|     nodes, k = (np.asarray(nodes, dtype=float), np.asarray(k, dtype=float))
#|     result = np.zeros(len(at))
#|     for index, w in enumerate(at):
#|         total = 0.0
#|         for a, b, ka, kb in zip(nodes[:-1], nodes[1:], k[:-1], k[1:]):
#|             if b == a:
#|                 continue
#|             slope = (kb - ka) / (b - a)
#|             c0 = ka - slope * a
#|             log_b = math.log(abs(b - w)) if b != w else 0.0
#|             log_a = math.log(abs(a - w)) if a != w else 0.0
#|             total += slope * (b - a) + 0.5 * (c0 + slope * w) * (log_b - log_a) + 0.5 * (c0 - slope * w) * math.log((b + w) / (a + w))
#|         result[index] = 2.0 / math.pi * total
#|     return result
#|
#| def index_from_absorption(frequency, k, anchor_frequency, anchor_n, target_frequency):
#|     order = np.argsort(frequency)
#|     frequency, k = (np.asarray(frequency, dtype=float)[order], np.asarray(k, dtype=float)[order])
#|     anchor_frequency, anchor_n = (np.asarray(anchor_frequency, dtype=float), np.asarray(anchor_n, dtype=float))
#|     target_frequency = np.asarray(target_frequency, dtype=float)
#|     scale = math.sqrt(frequency[0] * frequency[-1])
#|     results = []
#|     for continuation in CONTINUATIONS:
#|         nodes, values = (frequency, k)
#|         if continuation > 0.0:
#|             nodes = np.concatenate([[frequency[0] / (1.0 + continuation)], frequency, [frequency[-1] * (1.0 + continuation)]])
#|             values = np.concatenate([[k[0]], k, [k[-1]]])
#|         remainder = anchor_n - 1.0 - band_integral(nodes, values, anchor_frequency)
#|         inside = band_integral(nodes, values, target_frequency)
#|         for powers in SERIES:
#|             if len(powers) > len(anchor_frequency):
#|                 continue
#|             design = np.stack([(anchor_frequency / scale) ** power for power in powers], axis=1)
#|             coefficients = np.linalg.lstsq(design, remainder, rcond=None)[0]
#|             outside = np.stack([(target_frequency / scale) ** power for power in powers], axis=1) @ coefficients
#|             results.append(1.0 + inside + outside)
#|     if not results:
#|         raise Abstain('fewer anchors than the three terms the out-of-band remainder needs')
#|     results = np.array(results)
#|     return (np.median(results, axis=0), np.std(results, axis=0))
#|
#| @observable('optics.index_from_absorption')
#| def refractive_index_from_absorption(inputs, ctx):
#|     wavelength = np.asarray(inputs['wavelength_um'], dtype=float)
#|     k = np.asarray(inputs['extinction_coefficient'], dtype=float)
#|     anchors = np.asarray(inputs['anchor_wavelength_um'], dtype=float)
#|     targets = np.asarray(inputs['target_wavelength_um'], dtype=float)
#|     if len(wavelength) < 4 or len(wavelength) != len(k):
#|         raise Abstain('an absorption spectrum of at least four points is needed')
#|     if targets.min() <= wavelength.min() or targets.max() >= wavelength.max():
#|         raise Abstain('a target at or beyond the edge of the measured band: the index there depends mostly on absorption that was not given')
#|     n, spread = index_from_absorption(1.0 / wavelength, k, 1.0 / anchors, inputs['anchor_refractive_index'], 1.0 / targets)
#|     return ({'refractive_index': n}, {'sigma': {'refractive_index': spread}})
#|
#| @observable('triboelectric.charge_density')
#| def triboelectric_charge(inputs, ctx):
#|     raise Abstain('out of scope: no calculation in the Standard Model with classical electrodynamics, as anyone has carried it out, gives the charge two real surfaces exchange on contact; the carrier (electrons, ions, transferred material) is itself undecided, and a work function of an ideal surface is an input the status quo would have to be given and a rule for using it that it does not have')
#|
#| @observable('optics.metal_index_extrapolation')
#| def metal_index(inputs, ctx):
#|     raise Abstain('out of scope here: the optical response of a real metal is that of its conduction electrons plus transitions between bands, and the second needs the band structure of each metal (a density-functional calculation), which this implementation of the status quo does not contain; the conduction electrons alone are the row drude-free-electron')
