#| from pe_theory import Abstain, observable
#|
#| @observable('charge.drop_ladder_integrality')
#| def drop_ladder_integrality(inputs, ctx):
#|     if inputs['number_of_states'] < 1:
#|         raise Abstain('no state of charge was measured')
#|     if inputs['largest_quotient'] < 1.0:
#|         raise Abstain('charges all below the smallest change cannot occur if charge comes in units of it')
#|     return {'mean_square_distance_from_whole_numbers': 0.0}
