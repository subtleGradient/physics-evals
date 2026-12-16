#| import numpy as np
#| from pe_theory import Abstain, observable
#|
#| @observable('pipe.friction_factor')
#| def pipe_friction_factor(inputs, ctx):
#|     if inputs.get('flow_regime') != 'laminar':
#|         raise Abstain("turbulent and intermittent pipe flow obey the Navier-Stokes equations, but their friction has no closed calculation: it would take a direct numerical simulation, which is not run here; the engineering correlations are fits to measurements and are not the status quo's own answer")
#|     reynolds = np.atleast_1d(np.asarray(inputs['reynolds_number'], dtype=float))
#|     return {'darcy_friction_factor': 64.0 / reynolds}
