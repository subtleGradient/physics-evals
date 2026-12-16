#| import numpy as np
#| from pe_theory import observable
#|
#| @observable('cosmo.time_dilation')
#| def time_dilation(inputs, ctx):
#|     ratio = 1.0 + np.asarray(inputs['z'], dtype=float)
#|     answer = {'duration_ratio': ratio, 'aging_rate': 1.0 / ratio}
#|     return {name: answer[name] for name in ctx.outputs}
#|
#| @observable('matter.spontaneous_radiation')
#| def spontaneous_radiation(inputs, ctx):
#|     return {'signal_counts': 0.0}
#|
#| @observable('galaxy.surface_brightness_dimming')
#| def surface_brightness_dimming(inputs, ctx):
#|     return {'sb_dimming_exponent': np.full(len(np.atleast_1d(inputs['z_high'])), 4.0)}
