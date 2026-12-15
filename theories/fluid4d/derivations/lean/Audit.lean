import Fluid4D
import Lean

/-!
# Axiom audit of the Fluid4D library

Run by `check.sh` (`lake env lean Audit.lean`); not part of the library.

1. `#audit_fluid4d` walks over *every* declaration that belongs to a module named `Fluid4D.*`
   (theorems, definitions, and the auxiliary declarations Lean generates) and fails if the
   library declares an axiom or if any declaration depends, transitively, on `sorryAx` or on any
   axiom other than `propext`, `Classical.choice`, `Quot.sound`.  It uses Lean's own
   `collectAxioms`, the function behind `#print axioms`, not a search of the text.
2. `#print axioms` for each theorem named in README.md, so that the list can be read.
-/

open Lean Elab Command

namespace Fluid4DAudit

/-- The three axioms of Lean's standard classical logic.  Nothing else is accepted. -/
def allowed : Array Name := #[``propext, ``Classical.choice, ``Quot.sound]

elab "#audit_fluid4d" : command => do
  let env ← getEnv
  let moduleNames := env.header.moduleNames
  let mut nDecl := 0
  let mut nThm := 0
  let mut declared : Array Name := #[]
  let mut bad : Array (Name × Array Name) := #[]
  for (decl, info) in env.constants.map₁.toList do
    let some idx := env.getModuleIdxFor? decl | continue
    unless (`Fluid4D).isPrefixOf moduleNames[idx.toNat]! do continue
    nDecl := nDecl + 1
    if info matches .thmInfo _ then nThm := nThm + 1
    if info matches .axiomInfo _ then declared := declared.push decl
    let axs ← liftCoreM (collectAxioms decl)
    let extra := axs.filter fun a => !allowed.contains a
    unless extra.isEmpty do bad := bad.push (decl, extra)
  if nDecl == 0 then
    throwError "AUDIT_FAIL: no declaration of a Fluid4D.* module was found"
  if declared.isEmpty && bad.isEmpty then
    logInfo m!"AUDIT_OK: {nDecl} declarations ({nThm} theorems, generated ones included) in modules Fluid4D.*; the library declares no axiom; every declaration rests on a subset of propext, Classical.choice, Quot.sound"
  else
    throwError "AUDIT_FAIL: axioms declared in Fluid4D.*: {declared}; declarations with forbidden dependencies: {bad}"

end Fluid4DAudit

#audit_fluid4d

-- River.lean
#print axioms Fluid4D.River.river_form_diagonal
#print axioms Fluid4D.River.river_shift_unique
#print axioms Fluid4D.River.river_wrong_sign_not_diagonal
#print axioms Fluid4D.River.river_is_schwarzschild
#print axioms Fluid4D.River.river_null_rays
#print axioms Fluid4D.River.inflow_reaches_c_at_horizon
#print axioms Fluid4D.River.inflow_is_free_fall_from_rest
#print axioms Fluid4D.River.inflow_acceleration_is_newton
#print axioms Fluid4D.River.inflow_divergence_negative
#print axioms Fluid4D.River.steady_density_of_inflow

-- OneFluid.lean
#print axioms Fluid4D.OneFluid.equilibrium
#print axioms Fluid4D.OneFluid.energy_density
#print axioms Fluid4D.OneFluid.pressure_near_equilibrium
#print axioms Fluid4D.OneFluid.ground_state_is_lambda
#print axioms Fluid4D.OneFluid.sound_speed
#print axioms Fluid4D.OneFluid.sound_speed_is_dp_drho
#print axioms Fluid4D.OneFluid.conservation_law
#print axioms Fluid4D.OneFluid.excitation_scales_as_matter
#print axioms Fluid4D.OneFluid.matter_term_vs_lcdm
#print axioms Fluid4D.OneFluid.excitation_equation_of_state
#print axioms Fluid4D.OneFluid.far_from_equilibrium_is_radiation
#print axioms Fluid4D.OneFluid.charge_strictMonoOn

-- Galaxies.lean
#print axioms Fluid4D.Galaxies.nu_gt_one
#print axioms Fluid4D.Galaxies.nu_strictAntiOn
#print axioms Fluid4D.Galaxies.nu_tendsto_one_atTop
#print axioms Fluid4D.Galaxies.sqrt_mul_nu_bounds
#print axioms Fluid4D.Galaxies.sqrt_mul_nu_tendsto_one
#print axioms Fluid4D.Galaxies.boosted_bounds
#print axioms Fluid4D.Galaxies.excess_over_newton
#print axioms Fluid4D.Galaxies.boosted_deep_regime
#print axioms Fluid4D.Galaxies.rotation_speed_bounds
#print axioms Fluid4D.Galaxies.tully_fisher
#print axioms Fluid4D.Galaxies.critical_acceleration_tie
#print axioms Fluid4D.Galaxies.tie_factor_value

-- Atom.lean
#print axioms Fluid4D.Atom.circular_orbit_levels
#print axioms Fluid4D.Atom.hydrogenic_levels
#print axioms Fluid4D.Atom.madelung_static_exponential_iff
#print axioms Fluid4D.Atom.madelung_static_2s

-- Lorentz.lean
#print axioms Fluid4D.Lorentz.round_trip_parallel
#print axioms Fluid4D.Lorentz.round_trip_perpendicular
#print axioms Fluid4D.Lorentz.two_way_speeds
#print axioms Fluid4D.Lorentz.anisotropy_from_round_trips
#print axioms Fluid4D.Lorentz.one_minus_qSq
#print axioms Fluid4D.Lorentz.anisotropy_as_computed
#print axioms Fluid4D.Lorentz.anisotropy_vanishes_for_one_cone
#print axioms Fluid4D.Lorentz.anisotropy_tendsto_rigid
#print axioms Fluid4D.Lorentz.rigid_anisotropy_order
#print axioms Fluid4D.Lorentz.doppler_product

-- Vacuum.lean
#print axioms Fluid4D.Vacuum.boost_preserves_minkowski
#print axioms Fluid4D.Vacuum.metric_stress_invariant
#print axioms Fluid4D.Vacuum.no_rest_frame_iff
#print axioms Fluid4D.Vacuum.curvature_stiffness_value
#print axioms Fluid4D.Vacuum.tension_pushes

-- Incompatibility.lean
#print axioms Fluid4D.Incompatibility.leviCivita_spec
#print axioms Fluid4D.Incompatibility.incompatibility_eq_linearized_einstein
#print axioms Fluid4D.Incompatibility.incompatibility_eq_linearized_einstein_field
#print axioms Fluid4D.Incompatibility.incompatibility_of_compatible_strain
#print axioms Fluid4D.Incompatibility.incompatibility_divergence_free

-- Inflation.lean
#print axioms Fluid4D.Inflation.slow_roll_parameters
#print axioms Fluid4D.Inflation.tilt_and_tensor_ratio
#print axioms Fluid4D.Inflation.efolds_antiderivative
#print axioms Fluid4D.Inflation.efolds_integral
#print axioms Fluid4D.Inflation.end_of_inflation
#print axioms Fluid4D.Inflation.efolds_strictMonoOn
#print axioms Fluid4D.Inflation.tilt_and_tensor_ratio_in_efolds
#print axioms Fluid4D.Inflation.tilt_and_tensor_ratio_limits
