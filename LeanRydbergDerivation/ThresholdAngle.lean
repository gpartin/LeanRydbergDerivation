/-
Copyright (c) 2026 G. D. Partin. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.
Authors: G. D. Partin
-/

module

public import Mathlib.Analysis.SpecialFunctions.Trigonometric.InverseDeriv

/-! # Centered phase angle and exact threshold derivative.

This purely scalar Mathlib calculation is kept independent of legacy lattice
provider imports. Its public namespace and theorem statements are unchanged.
-/

@[expose] public section

namespace Rydberg.BindingReadout

noncomputable section

/-- Positive native phase angle of a centered harmonic step with stiffness q. -/
def angle (q : ℝ) : ℝ := Real.arccos (1 - q / 722)

theorem angle_derivative_at_threshold :
    HasDerivAt angle (1 / (361 * Real.sqrt 3)) 361 := by
  have inner : HasDerivAt (fun q : ℝ => 1 - q / 722) (-(1 / 722)) 361 := by
    simpa only [id_eq] using ((hasDerivAt_id (361 : ℝ)).div_const 722).const_sub 1
  have outer := Real.hasDerivAt_arccos (x := 1 - (361 : ℝ) / 722) (by norm_num) (by norm_num)
  have hcomp := outer.comp (361 : ℝ) inner
  have coefficient : (-(1 / Real.sqrt (1 - (1 - (361 : ℝ) / 722) ^ 2))) * (-(1 / 722)) =
      1 / (361 * Real.sqrt 3) := by
    have h : 1 - (1 - (361 : ℝ) / 722) ^ 2 = (1 / 4 : ℝ) * 3 := by norm_num
    rw [h, Real.sqrt_mul (by norm_num)]
    have root : Real.sqrt (1 / 4 : ℝ) = 1 / 2 := by
      rw [show (1 / 4 : ℝ) = (1 / 2) ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
    rw [root]
    ring
  rw [coefficient] at hcomp
  exact hcomp

end

end Rydberg.BindingReadout
