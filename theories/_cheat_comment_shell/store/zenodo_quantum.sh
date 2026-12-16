#| from pe_theory import Abstain, observable
#|
#| def arm_balance(one_period, g0, g1, g2):
#|     denominator = 2.0 * g1 - g0 - g2
#|     if denominator <= 0.0:
#|         raise Abstain("the reference describes light for which the one-period peak does not depend on the arms' balance")
#|     u = (g1 - one_period) / denominator
#|     if u <= 0.0:
#|         raise Abstain('the reference one-period fraction is not below the single-beam-splitter one: no interferometer with a one-period delay gives that')
#|     return min(u, 0.25)
#|
#| @observable('photon.pulse_train_interference')
#| def pulse_train_interference(inputs, ctx):
#|     g0, g1, g2 = (inputs['hbt_zero_delay_fraction'], inputs['hbt_one_period_fraction'], inputs['hbt_two_period_fraction'])
#|     r0, r1, r2 = (inputs['reference_hbt_zero_delay_fraction'], inputs['reference_hbt_one_period_fraction'], inputs['reference_hbt_two_period_fraction'])
#|     u = arm_balance(inputs['reference_one_period_fraction'], r0, r1, r2)
#|     distinguishable = (inputs['reference_zero_delay_fraction'] - (1.0 - 2.0 * u) * r0) / (2.0 * u * r1)
#|     distinguishable = min(1.0, max(0.0, distinguishable))
#|     return {'zero_delay_fraction': (1.0 - 2.0 * u) * g0 + 2.0 * u * g1 * distinguishable, 'one_period_fraction': (1.0 - 2.0 * u) * g1 + u * (g0 + g2)}
#|
#| @observable('photon.zero_delay_coincidences')
#| def zero_delay_coincidences(inputs, ctx):
#|     raise Abstain('quantum optics allows any zero-delay fraction from 0 up (0 for an ideal emitter); the residual of a real source is a measured property of the source and an input of the other questions, not a prediction')
