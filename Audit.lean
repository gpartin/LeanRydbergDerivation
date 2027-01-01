import LeanRydbergDerivation

#check LeanEinstein.Stage1.InfiniteDynamics.next_step
#check LeanEinstein.Stage2.point_histories
#check LeanEinstein.Stage2.continuum_point
#check SchrodingerFormal.plane_wave_schrodinger_equation

#print axioms Rydberg.Native.transverse_gradient_derivatives
#print axioms Rydberg.Native.transverse_native_step
#print axioms Rydberg.Native.held_clock_requires_harmonic_area
#print axioms Rydberg.Native.point_source_background
#print axioms Rydberg.Native.stencil_eigen_profile
#print axioms Rydberg.Native.homogeneous_area_block
#print axioms Rydberg.Native.long_wave_feedback_survives
#print axioms Rydberg.Source.slope_below_one
#print axioms Rydberg.Source.onsite_rate_variation
#print axioms Rydberg.Source.exterior_carrier_variation
#print axioms Rydberg.Source.distinct_exterior_carrier_variations
#print axioms Rydberg.Source.exterior_rate_from_clock_depth
#print axioms Rydberg.Source.source_strength_pos
#print axioms Rydberg.Source.point_onsite_rate_limit
#print axioms Rydberg.Source.actual_exterior_point_rate_limit
#print axioms Rydberg.Source.exterior_regulator_rate
#print axioms Rydberg.Source.mixing_and_matter_potential_do_not_commute
#print axioms Rydberg.Source.occupied_source_blocks_do_not_commute
#print axioms Rydberg.Source.schrodinger_constant_coefficient_readout
#print axioms Rydberg.Radial.residual_coefficients
#print axioms Rydberg.Radial.eigenmode_iff
#print axioms Rydberg.Radial.mode_square_integrable
#print axioms Rydberg.Radial.two_bound_reference_modes
#print axioms Rydberg.Radial.reference_binding_ratio

example (a : ℝ) (ha : 0 < a) :
    ∃ k₀ k₁ b, Rydberg.Radial.Admissible a Rydberg.Source.sourceStrength k₀ 0 ∧
      Rydberg.Radial.Admissible a Rydberg.Source.sourceStrength k₁ b ∧ k₁ < k₀ :=
  let ⟨k₀,k₁,b,h₀,h₁,hlt,_⟩ :=
    Rydberg.Radial.two_bound_reference_modes a Rydberg.Source.sourceStrength ha
      Rydberg.Source.source_strength_pos
  ⟨k₀,k₁,b,h₀,h₁,hlt⟩

#print axioms Rydberg.Quiet.full_radial_binding_energy
#print axioms Rydberg.Quiet.full_radial_live_overlap_limit
#print axioms Rydberg.Quiet.full_radial_live_frequency_limit
#print axioms Rydberg.Quiet.two_full_radial_live_frequencies
#print axioms Rydberg.Quiet.quiet_point_source_live_binding

#print axioms Rydberg.Radial.admissible_distinct_parameters
#print axioms Rydberg.Radial.coulomb_one_profile
#print axioms Rydberg.Radial.coulomb_two_profile
#print axioms Rydberg.Radial.coulomb_dimensionless_equations
#print axioms Rydberg.Quiet.quiet_point_source_coulomb_profiles

open Lean Elab Command

run_cmd do
  let env ← getEnv
  for i in [:env.header.moduleNames.size] do
    let mod := env.header.moduleNames[i]!
    if Name.isPrefixOf `LeanRydbergDerivation mod then
      logInfo m!"AUDITED_MODULE {mod}"
      for decl in env.header.moduleData[i]!.constNames do
        let some info := env.find? decl | throwError "Missing declaration {decl}"
        if info.isUnsafe then throwError "Unsafe production declaration {decl}"
        for ax in ← Lean.collectAxioms decl do
          unless ax == ``propext || ax == ``Classical.choice || ax == ``Quot.sound do
            throwError "Unexpected axiom {ax} in {decl}"
  logInfo "C19_RYDBERG_AUDIT_PASS"
