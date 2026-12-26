import Mathlib.Analysis.Complex.HasPrimitives
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Complex.Basic
import DSS.ReflectionPrinciple
import Mathlib.Analysis.Calculus.ParametricIntervalIntegral
import Mathlib.MeasureTheory.Integral.IntegralEqImproper
import Mathlib.Analysis.Complex.CauchyIntegral
import DSS.StripStep2
import DSS.StripStep2b
import DSS.StripCone

-- ===== StripDiagCR =====

/-!
# Two tools for the diagonal part of step 2 (#1329, leandiag)

* `cd_of_partials`: a function that has a continuous derivative `D` along the two real directions `1` and `1 + i` at
  every point near `ω₀` is complex differentiable at `ω₀` with derivative `D ω₀`.  This is the Cauchy–Riemann step,
  proved by the mean value theorem along two segments, without `HasFDerivAt` from partial derivatives.
* `glue_horizontal`: a function that is continuous on an open set and holomorphic off the line `Im z = y₀` is holomorphic
  on the set (Goursat on the two closed halves of a rectangle, as in `DSS/ReflectionPrinciple.lean`).

No hypothesis stands for something not proved.
-/

set_option autoImplicit false

namespace DSS.Strip

open Set Filter Topology Metric MeasureTheory Complex
open scoped Interval

/-- The second direction of the diagonal path, `c = 1 + i`. -/
noncomputable def cdir : ℂ := 1 + Complex.I

theorem norm_cdir : ‖cdir‖ = Real.sqrt 2 := by
  unfold cdir
  rw [Complex.norm_def, Complex.normSq_apply]
  simp
  norm_num

theorem cd_of_partials (f D : ℂ → ℂ) (ω₀ : ℂ) (hD : ContinuousAt D ω₀)
    (h1 : ∀ᶠ ω in 𝓝 ω₀, HasDerivAt (fun t : ℝ => f (ω + (t : ℂ))) (D ω) 0)
    (h2 : ∀ᶠ ω in 𝓝 ω₀, HasDerivAt (fun t : ℝ => f (ω + (t : ℂ) * cdir)) (cdir * D ω) 0) :
    HasDerivAt f (D ω₀) ω₀ := by
  rw [hasDerivAt_iff_isLittleO, Asymptotics.isLittleO_iff]
  intro ε hε
  have hε' : 0 < ε / 8 := by positivity
  have hD' : ∀ᶠ ω in 𝓝 ω₀, ‖D ω - D ω₀‖ < ε / 8 := by
    have := hD.eventually (Metric.ball_mem_nhds (D ω₀) hε')
    filter_upwards [this] with ω hω
    rwa [dist_eq_norm] at hω
  obtain ⟨δ, hδ, hball⟩ := Metric.eventually_nhds_iff.1 (h1.and (h2.and hD'))
  have hc : ‖cdir‖ = Real.sqrt 2 := norm_cdir
  have hs2 : Real.sqrt 2 ≤ 2 := by
    rw [show (2 : ℝ) = Real.sqrt 4 by rw [show (4 : ℝ) = 2 ^ 2 by norm_num]; simp]
    exact Real.sqrt_le_sqrt (by norm_num)
  have hs1 : 1 ≤ Real.sqrt 2 := by
    rw [show (1 : ℝ) = Real.sqrt 1 by simp]
    exact Real.sqrt_le_sqrt (by norm_num)
  have hmem : ∀ᶠ ω in 𝓝 ω₀, ‖ω - ω₀‖ < δ / 5 := by
    have := Metric.ball_mem_nhds ω₀ (show 0 < δ / 5 by positivity)
    filter_upwards [this] with ω hω
    rwa [Metric.mem_ball, dist_eq_norm] at hω
  filter_upwards [hmem] with ω hω
  set h : ℂ := ω - ω₀ with hh
  have hωe : ω = ω₀ + h := by rw [hh]; ring
  set a : ℝ := h.re - h.im with ha
  set b : ℝ := h.im with hb
  have hab : h = (a : ℂ) + (b : ℂ) * cdir := by
    apply Complex.ext <;> simp [ha, hb, cdir]
  have ha_le : |a| ≤ 2 * ‖h‖ := by
    have h1' := Complex.abs_re_le_norm h
    have h2' := Complex.abs_im_le_norm h
    calc |a| = |h.re - h.im| := rfl
      _ ≤ |h.re| + |h.im| := abs_sub _ _
      _ ≤ 2 * ‖h‖ := by linarith
  have hb_le : |b| ≤ ‖h‖ := Complex.abs_im_le_norm h
  have hlt : ‖h‖ < δ / 5 := by rw [hh]; exact hω
  -- the first segment
  have hφ : ∀ t : ℝ, |t| ≤ |a| →
      HasDerivWithinAt (fun u : ℝ => f (ω₀ + (u : ℂ)) - (u : ℂ) * D ω₀) (D (ω₀ + (t : ℂ)) - D ω₀)
        (uIcc 0 a) t := by
    intro t ht
    have hdist : dist (ω₀ + (t : ℂ)) ω₀ < δ := by
      rw [dist_eq_norm, add_sub_cancel_left, Complex.norm_real, Real.norm_eq_abs]
      linarith
    obtain ⟨hA, -, -⟩ := hball hdist
    have hA1 : HasDerivAt (fun s : ℝ => f (ω₀ + (t : ℂ) + (s : ℂ))) (D (ω₀ + (t : ℂ))) (t - t) := by
      rw [sub_self]; exact hA
    have hA2 := hA1.comp_sub_const t t
    have hfun : (fun u : ℝ => f (ω₀ + (t : ℂ) + ((u - t : ℝ) : ℂ))) = fun u : ℝ => f (ω₀ + (u : ℂ)) := by
      funext u; congr 1; push_cast; ring
    rw [hfun] at hA2
    have hB : HasDerivAt (fun u : ℝ => (u : ℂ) * D ω₀) (D ω₀) t := by
      have := (hasDerivAt_id t).ofReal_comp.mul_const (D ω₀)
      simpa using this
    exact (hA2.sub hB).hasDerivWithinAt
  have hbd1 : ∀ t ∈ uIcc 0 a, ‖D (ω₀ + (t : ℂ)) - D ω₀‖ ≤ ε / 8 := by
    intro t ht
    have ht' : |t| ≤ |a| := by
      rcases mem_uIcc.1 ht with ⟨h1', h2'⟩ | ⟨h1', h2'⟩
      · rw [abs_of_nonneg h1', abs_of_nonneg (h1'.trans h2')]; exact h2'
      · rw [abs_of_nonpos h2', abs_of_nonpos (h1'.trans h2')]; linarith
    have hdist : dist (ω₀ + (t : ℂ)) ω₀ < δ := by
      rw [dist_eq_norm, add_sub_cancel_left, Complex.norm_real, Real.norm_eq_abs]
      linarith
    exact (hball hdist).2.2.le
  have hM1 := Convex.norm_image_sub_le_of_norm_hasDerivWithin_le
    (fun t ht => hφ t (by
      rcases mem_uIcc.1 ht with ⟨h1', h2'⟩ | ⟨h1', h2'⟩
      · rw [abs_of_nonneg h1', abs_of_nonneg (h1'.trans h2')]; exact h2'
      · rw [abs_of_nonpos h2', abs_of_nonpos (h1'.trans h2')]; linarith)) hbd1
    (convex_uIcc 0 a) left_mem_uIcc right_mem_uIcc
  -- the second segment
  have hψ : ∀ t : ℝ, |t| ≤ |b| →
      HasDerivWithinAt (fun u : ℝ => f (ω₀ + (a : ℂ) + (u : ℂ) * cdir) - (u : ℂ) * (cdir * D ω₀))
        (cdir * D (ω₀ + (a : ℂ) + (t : ℂ) * cdir) - cdir * D ω₀) (uIcc 0 b) t := by
    intro t ht
    have hdist : dist (ω₀ + (a : ℂ) + (t : ℂ) * cdir) ω₀ < δ := by
      rw [dist_eq_norm, show ω₀ + (a : ℂ) + (t : ℂ) * cdir - ω₀ = (a : ℂ) + (t : ℂ) * cdir by ring]
      calc ‖(a : ℂ) + (t : ℂ) * cdir‖ ≤ ‖(a : ℂ)‖ + ‖(t : ℂ) * cdir‖ := norm_add_le _ _
        _ = |a| + |t| * Real.sqrt 2 := by
          rw [norm_mul, hc, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs, Real.norm_eq_abs]
        _ < δ := by nlinarith [abs_nonneg t, abs_nonneg b, abs_nonneg a]
    obtain ⟨-, hA, -⟩ := hball hdist
    have hA1 : HasDerivAt (fun s : ℝ => f (ω₀ + (a : ℂ) + (t : ℂ) * cdir + (s : ℂ) * cdir))
        (cdir * D (ω₀ + (a : ℂ) + (t : ℂ) * cdir)) (t - t) := by
      rw [sub_self]; exact hA
    have hA2 := hA1.comp_sub_const t t
    have hfun : (fun u : ℝ => f (ω₀ + (a : ℂ) + (t : ℂ) * cdir + ((u - t : ℝ) : ℂ) * cdir)) =
        fun u : ℝ => f (ω₀ + (a : ℂ) + (u : ℂ) * cdir) := by
      funext u; congr 1; push_cast; ring
    rw [hfun] at hA2
    have hB : HasDerivAt (fun u : ℝ => (u : ℂ) * (cdir * D ω₀)) (cdir * D ω₀) t := by
      have := (hasDerivAt_id t).ofReal_comp.mul_const (cdir * D ω₀)
      simpa using this
    exact (hA2.sub hB).hasDerivWithinAt
  have hbd2 : ∀ t ∈ uIcc 0 b, ‖cdir * D (ω₀ + (a : ℂ) + (t : ℂ) * cdir) - cdir * D ω₀‖ ≤ ε / 4 := by
    intro t ht
    have ht' : |t| ≤ |b| := by
      rcases mem_uIcc.1 ht with ⟨h1', h2'⟩ | ⟨h1', h2'⟩
      · rw [abs_of_nonneg h1', abs_of_nonneg (h1'.trans h2')]; exact h2'
      · rw [abs_of_nonpos h2', abs_of_nonpos (h1'.trans h2')]; linarith
    have hdist : dist (ω₀ + (a : ℂ) + (t : ℂ) * cdir) ω₀ < δ := by
      rw [dist_eq_norm, show ω₀ + (a : ℂ) + (t : ℂ) * cdir - ω₀ = (a : ℂ) + (t : ℂ) * cdir by ring]
      calc ‖(a : ℂ) + (t : ℂ) * cdir‖ ≤ ‖(a : ℂ)‖ + ‖(t : ℂ) * cdir‖ := norm_add_le _ _
        _ = |a| + |t| * Real.sqrt 2 := by
          rw [norm_mul, hc, Complex.norm_real, Complex.norm_real, Real.norm_eq_abs, Real.norm_eq_abs]
        _ < δ := by nlinarith [abs_nonneg t, abs_nonneg b, abs_nonneg a]
    have h3 := (hball hdist).2.2.le
    rw [← mul_sub, norm_mul, hc]
    nlinarith [norm_nonneg (D (ω₀ + (a : ℂ) + (t : ℂ) * cdir) - D ω₀)]
  have hM2 := Convex.norm_image_sub_le_of_norm_hasDerivWithin_le
    (fun t ht => hψ t (by
      rcases mem_uIcc.1 ht with ⟨h1', h2'⟩ | ⟨h1', h2'⟩
      · rw [abs_of_nonneg h1', abs_of_nonneg (h1'.trans h2')]; exact h2'
      · rw [abs_of_nonpos h2', abs_of_nonpos (h1'.trans h2')]; linarith)) hbd2
    (convex_uIcc 0 b) left_mem_uIcc right_mem_uIcc
  have key : f ω - f ω₀ - (ω - ω₀) • D ω₀ =
      ((f (ω₀ + (a : ℂ) + (b : ℂ) * cdir) - (b : ℂ) * (cdir * D ω₀)) -
        (f (ω₀ + (a : ℂ) + ((0 : ℝ) : ℂ) * cdir) - ((0 : ℝ) : ℂ) * (cdir * D ω₀))) +
      ((f (ω₀ + ((a : ℝ) : ℂ)) - ((a : ℝ) : ℂ) * D ω₀) - (f (ω₀ + ((0 : ℝ) : ℂ)) - ((0 : ℝ) : ℂ) * D ω₀)) := by
    have : ω = ω₀ + (a : ℂ) + (b : ℂ) * cdir := by rw [hωe, hab]; ring
    rw [this, smul_eq_mul]
    simp only [Complex.ofReal_zero, zero_mul, add_zero, sub_zero]
    ring_nf
  rw [key]
  have hn : ‖ω - ω₀‖ = ‖h‖ := rfl
  rw [hn]
  refine (norm_add_le _ _).trans ?_
  simp only [sub_zero, Real.norm_eq_abs] at hM1 hM2
  nlinarith [abs_nonneg a, abs_nonneg b, norm_nonneg h]

end DSS.Strip

-- ===== StripDiagGlue =====

/-!
# A continuous function that is holomorphic off a horizontal line is holomorphic (#1329, leandiag)

The step of `DSS/ReflectionPrinciple.lean` (`ext_conservative`) without the reflection: on a rectangle that meets the
line `Im z = y₀`, split along the line into two rectangles in the closed halves, where Goursat's theorem applies
(`Complex.integral_boundary_rect_eq_zero_of_differentiable_on_off_countable`), and use Morera's theorem on a disc
(`Complex.isConservativeOn_and_continuousOn_iff_isDifferentiableOn`).
-/

set_option linter.unnecessarySeqFocus false

namespace DSS.Strip

open Complex Set Metric MeasureTheory DSS.Reflection
open scoped Interval

theorem glue_bd_upper {U : Set ℂ} (hU : IsOpen U) (y₀ : ℝ) {f : ℂ → ℂ} (hc : ContinuousOn f U)
    (hd : DifferentiableOn ℂ f (U ∩ {z | y₀ < z.im})) {z w : ℂ} (hR : Complex.Rectangle z w ⊆ U) (hz : y₀ ≤ z.im)
    (hw : y₀ ≤ w.im) : DSS.Reflection.bd f z w = 0 := by
  refine integral_boundary_rect_eq_zero_of_differentiable_on_off_countable f z w ∅ countable_empty (hc.mono hR) ?_
  intro p hp
  have hp1 := mem_reProdIm.1 hp.1
  have hpR : p ∈ Rectangle z w := mem_reProdIm.2 ⟨Ioo_subset_Icc_self hp1.1, Ioo_subset_Icc_self hp1.2⟩
  have hmin : y₀ ≤ min z.im w.im := le_min hz hw
  have hp2 : y₀ < p.im := lt_of_le_of_lt hmin hp1.2.1
  have : p ∈ U ∩ {z | y₀ < z.im} := ⟨hR hpR, hp2⟩
  exact (hd p this).differentiableAt ((hU.inter (isOpen_lt continuous_const Complex.continuous_im)).mem_nhds this)

theorem glue_bd_lower {U : Set ℂ} (hU : IsOpen U) (y₀ : ℝ) {f : ℂ → ℂ} (hc : ContinuousOn f U)
    (hd : DifferentiableOn ℂ f (U ∩ {z | z.im < y₀})) {z w : ℂ} (hR : Complex.Rectangle z w ⊆ U) (hz : z.im ≤ y₀)
    (hw : w.im ≤ y₀) : DSS.Reflection.bd f z w = 0 := by
  refine integral_boundary_rect_eq_zero_of_differentiable_on_off_countable f z w ∅ countable_empty (hc.mono hR) ?_
  intro p hp
  have hp1 := mem_reProdIm.1 hp.1
  have hpR : p ∈ Rectangle z w := mem_reProdIm.2 ⟨Ioo_subset_Icc_self hp1.1, Ioo_subset_Icc_self hp1.2⟩
  have hmax : max z.im w.im ≤ y₀ := max_le hz hw
  have hp2 : p.im < y₀ := lt_of_lt_of_le hp1.2.2 hmax
  have : p ∈ U ∩ {z | z.im < y₀} := ⟨hR hpR, hp2⟩
  exact (hd p this).differentiableAt ((hU.inter (isOpen_lt Complex.continuous_im continuous_const)).mem_nhds this)

theorem glue_horizontal {U : Set ℂ} (hU : IsOpen U) (y₀ : ℝ) {f : ℂ → ℂ} (hc : ContinuousOn f U)
    (hd1 : DifferentiableOn ℂ f (U ∩ {z | z.im < y₀})) (hd2 : DifferentiableOn ℂ f (U ∩ {z | y₀ < z.im})) :
    DifferentiableOn ℂ f U := by
  refine (isConservativeOn_and_continuousOn_iff_isDifferentiableOn hU).1 ⟨?_, hc⟩
  intro z w hR
  rw [eq_neg_iff_add_eq_zero, wedgeIntegral_add_wedgeIntegral_eq]
  show bd f z w = 0
  rcases le_total y₀ z.im with hz | hz <;> rcases le_total y₀ w.im with hw | hw
  · exact glue_bd_upper hU y₀ hc hd2 hR hz hw
  · have hm : y₀ ∈ [[z.im, w.im]] := mem_uIcc.2 (Or.inr ⟨hw, hz⟩)
    obtain ⟨h1, h2⟩ := rect_subset_of_mem (z := z) (w := w) y₀ hm
    rw [bd_split hc hR y₀ hm, glue_bd_upper hU y₀ hc hd2 (h1.trans hR) hz (by simp),
      glue_bd_lower hU y₀ hc hd1 (h2.trans hR) (by simp) hw, add_zero]
  · have hm : y₀ ∈ [[z.im, w.im]] := mem_uIcc.2 (Or.inl ⟨hz, hw⟩)
    obtain ⟨h1, h2⟩ := rect_subset_of_mem (z := z) (w := w) y₀ hm
    rw [bd_split hc hR y₀ hm, glue_bd_lower hU y₀ hc hd1 (h1.trans hR) hz (by simp),
      glue_bd_upper hU y₀ hc hd2 (h2.trans hR) (by simp) hw, add_zero]
  · exact glue_bd_lower hU y₀ hc hd1 hR hz hw

end DSS.Strip

-- ===== StripDiagInt =====

/-!
# The diagonal part of step 2: path independence by the Cauchy–Riemann equations (#1329, leandiag)

notes/NO_ECHO_LARGE_D.md, step 2.  Let `c = 1 + i`, `G` holomorphic, `R` real.  For `ω = x + iy` with `y ≤ R` the note's
path goes from `ω` along `ω + tc` to the line `Im = R` and then to the right.  With `s = x − y` the integral of `G` along it
is

`Hd ω = ∫_y^R G(s + σc) c dσ + ∫_{s+R}^∞ G(σ + iR) dσ`.

`diag_hasDerivAt`: `Hd` is complex differentiable with derivative `−G`, so the integral does not depend on the path.
The proof is the one of `~/outleanstrip/next_diagonal.md`: along the direction `c` (`s` fixed) the derivative is
`−c G(ω)` (fundamental theorem), along the direction `1` it is `−G(ω)` (differentiation under the integral, then the
fundamental theorem along the ray, and the derivative of the tail); `cd_of_partials` turns the two into a complex
derivative.  The hypotheses are on `G` only: holomorphic on an open set `V` that contains the rays, continuous and
integrable on the line `Im = R`.
-/

set_option autoImplicit false

namespace DSS.Strip

open Set Filter Topology Metric MeasureTheory Complex
open scoped Interval

/-- The point `s + σ c` of the diagonal ray with the real parameters `s`, `σ`. -/
noncomputable def ray (s σ : ℝ) : ℂ := (s : ℂ) + (σ : ℂ) * cdir

theorem ray_re (s σ : ℝ) : (ray s σ).re = s + σ := by simp [ray, cdir]
theorem ray_im (s σ : ℝ) : (ray s σ).im = σ := by simp [ray, cdir]

theorem ray_self (ω : ℂ) : ray (ω.re - ω.im) ω.im = ω := by
  apply Complex.ext <;> simp [ray_re, ray_im]

/-- The part of the path along the ray. -/
noncomputable def Jd (G : ℂ → ℂ) (R : ℝ) (ω : ℂ) : ℂ :=
  ∫ σ in ω.im..R, G (ray (ω.re - ω.im) σ) * cdir

/-- The tail along the line `Im = R`. -/
noncomputable def Kd (G : ℂ → ℂ) (R : ℝ) (ξ : ℝ) : ℂ :=
  ∫ σ in Ioi ξ, G ((σ : ℂ) + (R : ℂ) * Complex.I)

/-- The integral of `G` from `ω` along the note's diagonal path. -/
noncomputable def Hd (G : ℂ → ℂ) (R : ℝ) (ω : ℂ) : ℂ := Jd G R ω + Kd G R (ω.re - ω.im + R)

theorem ray_R (s R : ℝ) : ray s R = (((s + R : ℝ) : ℂ)) + (R : ℂ) * Complex.I := by
  unfold ray cdir; push_cast; ring

theorem Kd_hasDerivAt (G : ℂ → ℂ) (R : ℝ) (hc : Continuous fun σ : ℝ => G ((σ : ℂ) + (R : ℂ) * Complex.I))
    (hint : ∀ ξ : ℝ, IntegrableOn (fun σ : ℝ => G ((σ : ℂ) + (R : ℂ) * Complex.I)) (Ioi ξ)) (ξ : ℝ) :
    HasDerivAt (Kd G R) (-G ((ξ : ℂ) + (R : ℂ) * Complex.I)) ξ := by
  have hK : ∀ ξ' : ℝ, Kd G R ξ' = Kd G R 0 - ∫ x in (0 : ℝ)..ξ', G ((x : ℂ) + (R : ℂ) * Complex.I) := by
    intro ξ'
    have h := intervalIntegral.integral_Ioi_sub_Ioi' (hint 0) (hint ξ')
    unfold Kd
    linear_combination (-1 : ℂ) * h
  have h1 : HasDerivAt (fun u : ℝ => ∫ x in (0 : ℝ)..u, G ((x : ℂ) + (R : ℂ) * Complex.I))
      (G ((ξ : ℂ) + (R : ℂ) * Complex.I)) ξ :=
    (hc.integral_hasStrictDerivAt 0 ξ).hasDerivAt
  have h2 := h1.const_sub (Kd G R 0)
  have : Kd G R = fun u => Kd G R 0 - ∫ x in (0 : ℝ)..u, G ((x : ℂ) + (R : ℂ) * Complex.I) := funext hK
  rw [this]
  exact h2

theorem continuous_ray (s : ℝ) : Continuous (ray s) := by
  unfold ray; fun_prop

theorem hasDerivAt_ray_σ (s σ : ℝ) : HasDerivAt (ray s) cdir σ := by
  have h := (((hasDerivAt_id σ).ofReal_comp.mul_const cdir).const_add (s : ℂ))
  unfold ray
  exact h.congr_deriv (by simp)

theorem hasDerivAt_ray_s (s σ t : ℝ) : HasDerivAt (fun t : ℝ => ray (s + t) σ) 1 t := by
  have := ((((hasDerivAt_id t).const_add s).ofReal_comp).add_const ((σ : ℂ) * cdir))
  convert this using 1
  funext u; simp [ray]

theorem Jd_dirc (G : ℂ → ℂ) (R : ℝ) (ω : ℂ) (V : Set ℂ) (hV : IsOpen V) (hG : DifferentiableOn ℂ G V)
    (hseg : ∀ σ ∈ Icc ω.im R, ray (ω.re - ω.im) σ ∈ V) (hy : ω.im ≤ R) :
    HasDerivAt (fun t : ℝ => Jd G R (ω + (t : ℂ) * cdir)) (-(cdir * G ω)) 0 := by
  set s := ω.re - ω.im with hs
  have hF : ContinuousOn (fun σ : ℝ => G (ray s σ) * cdir) (Icc ω.im R) :=
    (hG.continuousOn.comp (continuous_ray s).continuousOn hseg).mul continuousOn_const
  have hint : IntervalIntegrable (fun σ : ℝ => G (ray s σ) * cdir) volume ω.im R :=
    (hF.mono (by rw [uIcc_of_le hy])).intervalIntegrable
  have hU : IsOpen (ray s ⁻¹' V) := hV.preimage (continuous_ray s)
  have hFU : ContinuousOn (fun σ : ℝ => G (ray s σ) * cdir) (ray s ⁻¹' V) :=
    (hG.continuousOn.comp (continuous_ray s).continuousOn (fun σ hσ => hσ)).mul continuousOn_const
  have hy0 : ω.im ∈ ray s ⁻¹' V := hseg _ ⟨le_rfl, hy⟩
  have hmeas := hFU.stronglyMeasurableAtFilter (μ := volume) hU ω.im hy0
  have hat : ContinuousAt (fun σ : ℝ => G (ray s σ) * cdir) ω.im :=
    (hFU.continuousAt (hU.mem_nhds hy0))
  have h1 := intervalIntegral.integral_hasDerivAt_left hint hmeas hat
  have h2 : HasDerivAt (fun u : ℝ => ∫ x in (ω.im + u)..R, G (ray s x) * cdir) (-(G (ray s ω.im) * cdir)) 0 := by
    have := HasDerivAt.comp_const_add ω.im 0 (show HasDerivAt (fun u : ℝ => ∫ x in u..R, G (ray s x) * cdir)
      (-(G (ray s ω.im) * cdir)) (ω.im + 0) by rw [add_zero]; exact h1)
    exact this
  have hfun : (fun t : ℝ => Jd G R (ω + (t : ℂ) * cdir)) =
      fun u : ℝ => ∫ x in (ω.im + u)..R, G (ray s x) * cdir := by
    funext t
    unfold Jd
    have e1 : (ω + (t : ℂ) * cdir).im = ω.im + t := by simp [cdir]
    have e2 : (ω + (t : ℂ) * cdir).re - (ω + (t : ℂ) * cdir).im = s := by simp [cdir, hs]
    rw [e2, e1]
  rw [hfun]
  rw [ray_self] at h2
  exact h2.congr_deriv (by ring)

theorem Jd_dir1 (G : ℂ → ℂ) (R : ℝ) (ω : ℂ) (V : Set ℂ) (hV : IsOpen V) (hG : DifferentiableOn ℂ G V)
    (hseg : ∀ σ ∈ Icc ω.im R, ray (ω.re - ω.im) σ ∈ V) (hy : ω.im ≤ R) :
    HasDerivAt (fun t : ℝ => Jd G R (ω + (t : ℂ))) (G (ray (ω.re - ω.im) R) - G ω) 0 := by
  set s := ω.re - ω.im with hs
  have hK : IsCompact (ray s '' Icc ω.im R) := isCompact_Icc.image (continuous_ray s)
  have hKV : ray s '' Icc ω.im R ⊆ V := by
    rintro _ ⟨σ, hσ, rfl⟩; exact hseg σ hσ
  obtain ⟨δ, hδ, hth⟩ := hK.exists_cthickening_subset_open hV hKV
  have hKc : IsCompact (cthickening δ (ray s '' Icc ω.im R)) := hK.cthickening
  have hD : ContinuousOn (deriv G) V := (hG.analyticOnNhd hV).deriv.continuousOn
  obtain ⟨C, hC⟩ := hKc.exists_bound_of_continuousOn (hD.mono hth)
  have hnear : ∀ t : ℝ, |t| < δ → ∀ σ ∈ Icc ω.im R,
      ray (s + t) σ ∈ cthickening δ (ray s '' Icc ω.im R) := by
    intro t ht σ hσ
    refine mem_cthickening_of_dist_le (ray (s + t) σ) (ray s σ) δ _ ⟨σ, hσ, rfl⟩ ?_
    rw [dist_eq_norm]
    have : ray (s + t) σ - ray s σ = (t : ℂ) := by unfold ray; push_cast; ring
    rw [this, Complex.norm_real, Real.norm_eq_abs]
    exact ht.le
  have hcont : ∀ t : ℝ, |t| < δ → ContinuousOn (fun σ : ℝ => G (ray (s + t) σ) * cdir) (Icc ω.im R) := by
    intro t ht
    refine ContinuousOn.mul ?_ continuousOn_const
    refine hG.continuousOn.comp (continuous_ray (s + t)).continuousOn (fun σ hσ => hth (hnear t ht σ hσ))
  have hcont' : ContinuousOn (fun σ : ℝ => deriv G (ray s σ) * cdir) (Icc ω.im R) :=
    ((hD.comp (continuous_ray s).continuousOn hseg)).mul continuousOn_const
  have hsub : uIoc ω.im R ⊆ Icc ω.im R := by
    rw [uIoc_of_le hy]; exact Ioc_subset_Icc_self
  have hmain := intervalIntegral.hasDerivAt_integral_of_dominated_loc_of_deriv_le (a := ω.im) (b := R)
    (μ := volume) (F := fun (t : ℝ) (σ : ℝ) => G (ray (s + t) σ) * cdir)
    (F' := fun (t : ℝ) (σ : ℝ) => deriv G (ray (s + t) σ) * cdir) (x₀ := (0 : ℝ))
    (s := Metric.ball (0 : ℝ) δ) (bound := fun _ => C * ‖cdir‖) (Metric.ball_mem_nhds 0 hδ) ?_ ?_ ?_ ?_ ?_ ?_
  · have hftc : ∫ σ in ω.im..R, deriv G (ray s σ) * cdir = G (ray s R) - G ω := by
      have := intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun σ : ℝ => G (ray s σ))
        (f' := fun σ : ℝ => deriv G (ray s σ) * cdir) (a := ω.im) (b := R) (fun σ hσ => by
          rw [uIcc_of_le hy] at hσ
          have hz := hseg σ hσ
          have hGd : HasDerivAt G (deriv G (ray s σ)) (ray s σ) := (hG.differentiableAt (hV.mem_nhds hz)).hasDerivAt
          have := hGd.scomp σ (hasDerivAt_ray_σ s σ)
          exact this.congr_deriv (by rw [smul_eq_mul, mul_comm])) (hcont'.mono (by rw [uIcc_of_le hy])).intervalIntegrable
      rw [this, ray_self]
    have hfun : (fun t : ℝ => Jd G R (ω + (t : ℂ))) = fun t : ℝ => ∫ σ in ω.im..R, G (ray (s + t) σ) * cdir := by
      funext t
      unfold Jd
      have e1 : (ω + (t : ℂ)).im = ω.im := by simp
      have e2 : (ω + (t : ℂ)).re - (ω + (t : ℂ)).im = s + t := by simp [hs]; ring
      rw [e2, e1]
    rw [hfun]
    have h0 := hmain.2
    simp only [add_zero] at h0
    rw [hftc] at h0
    exact h0
  · filter_upwards [Metric.ball_mem_nhds (0 : ℝ) hδ] with t ht
    rw [Metric.mem_ball, dist_zero_right, Real.norm_eq_abs] at ht
    exact ((hcont t ht).mono hsub).aestronglyMeasurable measurableSet_uIoc
  · have h0 := hcont 0 (by simpa using hδ)
    simp only [add_zero] at h0 ⊢
    exact (h0.mono (by rw [uIcc_of_le hy])).intervalIntegrable
  · have := hcont'
    simp only [add_zero]
    exact (this.mono hsub).aestronglyMeasurable measurableSet_uIoc
  · refine Filter.Eventually.of_forall fun σ hσ t ht => ?_
    rw [Metric.mem_ball, dist_zero_right, Real.norm_eq_abs] at ht
    have hσ' := hsub hσ
    rw [norm_mul]
    exact mul_le_mul_of_nonneg_right (hC _ (hnear t ht σ hσ')) (norm_nonneg _)
  · exact intervalIntegrable_const
  · refine Filter.Eventually.of_forall fun σ hσ t ht => ?_
    rw [Metric.mem_ball, dist_zero_right, Real.norm_eq_abs] at ht
    have hσ' := hsub hσ
    have hz : ray (s + t) σ ∈ V := hth (hnear t ht σ hσ')
    have hGd : HasDerivAt G (deriv G (ray (s + t) σ)) (ray (s + t) σ) :=
      ((hG.differentiableAt (hV.mem_nhds hz))).hasDerivAt
    have := (hGd.scomp t (hasDerivAt_ray_s s σ t))
    simpa using this.mul_const cdir

theorem Hd_dir_one (G : ℂ → ℂ) (R : ℝ) (ω : ℂ) (V : Set ℂ) (hV : IsOpen V) (hG : DifferentiableOn ℂ G V)
    (hseg : ∀ σ ∈ Icc ω.im R, ray (ω.re - ω.im) σ ∈ V) (hy : ω.im ≤ R)
    (hlc : Continuous fun σ : ℝ => G ((σ : ℂ) + (R : ℂ) * Complex.I))
    (hlint : ∀ ξ : ℝ, IntegrableOn (fun σ : ℝ => G ((σ : ℂ) + (R : ℂ) * Complex.I)) (Ioi ξ)) :
    HasDerivAt (fun t : ℝ => Hd G R (ω + (t : ℂ))) (-G ω) 0 := by
  set s := ω.re - ω.im with hs
  have hJ := Jd_dir1 G R ω V hV hG hseg hy
  have hK0 := Kd_hasDerivAt G R hlc hlint (s + 0 + R)
  have hin : HasDerivAt (fun t : ℝ => s + t + R) 1 0 := by
    simpa using ((hasDerivAt_id (0 : ℝ)).const_add s).add_const R
  have hK : HasDerivAt (fun t : ℝ => Kd G R (s + t + R)) (-G ((((s + 0 + R : ℝ)) : ℂ) + (R : ℂ) * Complex.I)) 0 := by
    refine (hK0.scomp (0 : ℝ) hin).congr_deriv ?_
    simp
  have hsum := hJ.add hK
  have hfun : (fun t : ℝ => Hd G R (ω + (t : ℂ))) = fun t : ℝ => Jd G R (ω + (t : ℂ)) + Kd G R (s + t + R) := by
    funext t
    unfold Hd
    congr 2
    simp [hs]
    ring
  rw [hfun]
  refine hsum.congr_deriv ?_
  have : ray s R = (((s + R : ℝ) : ℂ)) + (R : ℂ) * Complex.I := ray_R s R
  simp only [add_zero] at this ⊢
  rw [this]
  ring

theorem Hd_dir_c (G : ℂ → ℂ) (R : ℝ) (ω : ℂ) (V : Set ℂ) (hV : IsOpen V) (hG : DifferentiableOn ℂ G V)
    (hseg : ∀ σ ∈ Icc ω.im R, ray (ω.re - ω.im) σ ∈ V) (hy : ω.im ≤ R) :
    HasDerivAt (fun t : ℝ => Hd G R (ω + (t : ℂ) * cdir)) (-(cdir * G ω)) 0 := by
  have hJ := Jd_dirc G R ω V hV hG hseg hy
  have hfun : (fun t : ℝ => Hd G R (ω + (t : ℂ) * cdir)) =
      fun t : ℝ => Jd G R (ω + (t : ℂ) * cdir) + Kd G R (ω.re - ω.im + R) := by
    funext t
    unfold Hd
    congr 2
    simp [cdir]
  rw [hfun]
  simpa using hJ.add_const (Kd G R (ω.re - ω.im + R))

/-- **Path independence.** `Hd` is holomorphic with derivative `−G` on every open set whose points have their rays in the
open set `V` where `G` is holomorphic. -/
theorem diag_hasDerivAt (G : ℂ → ℂ) (R : ℝ) (V O : Set ℂ) (hV : IsOpen V) (hO : IsOpen O)
    (hG : DifferentiableOn ℂ G V) (hOR : ∀ ω ∈ O, ω.im ≤ R)
    (hseg : ∀ ω ∈ O, ∀ σ ∈ Icc ω.im R, ray (ω.re - ω.im) σ ∈ V)
    (hlc : Continuous fun σ : ℝ => G ((σ : ℂ) + (R : ℂ) * Complex.I))
    (hlint : ∀ ξ : ℝ, IntegrableOn (fun σ : ℝ => G ((σ : ℂ) + (R : ℂ) * Complex.I)) (Ioi ξ)) :
    ∀ ω ∈ O, HasDerivAt (Hd G R) (-G ω) ω := by
  intro ω₀ hω₀
  have hωV : ω₀ ∈ V := by
    have := hseg ω₀ hω₀ ω₀.im ⟨le_rfl, hOR ω₀ hω₀⟩
    rwa [ray_self] at this
  have hcont : ContinuousAt (fun ω => -G ω) ω₀ := (hG.continuousOn.continuousAt (hV.mem_nhds hωV)).neg
  refine cd_of_partials (Hd G R) (fun ω => -G ω) ω₀ hcont ?_ ?_
  · filter_upwards [hO.mem_nhds hω₀] with ω hω
    exact Hd_dir_one G R ω V hV hG (hseg ω hω) (hOR ω hω) hlc hlint
  · filter_upwards [hO.mem_nhds hω₀] with ω hω
    exact (Hd_dir_c G R ω V hV hG (hseg ω hω) (hOR ω hω)).congr_deriv (by ring)

end DSS.Strip

-- ===== StripDiagOp =====

/-!
# The operator of step 2 on the whole of Ω₁ (#1329, leandiag)

notes/NO_ECHO_LARGE_D.md, step 2.  From `ω` with `Im ω < R` and `Re ω − Im ω ≤ −2R` the note's path goes along `ω + tc`,
`c = 1 + i`, for the length `τ(ω) = R − Im ω` and then to the right; from every other point it goes to the right.  With
`t = Re s − Re ω` as the parameter the weight is `|e^(ω − s)| = e^(−t)` and `ds/dt` has modulus `1` or `√2`, so the
operator is leanwhole's `Tint` with the phase `g(t) = c e^(−it)` for `t < τ`, `e^(−iτ)` after.

`tauR R ω = max 0 (min (R − Im ω) (−R − Re ω))` is that length: it is continuous on the whole plane and is `R − Im ω`
exactly on the diagonal part, and `0` on `Im ω ≥ R` and on `Re ω ≥ −R`.

* `TopD_bound`, `TopD_lip`, `TopD_continuous`: the constants `(17/64)√2 < 1/2` and `(15/64)√2 < 1/2`, and continuity
  (the phase jumps at `t = τ(ω)`, which is a single `t` for each `ω`).
* `diag_fixed`: on a set `W` that is invariant under `+t` (`t ≥ 0`) and under the diagonal leg, there is one bounded
  continuous `e`, `|e| ≤ 1/2`, with `e = TopD e`; it is the limit of the Picard iterates and the only one.
-/

set_option autoImplicit false

namespace DSS.Strip

open MeasureTheory Set Filter Topology BoundedContinuousFunction
open DSS.EchoFreeContract

/-- The length of the diagonal leg of the path from `ω`. -/
noncomputable def tauR (R : ℝ) (ω : ℂ) : ℝ := max 0 (min (R - ω.im) (-R - ω.re))

theorem tauR_continuous (R : ℝ) : Continuous (tauR R) := by
  unfold tauR; fun_prop

theorem tauR_nonneg (R : ℝ) (ω : ℂ) : 0 ≤ tauR R ω := le_max_left _ _

/-- The point of the path from `ω` with the parameter `t` (`t < 0` counts as `0`). -/
noncomputable def pathPt (R : ℝ) (ω : ℂ) (t : ℝ) : ℂ :=
  ω + ((min (max t 0) (tauR R ω) : ℝ) : ℂ) * cdir + ((max (max t 0 - tauR R ω) 0 : ℝ) : ℂ)

theorem pathPt_continuous_ω (R t : ℝ) : Continuous fun ω : ℂ => pathPt R ω t := by
  unfold pathPt
  have := tauR_continuous R
  fun_prop

theorem pathPt_continuous_t (R : ℝ) (ω : ℂ) : Continuous fun t : ℝ => pathPt R ω t := by
  unfold pathPt
  fun_prop

theorem pathPt_zero (R : ℝ) (ω : ℂ) (h : tauR R ω = 0) (t : ℝ) (ht : 0 ≤ t) : pathPt R ω t = ω + (t : ℂ) := by
  unfold pathPt
  rw [h, max_eq_left ht, min_eq_right ht, sub_zero, max_eq_left ht]
  simp

/-- `W` is closed under the path: along the diagonal leg, and to the right from its end. -/
def DiagInv (R : ℝ) (W : Set ℂ) : Prop :=
  (∀ ω ∈ W, ∀ t : ℝ, 0 ≤ t → ω + (tauR R ω : ℂ) * cdir + (t : ℂ) ∈ W) ∧
    ∀ ω ∈ W, ∀ t : ℝ, 0 ≤ t → t ≤ tauR R ω → ω + (t : ℂ) * cdir ∈ W

theorem pathPt_mem (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (ω : W) (t : ℝ) : pathPt R ω.1 t ∈ W := by
  unfold pathPt
  have hτ := tauR_nonneg R ω.1
  by_cases h : max t 0 ≤ tauR R ω.1
  · rw [min_eq_left h, max_eq_right (by linarith : max t 0 - tauR R ω.1 ≤ 0)]
    simpa using hW.2 ω.1 ω.2 _ (le_max_right _ _) h
  · push Not at h
    rw [min_eq_right h.le, max_eq_left (by linarith : 0 ≤ max t 0 - tauR R ω.1)]
    exact hW.1 ω.1 ω.2 _ (by linarith)

/-- The path as a map into `W`. -/
noncomputable def pathW (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (ω : W) (t : ℝ) : W := ⟨pathPt R ω.1 t, pathPt_mem R W hW ω t⟩

theorem pathW_continuous_ω (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (t : ℝ) :
    Continuous fun ω : W => pathW R W hW ω t :=
  Continuous.subtype_mk ((pathPt_continuous_ω R t).comp continuous_subtype_val) _

theorem pathW_continuous_t (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (ω : W) :
    Continuous fun t : ℝ => pathW R W hW ω t :=
  Continuous.subtype_mk (pathPt_continuous_t R ω.1) _

/-- The phase `e^(ω − s) ds / e^(−t) dt` along the path. -/
noncomputable def gph (τ t : ℝ) : ℂ :=
  if t ≤ τ then cdir * Complex.exp (((-t : ℝ) : ℂ) * Complex.I) else Complex.exp (((-τ : ℝ) : ℂ) * Complex.I)

theorem gph_norm (τ t : ℝ) : ‖gph τ t‖ ≤ Real.sqrt 2 := by
  have h1 : (1 : ℝ) ≤ Real.sqrt 2 := by
    rw [show (1 : ℝ) = Real.sqrt 1 by simp]
    exact Real.sqrt_le_sqrt (by norm_num)
  unfold gph
  split_ifs
  · rw [norm_mul, norm_cdir, Complex.norm_exp_ofReal_mul_I, mul_one]
  · rw [Complex.norm_exp_ofReal_mul_I]; exact h1

theorem gph_measurable (τ : ℝ) : Measurable fun t : ℝ => gph τ t := by
  unfold gph
  refine Measurable.ite measurableSet_Iic ?_ measurable_const
  fun_prop

theorem gph_continuousAt {X : Type*} [TopologicalSpace X] (τ : X → ℝ) (x₀ : X) (hτ : ContinuousAt τ x₀) (t : ℝ)
    (ht : t ≠ τ x₀) : ContinuousAt (fun x => gph (τ x) t) x₀ := by
  rcases lt_or_gt_of_ne ht with h | h
  · have hev : ∀ᶠ x in 𝓝 x₀, t < τ x := hτ.eventually (lt_mem_nhds h)
    refine (continuousAt_const (y := cdir * Complex.exp (((-t : ℝ) : ℂ) * Complex.I))).congr ?_
    filter_upwards [hev] with x hx
    unfold gph
    simp only [hx.le, ↓reduceIte]
  · have hev : ∀ᶠ x in 𝓝 x₀, τ x < t := hτ.eventually (gt_mem_nhds h)
    have hc : ContinuousAt (fun x => Complex.exp (((-τ x : ℝ) : ℂ) * Complex.I)) x₀ := by
      have : ContinuousAt (fun x => ((-τ x : ℝ) : ℂ)) x₀ := Complex.continuous_ofReal.continuousAt.comp hτ.neg
      exact (Complex.continuous_exp.continuousAt).comp (this.mul continuousAt_const)
    refine hc.congr ?_
    filter_upwards [hev] with x hx
    unfold gph
    simp only [not_le.2 hx, ↓reduceIte]

/-- The operator `T` of step 2 along the note's path. -/
noncomputable def TopD (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (a1 a2 a3 : ℂ → ℂ) (u : W → ℂ) (ω : W) : ℂ :=
  Tint (fun t => a1 (pathPt R ω.1 t)) (fun t => a2 (pathPt R ω.1 t)) (fun t => a3 (pathPt R ω.1 t))
    (fun t => gph (tauR R ω.1) t) (fun t => u (pathW R W hW ω t))

theorem TopD_integrand_measurable (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (a1 a2 a3 : ℂ → ℂ) (u : W → ℂ)
    (h1 : ContinuousOn a1 W) (h2 : ContinuousOn a2 W) (h3 : ContinuousOn a3 W) (hu : Continuous u)
    (hb1 : ∀ ω ∈ W, ‖a1 ω‖ ≤ 1 / 32) (hb3 : ∀ ω ∈ W, ‖a3 ω‖ ≤ 1 / 32) (hbu : ∀ x, ‖u x‖ ≤ 1 / 2) (ω : W) :
    AEStronglyMeasurable (fun t : ℝ => ((Real.exp (-t) : ℝ) : ℂ) *
      (bfun (a1 (pathPt R ω.1 t)) (a2 (pathPt R ω.1 t)) (a3 (pathPt R ω.1 t)) (u (pathW R W hW ω t)) *
        gph (tauR R ω.1) t)) volume := by
  have hc : ∀ {f : ℂ → ℂ}, ContinuousOn f W → Continuous (fun t : ℝ => f (pathPt R ω.1 t)) := by
    intro f hf
    exact (continuousOn_iff_continuous_domRestrict.1 hf).comp (pathW_continuous_t R W hW ω)
  have hb : Continuous (fun t : ℝ => bfun (a1 (pathPt R ω.1 t)) (a2 (pathPt R ω.1 t)) (a3 (pathPt R ω.1 t))
      (u (pathW R W hW ω t))) :=
    bfun_continuous _ _ _ _ (hc h1) (hc h2) (hc h3) (hu.comp (pathW_continuous_t R W hW ω))
      (fun t => hb1 _ (pathW R W hW ω t).2) (fun t => hb3 _ (pathW R W hW ω t).2) (fun t => hbu _)
  refine Measurable.aestronglyMeasurable ?_
  exact (Complex.measurable_ofReal.comp (Real.measurable_exp.comp measurable_neg)).mul
    (hb.measurable.mul (gph_measurable _))

theorem TopD_integrable (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (a1 a2 a3 : ℂ → ℂ) (u : W → ℂ)
    (h1 : ContinuousOn a1 W) (h2 : ContinuousOn a2 W) (h3 : ContinuousOn a3 W) (hu : Continuous u)
    (hb1 : ∀ ω ∈ W, ‖a1 ω‖ ≤ 1 / 32) (hb2 : ∀ ω ∈ W, ‖a2 ω‖ ≤ 1 / 32) (hb3 : ∀ ω ∈ W, ‖a3 ω‖ ≤ 1 / 32)
    (hbu : ∀ x, ‖u x‖ ≤ 1 / 2) (ω : W) :
    IntegrableOn (fun t : ℝ => ((Real.exp (-t) : ℝ) : ℂ) *
      (bfun (a1 (pathPt R ω.1 t)) (a2 (pathPt R ω.1 t)) (a3 (pathPt R ω.1 t)) (u (pathW R W hW ω t)) *
        gph (tauR R ω.1) t)) (Ioi 0) := by
  refine Integrable.mono' ((integrableOn_exp_neg_Ioi 0).mul_const (17 / 64 * Real.sqrt 2))
    (TopD_integrand_measurable R W hW a1 a2 a3 u h1 h2 h3 hu hb1 hb3 hbu ω).restrict ?_
  refine (ae_restrict_iff' measurableSet_Ioi).2 (Filter.Eventually.of_forall fun t ht => ?_)
  have hb := bfun_bound (1 / 32) (by norm_num) le_rfl (a1 (pathPt R ω.1 t)) (a2 (pathPt R ω.1 t))
    (a3 (pathPt R ω.1 t)) (u (pathW R W hW ω t)) (hb1 _ (pathW R W hW ω t).2) (hb2 _ (pathW R W hW ω t).2)
    (hb3 _ (pathW R W hW ω t).2) (hbu _)
  rw [norm_mul, norm_mul, Complex.norm_real, Real.norm_of_nonneg (Real.exp_pos _).le]
  have hg := gph_norm (tauR R ω.1) t
  have := mul_le_mul hb hg (norm_nonneg _) (by norm_num)
  have he := Real.exp_pos (-t)
  nlinarith

theorem TopD_bound (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (a1 a2 a3 : ℂ → ℂ) (u : W → ℂ)
    (hb1 : ∀ ω ∈ W, ‖a1 ω‖ ≤ 1 / 32) (hb2 : ∀ ω ∈ W, ‖a2 ω‖ ≤ 1 / 32) (hb3 : ∀ ω ∈ W, ‖a3 ω‖ ≤ 1 / 32)
    (hbu : ∀ x, ‖u x‖ ≤ 1 / 2) (ω : W) : ‖TopD R W hW a1 a2 a3 u ω‖ ≤ 17 / 64 * Real.sqrt 2 :=
  T_ball _ _ _ _ _ (fun t _ => hb1 _ (pathW R W hW ω t).2) (fun t _ => hb2 _ (pathW R W hW ω t).2)
    (fun t _ => hb3 _ (pathW R W hW ω t).2) (fun t _ => gph_norm _ t) (fun _ _ => hbu _)

theorem TopD_lip (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (a1 a2 a3 : ℂ → ℂ) (u v : W → ℂ)
    (h1 : ContinuousOn a1 W) (h2 : ContinuousOn a2 W) (h3 : ContinuousOn a3 W) (hu : Continuous u)
    (hv : Continuous v) (hb1 : ∀ ω ∈ W, ‖a1 ω‖ ≤ 1 / 32) (hb2 : ∀ ω ∈ W, ‖a2 ω‖ ≤ 1 / 32)
    (hb3 : ∀ ω ∈ W, ‖a3 ω‖ ≤ 1 / 32) (hbu : ∀ x, ‖u x‖ ≤ 1 / 2) (hbv : ∀ x, ‖v x‖ ≤ 1 / 2) (ε : ℝ)
    (hε : 0 ≤ ε) (huv : ∀ x, ‖u x - v x‖ ≤ ε) (ω : W) :
    ‖TopD R W hW a1 a2 a3 u ω - TopD R W hW a1 a2 a3 v ω‖ ≤ 15 / 64 * Real.sqrt 2 * ε :=
  T_lip _ _ _ _ _ _ ε hε (fun t _ => hb1 _ (pathW R W hW ω t).2) (fun t _ => hb2 _ (pathW R W hW ω t).2)
    (fun t _ => hb3 _ (pathW R W hW ω t).2) (fun t _ => gph_norm _ t) (fun _ _ => hbu _) (fun _ _ => hbv _)
    (fun _ _ => huv _) (TopD_integrable R W hW a1 a2 a3 u h1 h2 h3 hu hb1 hb2 hb3 hbu ω)
    (TopD_integrable R W hW a1 a2 a3 v h1 h2 h3 hv hb1 hb2 hb3 hbv ω)

theorem TopD_continuous (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (a1 a2 a3 : ℂ → ℂ) (u : W → ℂ)
    (h1 : ContinuousOn a1 W) (h2 : ContinuousOn a2 W) (h3 : ContinuousOn a3 W) (hu : Continuous u)
    (hb1 : ∀ ω ∈ W, ‖a1 ω‖ ≤ 1 / 32) (hb2 : ∀ ω ∈ W, ‖a2 ω‖ ≤ 1 / 32) (hb3 : ∀ ω ∈ W, ‖a3 ω‖ ≤ 1 / 32)
    (hbu : ∀ x, ‖u x‖ ≤ 1 / 2) : Continuous (TopD R W hW a1 a2 a3 u) := by
  rw [continuous_iff_continuousAt]
  intro ω₀
  unfold TopD Tint
  refine ContinuousAt.neg ?_
  refine continuousAt_of_dominated (μ := volume.restrict (Ioi (0 : ℝ)))
    (F := fun (ω : W) (t : ℝ) => ((Real.exp (-t) : ℝ) : ℂ) *
      (bfun (a1 (pathPt R ω.1 t)) (a2 (pathPt R ω.1 t)) (a3 (pathPt R ω.1 t)) (u (pathW R W hW ω t)) *
        gph (tauR R ω.1) t))
    (bound := fun t => Real.exp (-t) * (17 / 64 * Real.sqrt 2)) ?_ ?_ ?_ ?_
  · exact Filter.Eventually.of_forall fun ω =>
      (TopD_integrand_measurable R W hW a1 a2 a3 u h1 h2 h3 hu hb1 hb3 hbu ω).restrict
  · refine Filter.Eventually.of_forall fun ω => ?_
    refine (ae_restrict_iff' measurableSet_Ioi).2 (Filter.Eventually.of_forall fun t ht => ?_)
    have hb := bfun_bound (1 / 32) (by norm_num) le_rfl (a1 (pathPt R ω.1 t)) (a2 (pathPt R ω.1 t))
      (a3 (pathPt R ω.1 t)) (u (pathW R W hW ω t)) (hb1 _ (pathW R W hW ω t).2) (hb2 _ (pathW R W hW ω t).2)
      (hb3 _ (pathW R W hW ω t).2) (hbu _)
    rw [norm_mul, norm_mul, Complex.norm_real, Real.norm_of_nonneg (Real.exp_pos _).le]
    have hg := gph_norm (tauR R ω.1) t
    have := mul_le_mul hb hg (norm_nonneg _) (by norm_num)
    have he := Real.exp_pos (-t)
    nlinarith
  · exact (integrableOn_exp_neg_Ioi 0).mul_const _
  · have hne : ∀ᵐ t ∂(volume.restrict (Ioi (0 : ℝ))), t ≠ tauR R ω₀.1 := by
      have h0 : (volume : Measure ℝ) {tauR R ω₀.1} = 0 := measure_singleton _
      have := measure_eq_zero_iff_ae_notMem.1 h0
      exact ae_restrict_of_ae (by filter_upwards [this] with t ht; exact ht)
    filter_upwards [hne] with t ht
    have hτc : ContinuousAt (fun ω : W => tauR R ω.1) ω₀ :=
      ((tauR_continuous R).comp continuous_subtype_val).continuousAt
    have hc : ∀ {f : ℂ → ℂ}, ContinuousOn f W → Continuous (fun ω : W => f (pathPt R ω.1 t)) := by
      intro f hf
      exact (continuousOn_iff_continuous_domRestrict.1 hf).comp (pathW_continuous_ω R W hW t)
    have hb : ContinuousAt (fun ω : W => bfun (a1 (pathPt R ω.1 t)) (a2 (pathPt R ω.1 t))
        (a3 (pathPt R ω.1 t)) (u (pathW R W hW ω t))) ω₀ :=
      (bfun_continuous _ _ _ _ (hc h1) (hc h2) (hc h3) (hu.comp (pathW_continuous_ω R W hW t))
        (fun ω => hb1 _ (pathW R W hW ω t).2) (fun ω => hb3 _ (pathW R W hW ω t).2) (fun ω => hbu _)).continuousAt
    exact continuousAt_const.mul (hb.mul (gph_continuousAt (fun ω : W => tauR R ω.1) ω₀ hτc t ht))

open Metric in
/-- The operator on the closed ball of radius `1/2` of the bounded continuous functions on `W`. -/
noncomputable def TBD (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (a1 a2 a3 : ℂ → ℂ)
    (h1 : ContinuousOn a1 W) (h2 : ContinuousOn a2 W) (h3 : ContinuousOn a3 W)
    (hb1 : ∀ ω ∈ W, ‖a1 ω‖ ≤ 1 / 32) (hb2 : ∀ ω ∈ W, ‖a2 ω‖ ≤ 1 / 32) (hb3 : ∀ ω ∈ W, ‖a3 ω‖ ≤ 1 / 32)
    (u : closedBall (0 : W →ᵇ ℂ) (1 / 2)) : closedBall (0 : W →ᵇ ℂ) (1 / 2) :=
  have hu : ∀ x, ‖u.1 x‖ ≤ 1 / 2 := fun x => (norm_coe_le_norm u.1 x).trans (mem_closedBall_zero_iff.1 u.2)
  have hbd : ∀ x, ‖TopD R W hW a1 a2 a3 u.1 x‖ ≤ 17 / 64 * Real.sqrt 2 := fun x =>
    TopD_bound R W hW a1 a2 a3 u.1 hb1 hb2 hb3 hu x
  ⟨BoundedContinuousFunction.mkOfBound
    ⟨TopD R W hW a1 a2 a3 u.1, TopD_continuous R W hW a1 a2 a3 u.1 h1 h2 h3 u.1.continuous hb1 hb2 hb3 hu⟩
    (2 * (17 / 64 * Real.sqrt 2)) (fun x y => by
      calc dist (TopD R W hW a1 a2 a3 u.1 x) (TopD R W hW a1 a2 a3 u.1 y)
          ≤ ‖TopD R W hW a1 a2 a3 u.1 x‖ + ‖TopD R W hW a1 a2 a3 u.1 y‖ := dist_le_norm_add_norm _ _
        _ ≤ 2 * (17 / 64 * Real.sqrt 2) := by linarith [hbd x, hbd y]),
    mem_closedBall_zero_iff.2 ((BoundedContinuousFunction.norm_le (by norm_num)).2 fun x => by
      have := hbd x
      have h17 := sqrt2_17
      exact (le_of_lt (lt_of_le_of_lt this h17)))⟩

theorem diag_fixed (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (a1 a2 a3 : ℂ → ℂ)
    (h1 : ContinuousOn a1 W) (h2 : ContinuousOn a2 W) (h3 : ContinuousOn a3 W)
    (hb1 : ∀ ω ∈ W, ‖a1 ω‖ ≤ 1 / 32) (hb2 : ∀ ω ∈ W, ‖a2 ω‖ ≤ 1 / 32) (hb3 : ∀ ω ∈ W, ‖a3 ω‖ ≤ 1 / 32) :
    ∃ e : W →ᵇ ℂ, ‖e‖ ≤ 1 / 2 ∧ (∀ ω, e ω = TopD R W hW a1 a2 a3 e ω) ∧
      (∀ e' : W →ᵇ ℂ, ‖e'‖ ≤ 1 / 2 → (∀ ω, e' ω = TopD R W hW a1 a2 a3 e' ω) → e' = e) ∧
      ∃ s : ℕ → (W →ᵇ ℂ), s 0 = 0 ∧ (∀ k, ‖s k‖ ≤ 1 / 2) ∧
        (∀ k ω, s (k + 1) ω = TopD R W hW a1 a2 a3 (s k) ω) ∧ Tendsto s atTop (𝓝 e) := by
  set T := TBD R W hW a1 a2 a3 h1 h2 h3 hb1 hb2 hb3 with hT
  set K : NNReal := ⟨15 / 64 * Real.sqrt 2, by positivity⟩ with hK
  have hKlt : K < 1 := by
    rw [← NNReal.coe_lt_coe, NNReal.coe_one]
    show 15 / 64 * Real.sqrt 2 < 1
    linarith [sqrt2_15]
  have hcon : ContractingWith K T := by
    refine ⟨hKlt, LipschitzWith.of_dist_le_mul fun u v => ?_⟩
    rw [Subtype.dist_eq, Subtype.dist_eq]
    refine (BoundedContinuousFunction.dist_le (by positivity)).2 fun ω => ?_
    have hu : ∀ x, ‖u.1 x‖ ≤ 1 / 2 := fun x => (norm_coe_le_norm u.1 x).trans (mem_closedBall_zero_iff.1 u.2)
    have hv : ∀ x, ‖v.1 x‖ ≤ 1 / 2 := fun x => (norm_coe_le_norm v.1 x).trans (mem_closedBall_zero_iff.1 v.2)
    have := TopD_lip R W hW a1 a2 a3 u.1 v.1 h1 h2 h3 u.1.continuous v.1.continuous hb1 hb2 hb3 hu hv
      (dist u.1 v.1) dist_nonneg (fun x => by
        rw [← dist_eq_norm]; exact BoundedContinuousFunction.dist_coe_le_dist x) ω
    rw [dist_eq_norm]
    exact this
  have : Nonempty (Metric.closedBall (0 : W →ᵇ ℂ) (1 / 2)) := ⟨⟨0, by simp⟩⟩
  have : IsClosed (Metric.closedBall (0 : W →ᵇ ℂ) (1 / 2)) := Metric.isClosed_closedBall
  have : CompleteSpace (Metric.closedBall (0 : W →ᵇ ℂ) (1 / 2)) := IsClosed.completeSpace_coe
  set x := ContractingWith.fixedPoint T hcon with hx
  have hfix : T x = x := ContractingWith.fixedPoint_isFixedPt hcon
  have hfix' : ∀ ω, x.1 ω = TopD R W hW a1 a2 a3 x.1 ω := fun ω => by
    have := congrArg (fun y : Metric.closedBall (0 : W →ᵇ ℂ) (1 / 2) => y.1 ω) hfix
    exact this.symm
  refine ⟨x.1, mem_closedBall_zero_iff.1 x.2, hfix', ?_, ?_⟩
  · intro e' he' hfe'
    have : T ⟨e', mem_closedBall_zero_iff.2 he'⟩ = ⟨e', mem_closedBall_zero_iff.2 he'⟩ := by
      apply Subtype.ext
      apply BoundedContinuousFunction.ext
      intro ω
      exact (hfe' ω).symm
    have := ContractingWith.fixedPoint_unique hcon this
    exact congrArg Subtype.val this
  · refine ⟨fun k => (T^[k] ⟨0, by simp⟩).1, rfl, fun k => mem_closedBall_zero_iff.1 (T^[k] ⟨0, by simp⟩).2,
      fun k ω => ?_, ?_⟩
    · show (T^[k + 1] ⟨0, by simp⟩).1 ω = _
      rw [Function.iterate_succ_apply']
      rfl
    · exact (continuous_subtype_val.tendsto x).comp (hcon.tendsto_iterate_fixedPoint ⟨0, by simp⟩)

theorem diag_real (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (a1 a2 a3 : ℂ → ℂ)
    (h1 : ContinuousOn a1 W) (h2 : ContinuousOn a2 W) (h3 : ContinuousOn a3 W)
    (hb1 : ∀ ω ∈ W, ‖a1 ω‖ ≤ 1 / 32) (hb2 : ∀ ω ∈ W, ‖a2 ω‖ ≤ 1 / 32) (hb3 : ∀ ω ∈ W, ‖a3 ω‖ ≤ 1 / 32)
    (c : ℝ) (hτ : ∀ ω ∈ W, ω.im = c → tauR R ω = 0) (hr1 : ∀ ω ∈ W, ω.im = c → (a1 ω).im = 0)
    (hr2 : ∀ ω ∈ W, ω.im = c → (a2 ω).im = 0) (hr3 : ∀ ω ∈ W, ω.im = c → (a3 ω).im = 0)
    (e : W →ᵇ ℂ) (hn : ‖e‖ ≤ 1 / 2) (hfix : ∀ ω, e ω = TopD R W hW a1 a2 a3 e ω) :
    ∀ ω : W, ω.1.im = c → (e ω).im = 0 := by
  obtain ⟨e0, hn0, hf0, huniq, s, hs0, hsb, hs, hlim⟩ := diag_fixed R W hW a1 a2 a3 h1 h2 h3 hb1 hb2 hb3
  have he : e = e0 := huniq e hn hfix
  subst he
  have hreal : ∀ k, ∀ ω : W, ω.1.im = c → (s k ω).im = 0 := by
    intro k
    induction k with
    | zero => intro ω _; rw [hs0]; simp
    | succ k ih =>
      intro ω hω
      rw [hs k ω]
      have hτω := hτ ω.1 ω.2 hω
      have hline : ∀ t : ℝ, 0 ≤ t → (pathW R W hW ω t).1.im = c := by
        intro t ht
        show (pathPt R ω.1 t).im = c
        rw [pathPt_zero R ω.1 hτω t ht]
        simp [hω]
      have hconj : (starRingEnd ℂ) (TopD R W hW a1 a2 a3 (s k) ω) = TopD R W hW a1 a2 a3 (s k) ω := by
        unfold TopD Tint
        rw [map_neg, ← integral_conj (𝕜 := ℂ) (μ := volume.restrict (Ioi (0 : ℝ)))]
        congr 1
        refine setIntegral_congr_fun (measurableSet_Ioi (a := (0 : ℝ))) (fun t ht => ?_)
        have ht0 : 0 ≤ t := le_of_lt ht
        have hg : gph (tauR R ω.1) t = 1 := by
          unfold gph
          rw [hτω]; simp only [not_le.2 (show (0 : ℝ) < t from ht), ↓reduceIte]
          simp
        have hpm := (pathW R W hW ω t).2
        have e1 : (starRingEnd ℂ) (a1 (pathPt R ω.1 t)) = a1 (pathPt R ω.1 t) :=
          Complex.conj_eq_iff_im.2 (hr1 _ hpm (hline t ht0))
        have e2 : (starRingEnd ℂ) (a2 (pathPt R ω.1 t)) = a2 (pathPt R ω.1 t) :=
          Complex.conj_eq_iff_im.2 (hr2 _ hpm (hline t ht0))
        have e3 : (starRingEnd ℂ) (a3 (pathPt R ω.1 t)) = a3 (pathPt R ω.1 t) :=
          Complex.conj_eq_iff_im.2 (hr3 _ hpm (hline t ht0))
        have e4 : (starRingEnd ℂ) (s k (pathW R W hW ω t)) = s k (pathW R W hW ω t) :=
          Complex.conj_eq_iff_im.2 (ih _ (hline t ht0))
        simp only [map_mul, bfun_conj, e1, e2, e3, e4, hg, map_one, Complex.conj_ofReal]
      exact Complex.conj_eq_iff_im.1 hconj
  intro ω hω
  have hu : TendstoUniformly (fun k => ⇑(s k)) ⇑e atTop :=
    BoundedContinuousFunction.tendsto_iff_tendstoUniformly.1 hlim
  have hpt : Tendsto (fun k => (s k ω).im) atTop (𝓝 (e ω).im) :=
    (Complex.continuous_im.tendsto _).comp (hu.tendsto_at ω)
  exact tendsto_nhds_unique hpt (tendsto_const_nhds.congr (fun k => (hreal k ω hω).symm))

end DSS.Strip

-- ===== StripDiagHolo =====

/-!
# The operator of step 2 on the whole of Ω₁ preserves holomorphy (#1329, leandiag)

`OmD R m l` is the part of the closed strip `−m ≤ Im ω ≤ l` that the note calls Ω₁: `Im ω ≥ R`, or `Re ω − Im ω ≤ −2R`,
or `0 ≤ Im ω ≤ R` and `Re ω ≥ R`.  `OiD R m l` is its open core, `UhorD` the part with horizontal rays and `OcdD` the open
diagonal part.

* `diagInv_OmD`: `OmD` is closed under the note's path (`DiagInv`).
* `TopD_eq_horizontal`: on `UhorD` the operator is `−∫ e^(−t) B(ω + t) dt`.
* `TopD_eq_Hd`: on the diagonal part it is `−e^ω Hd ω` for `G = e^(−z) B(z)`.
* `TopD_holo`: `TopD u` is holomorphic on `OiD` if `u` is: on `UhorD` by differentiation under the integral, on `OcdD`
  by `diag_hasDerivAt` (the Cauchy–Riemann equations), across the line `Im ω = R` by `glue_horizontal`.
-/

set_option autoImplicit false

namespace DSS.Strip

open MeasureTheory Set Filter Topology BoundedContinuousFunction
open DSS.EchoFreeContract
open scoped Interval

/-- Ω₁ in the closed strip `−m ≤ Im ω ≤ l`. -/
def OmD (R m l : ℝ) : Set ℂ :=
  {ω | -m ≤ ω.im ∧ ω.im ≤ l ∧ (R ≤ ω.im ∨ ω.re - ω.im ≤ -2 * R ∨ (0 ≤ ω.im ∧ R ≤ ω.re))}

/-- The open core of Ω₁. -/
def OiD (R m l : ℝ) : Set ℂ :=
  {ω | -m < ω.im ∧ ω.im < l ∧ (R < ω.im ∨ ω.re - ω.im < -2 * R ∨ (0 < ω.im ∧ R < ω.re))}

/-- The part of the interior that horizontal rays reach. -/
def UhorD (R l : ℝ) : Set ℂ := {ω | 0 < ω.im ∧ ω.im < l ∧ (R < ω.im ∨ R < ω.re)}

/-- The open diagonal part below the line `Im ω = R`. -/
def OcdD (R m : ℝ) : Set ℂ := {ω | -m < ω.im ∧ ω.im < R ∧ ω.re - ω.im < -2 * R}

theorem OiD_isOpen (R m l : ℝ) : IsOpen (OiD R m l) := by
  unfold OiD
  simp only [ofPred_and, ofPred_or]
  refine (isOpen_lt continuous_const Complex.continuous_im).inter
    ((isOpen_lt Complex.continuous_im continuous_const).inter
      ((isOpen_lt continuous_const Complex.continuous_im).union
        ((isOpen_lt (Complex.continuous_re.sub Complex.continuous_im) continuous_const).union
          ((isOpen_lt continuous_const Complex.continuous_im).inter
            (isOpen_lt continuous_const Complex.continuous_re)))))

theorem UhorD_isOpen (R l : ℝ) : IsOpen (UhorD R l) := by
  unfold UhorD
  simp only [ofPred_and, ofPred_or]
  refine (isOpen_lt continuous_const Complex.continuous_im).inter
    ((isOpen_lt Complex.continuous_im continuous_const).inter
      ((isOpen_lt continuous_const Complex.continuous_im).union
        (isOpen_lt continuous_const Complex.continuous_re)))

theorem OcdD_isOpen (R m : ℝ) : IsOpen (OcdD R m) := by
  unfold OcdD
  simp only [ofPred_and]
  exact (isOpen_lt continuous_const Complex.continuous_im).inter
    ((isOpen_lt Complex.continuous_im continuous_const).inter
      (isOpen_lt (Complex.continuous_re.sub Complex.continuous_im) continuous_const))

theorem OiD_subset (R m l : ℝ) : OiD R m l ⊆ OmD R m l := by
  rintro ω ⟨h1, h2, h3 | h3 | h3⟩
  · exact ⟨h1.le, h2.le, Or.inl h3.le⟩
  · exact ⟨h1.le, h2.le, Or.inr (Or.inl h3.le)⟩
  · exact ⟨h1.le, h2.le, Or.inr (Or.inr ⟨h3.1.le, h3.2.le⟩)⟩

theorem UhorD_subset (R m l : ℝ) (hm : 0 ≤ m) : UhorD R l ⊆ OiD R m l := by
  rintro ω ⟨h1, h2, h3 | h3⟩
  · exact ⟨by linarith, h2, Or.inl h3⟩
  · exact ⟨by linarith, h2, Or.inr (Or.inr ⟨h1, h3⟩)⟩

theorem OcdD_subset (R m l : ℝ) (hRl : R ≤ l) : OcdD R m ⊆ OiD R m l := by
  rintro ω ⟨h1, h2, h3⟩
  exact ⟨h1, by linarith, Or.inr (Or.inl h3)⟩

theorem OiD_cases (R m l : ℝ) (hR : 0 < R) (_hRl : R < l) {ω : ℂ} (hω : ω ∈ OiD R m l) :
    ω ∈ UhorD R l ∨ ω ∈ OcdD R m ∨ (ω.im = R ∧ ω.re - ω.im < -2 * R) := by
  obtain ⟨h1, h2, h3 | h3 | h3⟩ := hω
  · exact Or.inl ⟨by linarith, h2, Or.inl h3⟩
  · rcases lt_trichotomy ω.im R with h | h | h
    · exact Or.inr (Or.inl ⟨h1, h, h3⟩)
    · exact Or.inr (Or.inr ⟨h, h3⟩)
    · exact Or.inl ⟨by linarith, h2, Or.inl h⟩
  · exact Or.inl ⟨h3.1, h2, Or.inr h3.2⟩

theorem tauR_cases (R : ℝ) (hR : 0 < R) (m l : ℝ) {ω : ℂ} (hω : ω ∈ OmD R m l) :
    (tauR R ω = 0 ∧ (R ≤ ω.im ∨ (0 ≤ ω.im ∧ R ≤ ω.re))) ∨
      (ω.im < R ∧ ω.re - ω.im ≤ -2 * R ∧ tauR R ω = R - ω.im) := by
  obtain ⟨h1, h2, h3⟩ := hω
  by_cases hy : R ≤ ω.im
  · left
    refine ⟨?_, Or.inl hy⟩
    unfold tauR
    exact max_eq_left ((min_le_left _ _).trans (by linarith))
  · push Not at hy
    by_cases hx : -R ≤ ω.re
    · left
      have hd : ¬ (ω.re - ω.im ≤ -2 * R) := by intro h; linarith
      have hh : 0 ≤ ω.im ∧ R ≤ ω.re := by
        rcases h3 with h | h | h
        · exact absurd h (not_le.2 hy)
        · exact absurd h hd
        · exact h
      refine ⟨?_, Or.inr hh⟩
      unfold tauR
      exact max_eq_left ((min_le_right _ _).trans (by linarith))
    · right
      push Not at hx
      have hd : ω.re - ω.im ≤ -2 * R := by
        rcases h3 with h | h | h
        · exact absurd h (not_le.2 hy)
        · exact h
        · exfalso; linarith [h.2]
      refine ⟨hy, hd, ?_⟩
      unfold tauR
      rw [min_eq_left (by linarith), max_eq_right (by linarith)]

theorem diagInv_OmD (R m l : ℝ) (hR : 0 < R) (hRl : R ≤ l) (hm : 0 ≤ m) : DiagInv R (OmD R m l) := by
  refine ⟨fun ω hω t ht => ?_, fun ω hω t ht0 ht => ?_⟩
  · rcases tauR_cases R hR m l hω with ⟨hτ, hh⟩ | ⟨hy, hd, hτ⟩
    · obtain ⟨h1, h2, -⟩ := hω
      rw [hτ]
      have hre : (ω + ((0 : ℝ) : ℂ) * cdir + (t : ℂ)).re = ω.re + t := by simp
      have him : (ω + ((0 : ℝ) : ℂ) * cdir + (t : ℂ)).im = ω.im := by simp
      refine ⟨by rw [him]; exact h1, by rw [him]; exact h2, ?_⟩
      rcases hh with h | h
      · exact Or.inl (by rw [him]; exact h)
      · exact Or.inr (Or.inr ⟨by rw [him]; exact h.1, by rw [hre]; linarith [h.2]⟩)
    · obtain ⟨h1, h2, -⟩ := hω
      rw [hτ]
      refine ⟨?_, ?_, Or.inl ?_⟩ <;> simp [cdir] <;> linarith
  · rcases tauR_cases R hR m l hω with ⟨hτ, hh⟩ | ⟨hy, hd, hτ⟩
    · have : t = 0 := le_antisymm (by linarith) ht0
      subst this
      simpa using hω
    · obtain ⟨h1, h2, -⟩ := hω
      rw [hτ] at ht
      refine ⟨?_, ?_, Or.inr (Or.inl ?_)⟩ <;> simp [cdir] <;> linarith

theorem integral_Ioi_shift (f : ℝ → ℂ) (a d : ℝ) :
    ∫ x in Ioi a, f (x + d) = ∫ x in Ioi (a + d), f x := by
  have := (measurePreserving_add_right volume d).setIntegral_preimage_emb (measurableEmbedding_addRight d) f
    (Ioi (a + d))
  rw [preimage_add_const_Ioi, add_sub_cancel_right] at this
  exact this

theorem TopD_eq_horizontal (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (a1 a2 a3 : ℂ → ℂ) (u : W → ℂ) (ω : ℂ)
    (hω : ω ∈ W) (hτ : tauR R ω = 0) :
    TopD R W hW a1 a2 a3 u ⟨ω, hω⟩ = -∫ t in Ioi (0 : ℝ), ((Real.exp (-t) : ℝ) : ℂ) *
      bfun (a1 (ω + t)) (a2 (ω + t)) (a3 (ω + t)) (extW W u (ω + t)) := by
  unfold TopD Tint
  congr 1
  refine setIntegral_congr_fun measurableSet_Ioi (fun t ht => ?_)
  have ht0 : 0 ≤ t := le_of_lt ht
  have hp := pathPt_zero R ω hτ t ht0
  have hW' : ω + (t : ℂ) ∈ W := by rw [← hp]; exact pathPt_mem R W hW ⟨ω, hω⟩ t
  have hpw : pathW R W hW ⟨ω, hω⟩ t = ⟨ω + (t : ℂ), hW'⟩ := Subtype.ext hp
  have hg : gph (tauR R ω) t = 1 := by
    unfold gph
    rw [hτ]; simp only [not_le.2 (show (0 : ℝ) < t from ht), ↓reduceIte]
    simp
  simp only [hp, hpw, hg, mul_one, extW, hW', dite_true]

theorem exp_neg_cdir (t : ℝ) :
    Complex.exp (-((t : ℂ) * cdir)) = ((Real.exp (-t) : ℝ) : ℂ) * Complex.exp (((-t : ℝ) : ℂ) * Complex.I) := by
  rw [Complex.ofReal_exp, ← Complex.exp_add]
  congr 1
  unfold cdir
  push_cast
  ring

/-- On the diagonal part the operator is `−e^ω` times the integral along the path. -/
theorem TopD_eq_Hd (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (a1 a2 a3 : ℂ → ℂ) (u : W → ℂ)
    (h1 : ContinuousOn a1 W) (h2 : ContinuousOn a2 W) (h3 : ContinuousOn a3 W) (hu : Continuous u)
    (hb1 : ∀ ω ∈ W, ‖a1 ω‖ ≤ 1 / 32) (hb2 : ∀ ω ∈ W, ‖a2 ω‖ ≤ 1 / 32) (hb3 : ∀ ω ∈ W, ‖a3 ω‖ ≤ 1 / 32)
    (hbu : ∀ x, ‖u x‖ ≤ 1 / 2) (ω : ℂ) (hω : ω ∈ W) (hy : ω.im ≤ R) (hτ : tauR R ω = R - ω.im) :
    TopD R W hW a1 a2 a3 u ⟨ω, hω⟩ = -(Complex.exp ω * Hd (fun z => Complex.exp (-z) *
      bfun (a1 z) (a2 z) (a3 z) (extW W u z)) R ω) := by
  set τ : ℝ := R - ω.im with hτdef
  set s : ℝ := ω.re - ω.im with hsdef
  set Bf : ℂ → ℂ := fun z => bfun (a1 z) (a2 z) (a3 z) (extW W u z) with hBf
  set G : ℂ → ℂ := fun z => Complex.exp (-z) * Bf z with hG
  have hτ0 : 0 ≤ τ := by rw [hτdef]; linarith
  have hB : ∀ t : ℝ, bfun (a1 (pathPt R ω t)) (a2 (pathPt R ω t)) (a3 (pathPt R ω t))
      (u (pathW R W hW ⟨ω, hω⟩ t)) = Bf (pathPt R ω t) := by
    intro t
    have hm := pathPt_mem R W hW ⟨ω, hω⟩ t
    simp only [hBf, extW, hm, ↓reduceDIte]
    rfl
  set Φ : ℝ → ℂ := fun t => ((Real.exp (-t) : ℝ) : ℂ) * (Bf (pathPt R ω t) * gph τ t) with hΦ
  have hTop : TopD R W hW a1 a2 a3 u ⟨ω, hω⟩ = -∫ t in Ioi (0 : ℝ), Φ t := by
    unfold TopD Tint
    simp only [hτ, hB, hΦ]
  have hΦint : IntegrableOn Φ (Ioi 0) := by
    have := TopD_integrable R W hW a1 a2 a3 u h1 h2 h3 hu hb1 hb2 hb3 hbu ⟨ω, hω⟩
    simp only [hτ, hB] at this
    exact this
  have hsplit : ∫ t in Ioi (0 : ℝ), Φ t = (∫ t in (0 : ℝ)..τ, Φ t) + ∫ t in Ioi τ, Φ t :=
    (intervalIntegral.integral_interval_add_Ioi hΦint (hΦint.mono_set (Ioi_subset_Ioi hτ0))).symm
  have hpath1 : ∀ t : ℝ, 0 ≤ t → t ≤ τ → pathPt R ω t = ω + (t : ℂ) * cdir := by
    intro t ht0 ht1
    unfold pathPt
    rw [hτ, max_eq_left ht0, min_eq_left ht1, max_eq_right (by linarith)]
    simp
  have hpath2 : ∀ t : ℝ, τ < t → pathPt R ω t = ω + (τ : ℂ) * cdir + ((t - τ : ℝ) : ℂ) := by
    intro t ht
    unfold pathPt
    rw [hτ, max_eq_left (by linarith), min_eq_right ht.le, max_eq_left (by linarith)]
  have hray : ∀ t : ℝ, ray s (ω.im + t) = ω + (t : ℂ) * cdir := by
    intro t
    apply Complex.ext <;> simp [ray_re, ray_im, cdir, hsdef] <;> ring
  -- the part along the ray
  have hJ : (∫ t in (0 : ℝ)..τ, Φ t) = Complex.exp ω * Jd G R ω := by
    have hsh := intervalIntegral.integral_comp_add_left (fun σ : ℝ => G (ray s σ) * cdir) (a := 0) (b := τ) ω.im
    have e1 : ω.im + τ = R := by rw [hτdef]; ring
    rw [add_zero, e1] at hsh
    calc (∫ t in (0 : ℝ)..τ, Φ t) = ∫ t in (0 : ℝ)..τ, Complex.exp ω * (G (ray s (ω.im + t)) * cdir) := by
          refine intervalIntegral.integral_congr (fun t ht => ?_)
          rw [uIcc_of_le hτ0] at ht
          have hp := hpath1 t ht.1 ht.2
          have hg : gph τ t = cdir * Complex.exp (((-t : ℝ) : ℂ) * Complex.I) := by
            unfold gph; simp only [ht.2, ↓reduceIte]
          have e : Complex.exp ω * Complex.exp (-(ω + (t : ℂ) * cdir)) =
              ((Real.exp (-t) : ℝ) : ℂ) * Complex.exp (((-t : ℝ) : ℂ) * Complex.I) := by
            rw [← Complex.exp_add, ← exp_neg_cdir]; congr 1; ring
          simp only [hΦ, hG, hp, hg, hray]
          linear_combination (Bf (ω + (t : ℂ) * cdir) * cdir) * (-e)
      _ = Complex.exp ω * ∫ t in (0 : ℝ)..τ, G (ray s (ω.im + t)) * cdir := intervalIntegral.integral_const_mul _ _
      _ = Complex.exp ω * Jd G R ω := by
          rw [hsh]; rfl
  -- the tail
  have hK : (∫ t in Ioi τ, Φ t) = Complex.exp ω * Kd G R (s + R) := by
    have hsh := integral_Ioi_shift (fun σ : ℝ => G ((σ : ℂ) + (R : ℂ) * Complex.I)) τ (s + R - τ)
    have e1 : τ + (s + R - τ) = s + R := by ring
    rw [e1] at hsh
    calc (∫ t in Ioi τ, Φ t) = ∫ t in Ioi τ, Complex.exp ω *
          G (((t + (s + R - τ) : ℝ) : ℂ) + (R : ℂ) * Complex.I) := by
          refine setIntegral_congr_fun measurableSet_Ioi (fun t ht => ?_)
          have ht' : τ < t := ht
          have hp := hpath2 t ht'
          have hg : gph τ t = Complex.exp (((-τ : ℝ) : ℂ) * Complex.I) := by
            unfold gph; simp only [not_le.2 ht', ↓reduceIte]
          have hq : (((t + (s + R - τ) : ℝ) : ℂ) + (R : ℂ) * Complex.I) = ω + (τ : ℂ) * cdir + ((t - τ : ℝ) : ℂ) := by
            apply Complex.ext <;> simp [cdir, hτdef, hsdef] <;> ring
          have e : Complex.exp ω * Complex.exp (-(ω + (τ : ℂ) * cdir + ((t - τ : ℝ) : ℂ))) =
              ((Real.exp (-t) : ℝ) : ℂ) * Complex.exp (((-τ : ℝ) : ℂ) * Complex.I) := by
            rw [← Complex.exp_add, Complex.ofReal_exp, ← Complex.exp_add]; congr 1
            unfold cdir; push_cast; ring
          simp only [hΦ, hG, hp, hg, hq]
          linear_combination (Bf (ω + (τ : ℂ) * cdir + ((t - τ : ℝ) : ℂ))) * (-e)
      _ = Complex.exp ω * ∫ t in Ioi τ, G (((t + (s + R - τ) : ℝ) : ℂ) + (R : ℂ) * Complex.I) :=
          integral_const_mul _ _
      _ = Complex.exp ω * Kd G R (s + R) := by
          rw [show (∫ t in Ioi τ, G (((t + (s + R - τ) : ℝ) : ℂ) + (R : ℂ) * Complex.I)) =
            ∫ t in Ioi τ, (fun σ : ℝ => G ((σ : ℂ) + (R : ℂ) * Complex.I)) (t + (s + R - τ)) from rfl, hsh]
          rfl
  rw [hTop, hsplit, hJ, hK]
  unfold Hd
  ring

theorem tauR_zero_of_hor (R l : ℝ) (hR : 0 < R) {ω : ℂ} (hω : ω ∈ UhorD R l) : tauR R ω = 0 := by
  obtain ⟨-, -, h | h⟩ := hω
  · unfold tauR; exact max_eq_left ((min_le_left _ _).trans (by linarith))
  · unfold tauR; exact max_eq_left ((min_le_right _ _).trans (by linarith))

theorem extW_of_mem (W : Set ℂ) (u : W → ℂ) (z : ℂ) (hz : z ∈ W) : extW W u z = u ⟨z, hz⟩ := by
  simp [extW, hz]

theorem extW_continuousOn (W : Set ℂ) (u : W → ℂ) (hu : Continuous u) : ContinuousOn (extW W u) W := by
  rw [continuousOn_iff_continuous_domRestrict]
  have : W.domRestrict (extW W u) = u := by
    funext ⟨z, hz⟩
    simp [extW, hz]
  rw [this]; exact hu

theorem extW_norm (W : Set ℂ) (u : W → ℂ) (c : ℝ) (hbu : ∀ x, ‖u x‖ ≤ c) (hc : 0 ≤ c) (z : ℂ) :
    ‖extW W u z‖ ≤ c := by
  unfold extW
  split_ifs with h
  · exact hbu _
  · simpa using hc

theorem G_differentiableOn (R m l : ℝ) (a1 a2 a3 : ℂ → ℂ)
    (d1 : DifferentiableOn ℂ a1 (OiD R m l)) (d2 : DifferentiableOn ℂ a2 (OiD R m l))
    (d3 : DifferentiableOn ℂ a3 (OiD R m l)) (hb1 : ∀ ω ∈ OmD R m l, ‖a1 ω‖ ≤ 1 / 32)
    (hb3 : ∀ ω ∈ OmD R m l, ‖a3 ω‖ ≤ 1 / 32) (f : ℂ → ℂ) (df : DifferentiableOn ℂ f (OiD R m l))
    (hbf : ∀ z ∈ OiD R m l, ‖f z‖ ≤ 1 / 2) :
    DifferentiableOn ℂ (fun z => Complex.exp (-z) * bfun (a1 z) (a2 z) (a3 z) (f z)) (OiD R m l) := by
  have hB := bfun_differentiableOn (OiD R m l) a1 a2 a3 f d1 d2 d3 df
    (fun z hz => hb1 z (OiD_subset R m l hz)) (fun z hz => hb3 z (OiD_subset R m l hz)) hbf
  exact (differentiableOn_id.neg.cexp).mul hB

theorem tauR_Ocd (R m : ℝ) (_hR : 0 < R) {ω : ℂ} (hω : ω ∈ OcdD R m) : tauR R ω = R - ω.im := by
  obtain ⟨-, h2, h3⟩ := hω
  unfold tauR
  rw [min_eq_left (by linarith), max_eq_right (by linarith)]

theorem bfun_bound_17 (a1 a2 a3 e : ℂ) (h1 : ‖a1‖ ≤ 1 / 32) (h2 : ‖a2‖ ≤ 1 / 32) (h3 : ‖a3‖ ≤ 1 / 32)
    (he : ‖e‖ ≤ 1 / 2) : ‖bfun a1 a2 a3 e‖ ≤ 17 / 64 := by
  have := bfun_bound (1 / 32) (by norm_num) le_rfl a1 a2 a3 e h1 h2 h3 he
  linarith

theorem Bf_continuousOn (R m l : ℝ) (a1 a2 a3 : ℂ → ℂ) (h1 : ContinuousOn a1 (OmD R m l))
    (h2 : ContinuousOn a2 (OmD R m l)) (h3 : ContinuousOn a3 (OmD R m l))
    (hb1 : ∀ ω ∈ OmD R m l, ‖a1 ω‖ ≤ 1 / 32) (hb3 : ∀ ω ∈ OmD R m l, ‖a3 ω‖ ≤ 1 / 32)
    (u : OmD R m l → ℂ) (hu : Continuous u) (hbu : ∀ x, ‖u x‖ ≤ 1 / 2) :
    ContinuousOn (fun z => bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) u z)) (OmD R m l) := by
  have hext : (fun x : (OmD R m l) => extW (OmD R m l) u x.1) = u := funext fun x => by simp [extW, x.2]
  have hc : ∀ {f : ℂ → ℂ}, ContinuousOn f (OmD R m l) → Continuous (fun x : (OmD R m l) => f x.1) := fun hf =>
    continuousOn_iff_continuous_domRestrict.1 hf
  have hBc : Continuous (fun x : (OmD R m l) => bfun (a1 x.1) (a2 x.1) (a3 x.1) (extW (OmD R m l) u x.1)) := by
    refine bfun_continuous (X := (OmD R m l)) _ _ _ _ (hc h1) (hc h2) (hc h3) ?_ (fun x => hb1 _ x.2) (fun x => hb3 _ x.2)
      (fun x => ?_)
    · rw [hext]; exact hu
    · rw [show extW (OmD R m l) u x.1 = u x by simp [extW, x.2] ]; exact hbu x
  exact continuousOn_iff_continuous_domRestrict.2 hBc

theorem G_line (R m l : ℝ) (hR : 0 < R) (hRl : R < l) (hm : 0 ≤ m) (_hW : DiagInv R (OmD R m l))
    (a1 a2 a3 : ℂ → ℂ) (h1 : ContinuousOn a1 (OmD R m l)) (h2 : ContinuousOn a2 (OmD R m l))
    (h3 : ContinuousOn a3 (OmD R m l)) (hb1 : ∀ ω ∈ OmD R m l, ‖a1 ω‖ ≤ 1 / 32)
    (hb2 : ∀ ω ∈ OmD R m l, ‖a2 ω‖ ≤ 1 / 32) (hb3 : ∀ ω ∈ OmD R m l, ‖a3 ω‖ ≤ 1 / 32)
    (u : OmD R m l → ℂ) (hu : Continuous u) (hbu : ∀ x, ‖u x‖ ≤ 1 / 2) :
    (Continuous fun σ : ℝ => (fun z : ℂ => Complex.exp (-z) *
      bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) u z)) ((σ : ℂ) + (R : ℂ) * Complex.I)) ∧
    ∀ ξ : ℝ, IntegrableOn (fun σ : ℝ => (fun z : ℂ => Complex.exp (-z) *
      bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) u z)) ((σ : ℂ) + (R : ℂ) * Complex.I)) (Ioi ξ) := by
  have hline : ∀ σ : ℝ, (σ : ℂ) + (R : ℂ) * Complex.I ∈ (OmD R m l) := by
    intro σ
    refine ⟨?_, ?_, Or.inl ?_⟩ <;> simp <;> linarith
  have hBW : ContinuousOn (fun z => bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) u z)) (OmD R m l) :=
    Bf_continuousOn R m l a1 a2 a3 h1 h2 h3 hb1 hb3 u hu hbu
  have hGW : ContinuousOn (fun z : ℂ => Complex.exp (-z) * bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) u z)) (OmD R m l) :=
    (Complex.continuous_exp.comp continuous_neg).continuousOn.mul hBW
  have hcont : Continuous fun σ : ℝ => (fun z : ℂ => Complex.exp (-z) *
      bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) u z)) ((σ : ℂ) + (R : ℂ) * Complex.I) :=
    hGW.comp_continuous (by fun_prop) hline
  refine ⟨hcont, fun ξ => ?_⟩
  refine Integrable.mono' ((integrableOn_exp_neg_Ioi ξ).mul_const (17 / 64 : ℝ)) hcont.aestronglyMeasurable.restrict ?_
  refine (ae_restrict_iff' measurableSet_Ioi).2 (Filter.Eventually.of_forall fun σ _ => ?_)
  have hz := hline σ
  have hb := bfun_bound_17 _ _ _ _ (hb1 _ hz) (hb2 _ hz) (hb3 _ hz) (extW_norm (OmD R m l) u (1 / 2) hbu (by norm_num) ((σ : ℂ) + (R : ℂ) * Complex.I))
  simp only [norm_mul, Complex.norm_exp, Complex.neg_re, Complex.add_re, Complex.ofReal_re, Complex.mul_re,
    Complex.I_re, Complex.ofReal_im, Complex.I_im]
  have := Real.exp_pos (-σ)
  have h0 : Real.exp (-(σ + (R * 0 - 0 * 1))) = Real.exp (-σ) := by simp
  rw [h0]
  nlinarith [norm_nonneg (bfun (a1 ((σ : ℂ) + (R : ℂ) * Complex.I)) (a2 ((σ : ℂ) + (R : ℂ) * Complex.I))
    (a3 ((σ : ℂ) + (R : ℂ) * Complex.I)) (extW (OmD R m l) u ((σ : ℂ) + (R : ℂ) * Complex.I)))]

theorem extW_TopD_eq (R : ℝ) (W : Set ℂ) (hW : DiagInv R W) (a1 a2 a3 : ℂ → ℂ) (u : W → ℂ) {ω : ℂ} (hω : ω ∈ W) :
    extW W (TopD R W hW a1 a2 a3 u) ω = TopD R W hW a1 a2 a3 u ⟨ω, hω⟩ := by
  simp [extW, hω]

theorem TopD_holo (R m l : ℝ) (hR : 0 < R) (hRl : R < l) (hm : 0 ≤ m) (hW : DiagInv R (OmD R m l))
    (a1 a2 a3 : ℂ → ℂ) (h1 : ContinuousOn a1 (OmD R m l)) (h2 : ContinuousOn a2 (OmD R m l))
    (h3 : ContinuousOn a3 (OmD R m l)) (d1 : DifferentiableOn ℂ a1 (OiD R m l))
    (d2 : DifferentiableOn ℂ a2 (OiD R m l)) (d3 : DifferentiableOn ℂ a3 (OiD R m l))
    (hb1 : ∀ ω ∈ OmD R m l, ‖a1 ω‖ ≤ 1 / 32) (hb2 : ∀ ω ∈ OmD R m l, ‖a2 ω‖ ≤ 1 / 32)
    (hb3 : ∀ ω ∈ OmD R m l, ‖a3 ω‖ ≤ 1 / 32) (u : OmD R m l → ℂ) (hu : Continuous u)
    (hdu : DifferentiableOn ℂ (extW (OmD R m l) u) (OiD R m l)) (hbu : ∀ x, ‖u x‖ ≤ 1 / 2) :
    DifferentiableOn ℂ (extW (OmD R m l) (TopD R (OmD R m l) hW a1 a2 a3 u)) (OiD R m l) := by
  set T := TopD R (OmD R m l) hW a1 a2 a3 u with hT
  have hUW : (OiD R m l) ⊆ (OmD R m l) := OiD_subset R m l
  have hbE : ∀ z ∈ (OiD R m l), ‖extW (OmD R m l) u z‖ ≤ 1 / 2 := fun z _ => extW_norm (OmD R m l) u (1 / 2) hbu (by norm_num) z
  have hBd : DifferentiableOn ℂ (fun z => bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) u z)) (OiD R m l) :=
    bfun_differentiableOn (OiD R m l) a1 a2 a3 _ d1 d2 d3 hdu (fun z hz => hb1 z (hUW hz)) (fun z hz => hb3 z (hUW hz)) hbE
  have hBb : ∀ z ∈ (OiD R m l), ‖bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) u z)‖ ≤ 17 / 64 := fun z hz =>
    bfun_bound_17 _ _ _ _ (hb1 z (hUW hz)) (hb2 z (hUW hz)) (hb3 z (hUW hz)) (hbE z hz)
  -- the horizontal part
  have hhor : DifferentiableOn ℂ (extW (OmD R m l) T) (UhorD R l) := by
    have hsub : UhorD R l ⊆ (OiD R m l) := UhorD_subset R m l hm
    have hinv : ∀ z ∈ UhorD R l, ∀ t : ℝ, 0 ≤ t → z + (t : ℂ) ∈ UhorD R l := by
      rintro z ⟨h1', h2', h3' | h3'⟩ t ht
      · exact ⟨by simpa using h1', by simpa using h2', Or.inl (by simpa using h3')⟩
      · exact ⟨by simpa using h1', by simpa using h2', Or.inr (by simp; linarith)⟩
    have hpi := param_integral_differentiableOn (UhorD R l) (UhorD_isOpen R l) hinv _ (hBd.mono hsub) (17 / 64)
      (fun z hz => hBb z (hsub hz))
    refine (hpi.neg).congr (fun ω hω => ?_)
    have hωW := hUW (hsub hω)
    rw [extW_TopD_eq R (OmD R m l) hW a1 a2 a3 u hωW]
    exact TopD_eq_horizontal R (OmD R m l) hW a1 a2 a3 u ω hωW (tauR_zero_of_hor R l hR hω)
  -- the diagonal part
  have hGd := G_differentiableOn R m l a1 a2 a3 d1 d2 d3 hb1 hb3 (extW (OmD R m l) u) hdu hbE
  obtain ⟨hlc, hlint⟩ := G_line R m l hR hRl hm hW a1 a2 a3 h1 h2 h3 hb1 hb2 hb3 u hu hbu
  have hcd : DifferentiableOn ℂ (extW (OmD R m l) T) (OcdD R m) := by
    have hsub : OcdD R m ⊆ (OiD R m l) := OcdD_subset R m l hRl.le
    have hder := diag_hasDerivAt (fun z => Complex.exp (-z) * bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) u z)) R (OiD R m l)
      (OcdD R m) (OiD_isOpen R m l) (OcdD_isOpen R m) hGd (fun ω hω => hω.2.1.le) (fun ω hω σ hσ => by
        obtain ⟨h1', h2', h3'⟩ := hω
        refine ⟨?_, ?_, Or.inr (Or.inl ?_)⟩ <;> simp only [ray_re, ray_im] <;> linarith [hσ.1, hσ.2]) hlc hlint
    have hF : DifferentiableOn ℂ (fun z => -(Complex.exp z * Hd (fun z => Complex.exp (-z) *
        bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) u z)) R z)) (OcdD R m) := by
      intro ω hω
      have := (hder ω hω).differentiableAt
      exact (((Complex.differentiableAt_exp).mul this).neg).differentiableWithinAt
    refine hF.congr (fun ω hω => ?_)
    have hωW := hUW (hsub hω)
    rw [extW_TopD_eq R (OmD R m l) hW a1 a2 a3 u hωW]
    exact TopD_eq_Hd R (OmD R m l) hW a1 a2 a3 u h1 h2 h3 hu hb1 hb2 hb3 hbu ω hωW hω.2.1.le (tauR_Ocd R m hR hω)
  -- the line
  have hlineN : IsOpen {ω : ℂ | -m < ω.im ∧ ω.im < l ∧ ω.re - ω.im < -2 * R} := by
    simp only [ofPred_and]
    exact (isOpen_lt continuous_const Complex.continuous_im).inter
      ((isOpen_lt Complex.continuous_im continuous_const).inter
        (isOpen_lt (Complex.continuous_re.sub Complex.continuous_im) continuous_const))
  have hNU : {ω : ℂ | -m < ω.im ∧ ω.im < l ∧ ω.re - ω.im < -2 * R} ⊆ (OiD R m l) := fun ω hω =>
    ⟨hω.1, hω.2.1, Or.inr (Or.inl hω.2.2)⟩
  have hext_c : ContinuousOn (extW (OmD R m l) T) (OmD R m l) := extW_continuousOn (OmD R m l) T (TopD_continuous R (OmD R m l) hW a1 a2 a3 u h1 h2 h3 hu hb1 hb2 hb3 hbu)
  have hglue : DifferentiableOn ℂ (extW (OmD R m l) T) {ω : ℂ | -m < ω.im ∧ ω.im < l ∧ ω.re - ω.im < -2 * R} := by
    refine glue_horizontal hlineN R (hext_c.mono (hNU.trans hUW)) ?_ ?_
    · refine hcd.mono ?_
      rintro ω ⟨⟨h1', h2', h3'⟩, h4⟩
      exact ⟨h1', h4, h3'⟩
    · refine hhor.mono ?_
      rintro ω ⟨⟨h1', h2', h3'⟩, h4⟩
      have h4' : R < ω.im := h4
      exact ⟨by linarith, h2', Or.inl h4⟩
  intro ω hω
  rcases OiD_cases R m l hR hRl hω with h | h | h
  · exact (hhor.differentiableAt ((UhorD_isOpen R l).mem_nhds h)).differentiableWithinAt
  · exact (hcd.differentiableAt ((OcdD_isOpen R m).mem_nhds h)).differentiableWithinAt
  · exact (hglue.differentiableAt (hlineN.mem_nhds ⟨hω.1, hω.2.1, h.2⟩)).differentiableWithinAt

theorem shift_im (ω : ℂ) (x : ℝ) : (ω + (x : ℂ) * Complex.I).im = ω.im + x := by simp

theorem shift_re (ω : ℂ) (x : ℝ) : (ω + (x : ℂ) * Complex.I).re = ω.re := by simp

theorem diag_ode (R m l : ℝ) (hR : 0 < R) (hRl : R < l) (hm : 0 ≤ m) (hW : DiagInv R (OmD R m l))
    (a1 a2 a3 : ℂ → ℂ) (h1 : ContinuousOn a1 (OmD R m l)) (h2 : ContinuousOn a2 (OmD R m l))
    (h3 : ContinuousOn a3 (OmD R m l)) (d1 : DifferentiableOn ℂ a1 (OiD R m l))
    (d2 : DifferentiableOn ℂ a2 (OiD R m l)) (d3 : DifferentiableOn ℂ a3 (OiD R m l))
    (hb1 : ∀ ω ∈ OmD R m l, ‖a1 ω‖ ≤ 1 / 32) (hb2 : ∀ ω ∈ OmD R m l, ‖a2 ω‖ ≤ 1 / 32)
    (hb3 : ∀ ω ∈ OmD R m l, ‖a3 ω‖ ≤ 1 / 32) (e : OmD R m l →ᵇ ℂ) (hn : ‖e‖ ≤ 1 / 2)
    (hf : ∀ ω, e ω = TopD R (OmD R m l) hW a1 a2 a3 e ω)
    (hh : DifferentiableOn ℂ (extW (OmD R m l) e) (OiD R m l)) :
    ∀ ω ∈ OiD R m l, HasDerivAt (extW (OmD R m l) e)
      (extW (OmD R m l) e ω + bfun (a1 ω) (a2 ω) (a3 ω) (extW (OmD R m l) e ω)) ω := by
  have hUW : (OiD R m l) ⊆ (OmD R m l) := OiD_subset R m l
  have hbe : ∀ x, ‖(e : (OmD R m l) → ℂ) x‖ ≤ 1 / 2 := fun x => (norm_coe_le_norm e x).trans hn
  have hbE : ∀ z ∈ (OiD R m l), ‖extW (OmD R m l) e z‖ ≤ 1 / 2 := fun z _ => extW_norm (OmD R m l) e (1 / 2) hbe (by norm_num) z
  have hBd : DifferentiableOn ℂ (fun z => bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) e z)) (OiD R m l) :=
    bfun_differentiableOn (OiD R m l) a1 a2 a3 _ d1 d2 d3 hh (fun z hz => hb1 z (hUW hz)) (fun z hz => hb3 z (hUW hz)) hbE
  have hBb : ∀ z ∈ (OiD R m l), ‖bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) e z)‖ ≤ 17 / 64 := fun z hz =>
    bfun_bound_17 _ _ _ _ (hb1 z (hUW hz)) (hb2 z (hUW hz)) (hb3 z (hUW hz)) (hbE z hz)
  have hfe : ∀ ω (hω : ω ∈ (OmD R m l)), extW (OmD R m l) e ω = TopD R (OmD R m l) hW a1 a2 a3 e ⟨ω, hω⟩ := by
    intro ω hω
    rw [show extW (OmD R m l) e ω = e ⟨ω, hω⟩ by simp [extW, hω] ]
    exact hf ⟨ω, hω⟩
  -- the horizontal part
  have hhor : ∀ ω ∈ UhorD R l, HasDerivAt (extW (OmD R m l) e) (extW (OmD R m l) e ω + bfun (a1 ω) (a2 ω) (a3 ω) (extW (OmD R m l) e ω)) ω := by
    intro ω₀ hω₀
    have hsub : UhorD R l ⊆ (OiD R m l) := UhorD_subset R m l hm
    have hinv : ∀ z ∈ UhorD R l, ∀ t : ℝ, 0 ≤ t → z + (t : ℂ) ∈ UhorD R l := by
      rintro z ⟨h1', h2', h3' | h3'⟩ t ht
      · exact ⟨by simpa using h1', by simpa using h2', Or.inl (by simpa using h3')⟩
      · exact ⟨by simpa using h1', by simpa using h2', Or.inr (by simp; linarith)⟩
    have hG := param_integral_ode (UhorD R l) (UhorD_isOpen R l) hinv _ (hBd.mono hsub) (17 / 64)
      (fun z hz => hBb z (hsub hz)) hω₀
    have hEq : ∀ ω ∈ UhorD R l, extW (OmD R m l) e ω = -∫ t in Ioi (0 : ℝ), ((Real.exp (-t) : ℝ) : ℂ) *
        bfun (a1 (ω + t)) (a2 (ω + t)) (a3 (ω + t)) (extW (OmD R m l) e (ω + t)) := by
      intro ω hω
      have hωW := hUW (hsub hω)
      rw [hfe ω hωW]
      exact TopD_eq_horizontal R (OmD R m l) hW a1 a2 a3 e ω hωW (tauR_zero_of_hor R l hR hω)
    have hev : extW (OmD R m l) e =ᶠ[𝓝 ω₀] fun ω => -∫ t in Ioi (0 : ℝ), ((Real.exp (-t) : ℝ) : ℂ) *
        bfun (a1 (ω + t)) (a2 (ω + t)) (a3 (ω + t)) (extW (OmD R m l) e (ω + t)) := by
      filter_upwards [(UhorD_isOpen R l).mem_nhds hω₀] with ω hω
      exact hEq ω hω
    refine (hG.neg.congr_of_eventuallyEq hev).congr_deriv ?_
    rw [hEq ω₀ hω₀]
    ring
  -- the diagonal part
  have hGd := G_differentiableOn R m l a1 a2 a3 d1 d2 d3 hb1 hb3 (extW (OmD R m l) e) hh hbE
  obtain ⟨hlc, hlint⟩ := G_line R m l hR hRl hm hW a1 a2 a3 h1 h2 h3 hb1 hb2 hb3 e e.continuous hbe
  have hcd : ∀ ω ∈ OcdD R m, HasDerivAt (extW (OmD R m l) e) (extW (OmD R m l) e ω + bfun (a1 ω) (a2 ω) (a3 ω) (extW (OmD R m l) e ω)) ω := by
    intro ω₀ hω₀
    have hsub : OcdD R m ⊆ (OiD R m l) := OcdD_subset R m l hRl.le
    have hder := diag_hasDerivAt (fun z => Complex.exp (-z) * bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) e z)) R (OiD R m l)
      (OcdD R m) (OiD_isOpen R m l) (OcdD_isOpen R m) hGd (fun ω hω => hω.2.1.le) (fun ω hω σ hσ => by
        obtain ⟨h1', h2', h3'⟩ := hω
        refine ⟨?_, ?_, Or.inr (Or.inl ?_)⟩ <;> simp only [ray_re, ray_im] <;> linarith [hσ.1, hσ.2]) hlc hlint
      ω₀ hω₀
    have hEq : ∀ ω ∈ OcdD R m, extW (OmD R m l) e ω = -(Complex.exp ω * Hd (fun z => Complex.exp (-z) *
        bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) e z)) R ω) := by
      intro ω hω
      have hωW := hUW (hsub hω)
      rw [hfe ω hωW]
      exact TopD_eq_Hd R (OmD R m l) hW a1 a2 a3 e h1 h2 h3 e.continuous hb1 hb2 hb3 hbe ω hωW hω.2.1.le (tauR_Ocd R m hR hω)
    have hev : extW (OmD R m l) e =ᶠ[𝓝 ω₀] fun ω => -(Complex.exp ω * Hd (fun z => Complex.exp (-z) *
        bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) e z)) R ω) := by
      filter_upwards [(OcdD_isOpen R m).mem_nhds hω₀] with ω hω
      exact hEq ω hω
    have hD := ((Complex.hasDerivAt_exp ω₀).mul hder).neg
    refine (hD.congr_of_eventuallyEq hev).congr_deriv ?_
    have h := hEq ω₀ hω₀
    have : Complex.exp ω₀ * Complex.exp (-ω₀) = 1 := by rw [← Complex.exp_add]; simp
    linear_combination (bfun (a1 ω₀) (a2 ω₀) (a3 ω₀) (extW (OmD R m l) e ω₀)) * this - h
  intro ω₀ hω₀
  rcases OiD_cases R m l hR hRl hω₀ with h | h | h
  · exact hhor ω₀ h
  · exact hcd ω₀ h
  · have hdiff : DifferentiableAt ℂ (extW (OmD R m l) e) ω₀ := hh.differentiableAt ((OiD_isOpen R m l).mem_nhds hω₀)
    have hdc : ContinuousAt (deriv (extW (OmD R m l) e)) ω₀ :=
      ((hh.analyticOnNhd (OiD_isOpen R m l)).deriv.continuousOn).continuousAt ((OiD_isOpen R m l).mem_nhds hω₀)
    have hφ : ContinuousAt (fun z => extW (OmD R m l) e z + bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) e z)) ω₀ :=
      ((hh.add hBd).continuousOn).continuousAt ((OiD_isOpen R m l).mem_nhds hω₀)
    set z : ℕ → ℂ := fun k => ω₀ + (((1 : ℝ) / ((k : ℝ) + 1) : ℝ) : ℂ) * Complex.I with hz
    have hzt : Tendsto z atTop (𝓝 ω₀) := by
      have h0 : Tendsto (fun k : ℕ => (((1 : ℝ) / ((k : ℝ) + 1) : ℝ) : ℂ) * Complex.I) atTop (𝓝 0) := by
        have := (Complex.continuous_ofReal.tendsto 0).comp tendsto_one_div_add_atTop_nhds_zero_nat
        simpa using this.mul_const Complex.I
      have h1 := h0.const_add ω₀
      rwa [add_zero] at h1
    have hev : ∀ᶠ k : ℕ in atTop, z k ∈ UhorD R l := by
      have := (tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).eventually (gt_mem_nhds (sub_pos.2 hRl))
      filter_upwards [this] with k hk
      have hp : (0 : ℝ) < 1 / ((k : ℝ) + 1) := by positivity
      have e1 : (z k).im = ω₀.im + 1 / ((k : ℝ) + 1) := by simp only [hz]; exact shift_im _ _
      refine ⟨?_, ?_, Or.inl ?_⟩ <;> rw [e1] <;> linarith [h.1]
    have hlim1 : Tendsto (fun k => deriv (extW (OmD R m l) e) (z k)) atTop (𝓝 (deriv (extW (OmD R m l) e) ω₀)) :=
      hdc.tendsto.comp hzt
    have hlim2 : Tendsto (fun k => extW (OmD R m l) e (z k) + bfun (a1 (z k)) (a2 (z k)) (a3 (z k)) (extW (OmD R m l) e (z k)))
        atTop (𝓝 (extW (OmD R m l) e ω₀ + bfun (a1 ω₀) (a2 ω₀) (a3 ω₀) (extW (OmD R m l) e ω₀))) := hφ.tendsto.comp hzt
    have heq : (fun k => deriv (extW (OmD R m l) e) (z k)) =ᶠ[atTop] fun k => extW (OmD R m l) e (z k) +
        bfun (a1 (z k)) (a2 (z k)) (a3 (z k)) (extW (OmD R m l) e (z k)) := by
      filter_upwards [hev] with k hk
      exact (hhor _ hk).deriv
    exact hdiff.hasDerivAt.congr_deriv (tendsto_nhds_unique_of_eventuallyEq hlim1 hlim2 heq)

theorem diag_main (R m l : ℝ) (hR : 0 < R) (hRl : R < l) (hm : 0 ≤ m) (hW : DiagInv R (OmD R m l))
    (a1 a2 a3 : ℂ → ℂ) (h1 : ContinuousOn a1 (OmD R m l)) (h2 : ContinuousOn a2 (OmD R m l))
    (h3 : ContinuousOn a3 (OmD R m l)) (d1 : DifferentiableOn ℂ a1 (OiD R m l))
    (d2 : DifferentiableOn ℂ a2 (OiD R m l)) (d3 : DifferentiableOn ℂ a3 (OiD R m l))
    (hb1 : ∀ ω ∈ OmD R m l, ‖a1 ω‖ ≤ 1 / 32) (hb2 : ∀ ω ∈ OmD R m l, ‖a2 ω‖ ≤ 1 / 32)
    (hb3 : ∀ ω ∈ OmD R m l, ‖a3 ω‖ ≤ 1 / 32) :
    ∃ e : OmD R m l →ᵇ ℂ, ‖e‖ ≤ 1 / 2 ∧ (∀ ω, e ω = TopD R (OmD R m l) hW a1 a2 a3 e ω) ∧
      (∀ e' : OmD R m l →ᵇ ℂ, ‖e'‖ ≤ 1 / 2 → (∀ ω, e' ω = TopD R (OmD R m l) hW a1 a2 a3 e' ω) → e' = e) ∧
      DifferentiableOn ℂ (extW (OmD R m l) e) (OiD R m l) ∧
      ∀ ω ∈ OiD R m l, HasDerivAt (extW (OmD R m l) e)
        (extW (OmD R m l) e ω + bfun (a1 ω) (a2 ω) (a3 ω) (extW (OmD R m l) e ω)) ω := by
  obtain ⟨e, hnorm, hfix, huniq, s, hs0, hsb, hs, hlim⟩ := diag_fixed R (OmD R m l) hW a1 a2 a3 h1 h2 h3 hb1 hb2 hb3
  have hind : ∀ k, DifferentiableOn ℂ (extW (OmD R m l) (s k)) (OiD R m l) := by
    intro k
    induction k with
    | zero =>
      rw [hs0]
      have : extW (OmD R m l) ((0 : (OmD R m l) →ᵇ ℂ) : (OmD R m l) → ℂ) = fun _ => 0 := by
        funext z; simp [extW]
      rw [this]; exact differentiableOn_const 0
    | succ k ih =>
      have := TopD_holo R m l hR hRl hm hW a1 a2 a3 h1 h2 h3 d1 d2 d3 hb1 hb2 hb3 (s k) (s k).continuous ih
        (fun x => (norm_coe_le_norm (s k) x).trans (hsb k))
      refine this.congr (fun z hz => ?_)
      have hzW := OiD_subset R m l hz
      rw [extW_of_mem (OmD R m l) _ z hzW, extW_of_mem (OmD R m l) _ z hzW]
      exact hs k ⟨z, hzW⟩
  have hu : TendstoUniformly (fun k => ⇑(s k)) ⇑e atTop :=
    BoundedContinuousFunction.tendsto_iff_tendstoUniformly.1 hlim
  have hUW : TendstoUniformlyOn (fun k => extW (OmD R m l) (s k)) (extW (OmD R m l) e) atTop (OiD R m l) := by
    rw [Metric.tendstoUniformlyOn_iff]
    intro ε hε
    filter_upwards [Metric.tendstoUniformly_iff.1 hu ε hε] with k hk z hz
    have hzW := OiD_subset R m l hz
    rw [extW_of_mem (OmD R m l) _ z hzW, extW_of_mem (OmD R m l) _ z hzW]
    exact hk ⟨z, hzW⟩
  have hdiff : DifferentiableOn ℂ (extW (OmD R m l) e) (OiD R m l) :=
    hUW.tendstoLocallyUniformlyOn.differentiableOn (Filter.Eventually.of_forall hind) (OiD_isOpen R m l)
  exact ⟨e, hnorm, hfix, huniq, hdiff,
    diag_ode R m l hR hRl hm hW a1 a2 a3 h1 h2 h3 d1 d2 d3 hb1 hb2 hb3 e hnorm hfix hdiff⟩

end DSS.Strip

-- ===== StripDiagBdry =====

/-!
# The ODE on a boundary line (#1329, leandiag)

If `f` is continuous on a closed slab `y₀ ≤ Im ≤ y₀ + δ`, `a ≤ Re ≤ b`, solves `f' = Φ(f)` with `Φ` continuous on the
slab in its interior, then `t ↦ f(t + i y₀)` on the boundary line is differentiable with the derivative `Φ(t + i y₀)`.
For `ε > 0` the difference of `f` at two points of the line `Im = y₀ + ε` is the integral of `Φ` between them (the
fundamental theorem along the line, inside the slab); both sides tend to the same expression for `ε → 0`, by continuity
of `f` and by dominated convergence for the integral.  Step 3 of Theorem A needs the ODE of `f_c` on the top line,
where `f_c` is only known to be holomorphic inside the strip.
-/

set_option autoImplicit false

namespace DSS.Strip

open Set Filter Topology MeasureTheory Complex
open scoped Interval

theorem boundary_ode (f Φ : ℂ → ℂ) (y₀ δ a b : ℝ) (hδ : 0 < δ)
    (hfc : ContinuousOn f {z : ℂ | y₀ ≤ z.im ∧ z.im ≤ y₀ + δ ∧ a ≤ z.re ∧ z.re ≤ b})
    (hΦc : ContinuousOn Φ {z : ℂ | y₀ ≤ z.im ∧ z.im ≤ y₀ + δ ∧ a ≤ z.re ∧ z.re ≤ b})
    (hd : ∀ z : ℂ, y₀ < z.im → z.im ≤ y₀ + δ → a < z.re → z.re < b → HasDerivAt f (Φ z) z) :
    ∀ x : ℝ, a < x → x < b →
      HasDerivAt (fun t : ℝ => f ((t : ℂ) + (y₀ : ℂ) * Complex.I)) (Φ ((x : ℂ) + (y₀ : ℂ) * Complex.I)) x := by
  set S : Set ℂ := {z : ℂ | y₀ ≤ z.im ∧ z.im ≤ y₀ + δ ∧ a ≤ z.re ∧ z.re ≤ b} with hS
  set g : ℝ → ℂ := fun t => f ((t : ℂ) + (y₀ : ℂ) * Complex.I) with hg
  have hmem : ∀ (t ε : ℝ), a ≤ t → t ≤ b → 0 ≤ ε → ε ≤ δ → (t : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I ∈ S := by
    intro t ε h1 h2 h3 h4
    refine ⟨?_, ?_, ?_, ?_⟩ <;> simp <;> linarith
  have hcont_ε : ∀ t : ℝ, a ≤ t → t ≤ b →
      ContinuousOn (fun ε : ℝ => f ((t : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I)) (Icc 0 δ) := by
    intro t h1 h2
    refine hfc.comp (by fun_prop) (fun ε hε => hmem t ε h1 h2 hε.1 hε.2)
  have hcontΦ_ε : ∀ t : ℝ, a ≤ t → t ≤ b →
      ContinuousOn (fun ε : ℝ => Φ ((t : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I)) (Icc 0 δ) := by
    intro t h1 h2
    refine hΦc.comp (by fun_prop) (fun ε hε => hmem t ε h1 h2 hε.1 hε.2)
  have hSc : IsCompact S := by
    refine (isCompact_closedBall (0 : ℂ) (|a| + |b| + |y₀| + |y₀ + δ|)).of_isClosed_subset ?_ ?_
    · have : S = {z : ℂ | y₀ ≤ z.im} ∩ ({z : ℂ | z.im ≤ y₀ + δ} ∩ ({z : ℂ | a ≤ z.re} ∩ {z : ℂ | z.re ≤ b})) := by
        ext z; simp [hS]
      rw [this]
      exact (isClosed_le continuous_const Complex.continuous_im).inter
        ((isClosed_le Complex.continuous_im continuous_const).inter
          ((isClosed_le continuous_const Complex.continuous_re).inter
            (isClosed_le Complex.continuous_re continuous_const)))
    · intro z hz
      obtain ⟨h1, h2, h3, h4⟩ := hz
      rw [mem_closedBall_zero_iff]
      have := Complex.norm_le_abs_re_add_abs_im z
      have e1 : |z.re| ≤ |a| + |b| := by
        rw [abs_le]; constructor <;> cases abs_cases a <;> cases abs_cases b <;> linarith
      have e2 : |z.im| ≤ |y₀| + |y₀ + δ| := by
        rw [abs_le]; constructor <;> cases abs_cases y₀ <;> cases abs_cases (y₀ + δ) <;> linarith
      linarith
  obtain ⟨C, hC⟩ := hSc.exists_bound_of_continuousOn hΦc
  have : (𝓝[Ioc 0 δ] (0 : ℝ)).NeBot := by
    rw [nhdsWithin_Ioc_eq_nhdsGT hδ]; infer_instance
  have key : ∀ t₁ t₂ : ℝ, a < t₁ → t₁ ≤ t₂ → t₂ < b →
      g t₂ - g t₁ = ∫ τ in t₁..t₂, Φ ((τ : ℂ) + (y₀ : ℂ) * Complex.I) := by
    intro t₁ t₂ h1 h12 h2
    have hεeq : ∀ ε ∈ Ioc 0 δ, f ((t₂ : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I) -
        f ((t₁ : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I) =
        ∫ τ in t₁..t₂, Φ ((τ : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I) := by
      intro ε hε
      have hcontτ : ContinuousOn (fun τ : ℝ => Φ ((τ : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I)) (uIcc t₁ t₂) := by
        refine hΦc.comp (by fun_prop) (fun τ hτ => ?_)
        rw [uIcc_of_le h12] at hτ
        exact hmem τ ε (by linarith [hτ.1]) (by linarith [hτ.2]) hε.1.le hε.2
      refine (intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun t : ℝ => f ((t : ℂ) + ((y₀ + ε : ℝ) : ℂ) *
        Complex.I)) (fun τ hτ => ?_) hcontτ.intervalIntegrable).symm
      rw [uIcc_of_le h12] at hτ
      have hz := hd ((τ : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I) (by simp [hε.1]) (by simp [hε.2])
        (by simp; linarith [hτ.1]) (by simp; linarith [hτ.2])
      exact ((hz.comp_add_const (τ : ℂ) (((y₀ + ε : ℝ) : ℂ) * Complex.I))).comp_ofReal
    have hT1 : ∀ t : ℝ, a ≤ t → t ≤ b → Tendsto (fun ε : ℝ => f ((t : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I))
        (𝓝[Ioc 0 δ] (0 : ℝ)) (𝓝 (g t)) := by
      intro t ht1 ht2
      have := ((hcont_ε t ht1 ht2) 0 ⟨le_rfl, hδ.le⟩).mono (Ioc_subset_Icc_self (a := 0) (b := δ))
      simpa [hg] using this.tendsto
    have hlim1 : Tendsto (fun ε : ℝ => f ((t₂ : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I) -
        f ((t₁ : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I)) (𝓝[Ioc 0 δ] (0 : ℝ)) (𝓝 (g t₂ - g t₁)) :=
      (hT1 t₂ (by linarith) h2.le).sub (hT1 t₁ h1.le (by linarith))
    have hlim2 : Tendsto (fun ε : ℝ => ∫ τ in t₁..t₂, Φ ((τ : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I))
        (𝓝[Ioc 0 δ] (0 : ℝ)) (𝓝 (∫ τ in t₁..t₂, Φ ((τ : ℂ) + (y₀ : ℂ) * Complex.I))) := by
      refine intervalIntegral.tendsto_integral_filter_of_dominated_convergence (fun _ => C) ?_ ?_
        intervalIntegrable_const ?_
      · filter_upwards [self_mem_nhdsWithin] with ε hε
        refine ContinuousOn.aestronglyMeasurable ?_ measurableSet_uIoc
        refine (hΦc.comp (by fun_prop) (fun τ hτ => ?_))
        have hτ' : τ ∈ Icc t₁ t₂ := by
          have := uIoc_subset_uIcc hτ
          rwa [uIcc_of_le h12] at this
        exact hmem τ ε (by linarith [hτ'.1]) (by linarith [hτ'.2]) hε.1.le hε.2
      · filter_upwards [self_mem_nhdsWithin] with ε hε
        refine Filter.Eventually.of_forall fun τ hτ => ?_
        have hτ' : τ ∈ Icc t₁ t₂ := by
          have := uIoc_subset_uIcc hτ
          rwa [uIcc_of_le h12] at this
        exact hC _ (hmem τ ε (by linarith [hτ'.1]) (by linarith [hτ'.2]) hε.1.le hε.2)
      · refine Filter.Eventually.of_forall fun τ hτ => ?_
        have hτ' : τ ∈ Icc t₁ t₂ := by
          have := uIoc_subset_uIcc hτ
          rwa [uIcc_of_le h12] at this
        have := ((hcontΦ_ε τ (by linarith [hτ'.1]) (by linarith [hτ'.2])) 0 ⟨le_rfl, hδ.le⟩).mono
          (Ioc_subset_Icc_self (a := 0) (b := δ))
        simpa using this.tendsto
    have hev : (fun ε : ℝ => f ((t₂ : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I) -
        f ((t₁ : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I)) =ᶠ[𝓝[Ioc 0 δ] (0 : ℝ)]
        fun ε : ℝ => ∫ τ in t₁..t₂, Φ ((τ : ℂ) + ((y₀ + ε : ℝ) : ℂ) * Complex.I) := by
      filter_upwards [self_mem_nhdsWithin] with ε hε
      exact hεeq ε hε
    exact tendsto_nhds_unique (hlim1.congr' hev) hlim2
  intro x hx1 hx2
  set t₁ : ℝ := (a + x) / 2 with ht₁
  have ht1a : a < t₁ := by rw [ht₁]; linarith
  have ht1x : t₁ < x := by rw [ht₁]; linarith
  set ψ : ℝ → ℂ := fun τ => Φ ((τ : ℂ) + (y₀ : ℂ) * Complex.I) with hψ
  have hψc : ContinuousOn ψ (Icc a b) := by
    refine hΦc.comp (by fun_prop) (fun τ hτ => ?_)
    have := hmem τ 0 hτ.1 hτ.2 le_rfl hδ.le
    simpa using this
  have hF : HasDerivAt (fun t : ℝ => g t₁ + ∫ τ in t₁..t, ψ τ) (ψ x) x := by
    have hint : IntervalIntegrable ψ volume t₁ x :=
      (hψc.mono (by rw [uIcc_of_le ht1x.le]; exact Icc_subset_Icc ht1a.le hx2.le)).intervalIntegrable
    have hopen : IsOpen (Ioo a b) := isOpen_Ioo
    have hψo : ContinuousOn ψ (Ioo a b) := hψc.mono Ioo_subset_Icc_self
    have hmeas := hψo.stronglyMeasurableAtFilter (μ := volume) hopen x ⟨hx1, hx2⟩
    have hat : ContinuousAt ψ x := hψo.continuousAt (hopen.mem_nhds ⟨hx1, hx2⟩)
    exact (intervalIntegral.integral_hasDerivAt_right hint hmeas hat).const_add (g t₁)
  refine hF.congr_of_eventuallyEq ?_
  filter_upwards [Ioo_mem_nhds ht1x hx2] with t ht
  have := key t₁ t ht1a ht.1.le ht.2
  rw [← this]
  ring

end DSS.Strip

-- ===== StripDiagDecay =====

/-!
# Decay of the solutions of step 2 for `Re ω ≤ −2R` (#1329, leandiag)

notes/NO_ECHO_LARGE_D.md, step 2: for `x ≤ −2R` and `|y| ≤ |x|`, `|e(ω)| ≤ C/d` with `d = min(|ω|, πN/2)` and an absolute
`C`.  Here `C = 200`, `D₀ = πN/2`.

`diag_decay` is for the fixed point `e = TopD e` on `OmD R m l` and coefficients with `|a_i(s)| ≤ 4/min(−Re s, D₀)` for
`Re s ≤ −R` (Lemma 1 in the strip, `st_ai_bound_d`).  The path from `ω` has `Re s = x + t`.  On its first `|x|/2` the
coefficients are `≤ 4/min(|x|/2, D₀) ≤ 16/d`, so `|b| ≤ (17/2)·16/d`, and the weight `e^(−t)` integrates to at most `1`; the
rest has `|b| ≤ 17/64` and the weight `e^(−|x|/2) ≤ 2/|x| ≤ 4/d`.
-/

set_option autoImplicit false

namespace DSS.Strip

open MeasureTheory Set Filter Topology BoundedContinuousFunction
open DSS.EchoFreeContract
open scoped Interval

theorem pathPt_re (R : ℝ) (ω : ℂ) (t : ℝ) : (pathPt R ω t).re = ω.re + max t 0 := by
  unfold pathPt
  simp only [Complex.add_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, cdir, Complex.add_im,
    Complex.one_re, Complex.I_re, Complex.one_im, Complex.I_im]
  by_cases h : max t 0 ≤ tauR R ω
  · rw [min_eq_left h, max_eq_right (by linarith : max t 0 - tauR R ω ≤ 0)]; ring
  · push Not at h
    rw [min_eq_right h.le, max_eq_left (by linarith : 0 ≤ max t 0 - tauR R ω)]; ring

theorem integral_exp_neg_le_one (u : ℝ) (_hu : 0 ≤ u) : ∫ t in (0 : ℝ)..u, Real.exp (-t) ≤ 1 := by
  have h := intervalIntegral.integral_eq_sub_of_hasDerivAt (f := fun t : ℝ => -Real.exp (-t))
    (f' := fun t : ℝ => Real.exp (-t)) (a := 0) (b := u) (fun t _ => by
      exact ((hasDerivAt_neg t).exp.neg).congr_deriv (by simp)) (by
      exact (Real.continuous_exp.comp continuous_neg).intervalIntegrable _ _)
  rw [h]
  simp only [neg_zero, Real.exp_zero]
  have := Real.exp_pos (-u)
  linarith

theorem diag_decay (R m l : ℝ) (hR : 128 ≤ R) (hW : DiagInv R (OmD R m l)) (a1 a2 a3 : ℂ → ℂ)
    (h1 : ContinuousOn a1 (OmD R m l)) (h2 : ContinuousOn a2 (OmD R m l)) (h3 : ContinuousOn a3 (OmD R m l))
    (hb1 : ∀ ω ∈ OmD R m l, ‖a1 ω‖ ≤ 1 / 32) (hb2 : ∀ ω ∈ OmD R m l, ‖a2 ω‖ ≤ 1 / 32)
    (hb3 : ∀ ω ∈ OmD R m l, ‖a3 ω‖ ≤ 1 / 32) (D₀ : ℝ) (hD₀ : 128 ≤ D₀)
    (hA : ∀ s ∈ OmD R m l, s.re ≤ -R → ‖a1 s‖ ≤ 4 / min (-s.re) D₀ ∧ ‖a2 s‖ ≤ 4 / min (-s.re) D₀ ∧
      ‖a3 s‖ ≤ 4 / min (-s.re) D₀)
    (e : OmD R m l →ᵇ ℂ) (hn : ‖e‖ ≤ 1 / 2) (hf : ∀ ω, e ω = TopD R (OmD R m l) hW a1 a2 a3 e ω) :
    ∀ ω : OmD R m l, ω.1.re ≤ -2 * R → |ω.1.im| ≤ |ω.1.re| → ‖e ω‖ ≤ 200 / min ‖ω.1‖ D₀ := by
  intro ω hx hy
  have hR0 : 0 < R := by linarith
  have hbe : ∀ y, ‖(e : (OmD R m l) → ℂ) y‖ ≤ 1 / 2 := fun y => (norm_coe_le_norm e y).trans hn
  set x : ℝ := ω.1.re with hxdef
  set u : ℝ := -x / 2 with hu
  have hu0 : R ≤ u := by rw [hu]; linarith
  have hu1 : 0 < u := by linarith
  have hnorm : ‖ω.1‖ ≤ -2 * x := by
    have h := Complex.norm_le_abs_re_add_abs_im ω.1
    rw [abs_of_nonpos (by linarith : ω.1.re ≤ 0)] at h
    have : |ω.1.im| ≤ -ω.1.re := by rwa [abs_of_nonpos (by linarith : ω.1.re ≤ 0)] at hy
    linarith
  have hnorm0 : 0 < ‖ω.1‖ := by
    have h := Complex.abs_re_le_norm ω.1
    rw [abs_of_nonpos (by linarith : ω.1.re ≤ 0)] at h
    linarith
  set d : ℝ := min ‖ω.1‖ D₀ with hd
  have hd0 : 0 < d := lt_min hnorm0 (by linarith)
  have hdu : d / 4 ≤ u := by
    have : d ≤ ‖ω.1‖ := min_le_left _ _
    rw [hu]; linarith
  set Φ : ℝ → ℂ := fun t => ((Real.exp (-t) : ℝ) : ℂ) * (bfun (a1 (pathPt R ω.1 t)) (a2 (pathPt R ω.1 t))
    (a3 (pathPt R ω.1 t)) (e (pathW R (OmD R m l) hW ω t)) * gph (tauR R ω.1) t) with hΦ
  have hTop : e ω = -∫ t in Ioi (0 : ℝ), Φ t := by
    rw [hf ω]; unfold TopD Tint; rfl
  have hint : IntegrableOn Φ (Ioi 0) :=
    TopD_integrable R (OmD R m l) hW a1 a2 a3 e h1 h2 h3 e.continuous hb1 hb2 hb3 hbe ω
  have hsplit : ∫ t in Ioi (0 : ℝ), Φ t = (∫ t in (0 : ℝ)..u, Φ t) + ∫ t in Ioi u, Φ t :=
    (intervalIntegral.integral_interval_add_Ioi hint (hint.mono_set (Ioi_subset_Ioi hu1.le))).symm
  set δ₀ : ℝ := 4 / min u D₀ with hδ₀
  have hmin : 128 ≤ min u D₀ := le_min (by linarith) hD₀
  have hδ0 : 0 < δ₀ := by rw [hδ₀]; apply div_pos (by norm_num); linarith
  have hδ1 : δ₀ ≤ 1 / 32 := by
    rw [hδ₀, div_le_div_iff₀ (by linarith) (by norm_num)]; linarith
  set K₁ : ℝ := 17 / 2 * δ₀ * Real.sqrt 2 with hK₁
  set K₂ : ℝ := 17 / 64 * Real.sqrt 2 with hK₂
  have hb_first : ∀ t ∈ Ioc (0 : ℝ) u, ‖Φ t‖ ≤ K₁ * Real.exp (-t) := by
    intro t ht
    have hm := (pathW R (OmD R m l) hW ω t).2
    have hre : (pathPt R ω.1 t).re = x + t := by
      rw [pathPt_re, max_eq_left ht.1.le]
    have hre' : (pathPt R ω.1 t).re ≤ -R := by rw [hre]; rw [hu] at ht; linarith [ht.2]
    obtain ⟨c1, c2, c3⟩ := hA _ hm hre'
    have hle : ∀ z : ℝ, z ≤ 4 / min (-(pathPt R ω.1 t).re) D₀ → z ≤ δ₀ := fun z hz =>
      hz.trans (div_le_div_of_nonneg_left (by norm_num) (by linarith)
        (min_le_min_right D₀ (by rw [hre]; rw [hu] at ht; linarith [ht.2])))
    have hbf : ‖bfun (a1 (pathPt R ω.1 t)) (a2 (pathPt R ω.1 t)) (a3 (pathPt R ω.1 t))
        (e (pathW R (OmD R m l) hW ω t))‖ ≤ 17 / 2 * δ₀ := bfun_bound δ₀ hδ0 hδ1 _ _ _ _ (hle _ c1) (hle _ c2) (hle _ c3) (hbe (pathW R (OmD R m l) hW ω t))
    have hg := gph_norm (tauR R ω.1) t
    simp only [hΦ]
    rw [norm_mul, norm_mul, Complex.norm_real, Real.norm_of_nonneg (Real.exp_pos _).le]
    have := mul_le_mul hbf hg (norm_nonneg _) (by positivity)
    have he := Real.exp_pos (-t)
    nlinarith
  have hb_second : ∀ t ∈ Ioi u, ‖Φ t‖ ≤ K₂ * Real.exp (-t) := by
    intro t ht
    have hm := (pathW R (OmD R m l) hW ω t).2
    have hbf : ‖bfun (a1 (pathPt R ω.1 t)) (a2 (pathPt R ω.1 t)) (a3 (pathPt R ω.1 t))
        (e (pathW R (OmD R m l) hW ω t))‖ ≤ 17 / 64 := bfun_bound_17 _ _ _ _ (hb1 _ hm) (hb2 _ hm) (hb3 _ hm) (hbe _)
    have hg := gph_norm (tauR R ω.1) t
    simp only [hΦ]
    rw [norm_mul, norm_mul, Complex.norm_real, Real.norm_of_nonneg (Real.exp_pos _).le]
    have := mul_le_mul hbf hg (norm_nonneg _) (by norm_num)
    have he := Real.exp_pos (-t)
    nlinarith
  have I1 : ‖∫ t in (0 : ℝ)..u, Φ t‖ ≤ K₁ := by
    have hge : 0 ≤ K₁ := by rw [hK₁]; positivity
    refine (intervalIntegral.norm_integral_le_of_norm_le hu1.le
      (Filter.Eventually.of_forall hb_first) ?_).trans ?_
    · exact ((Real.continuous_exp.comp continuous_neg).const_mul K₁).intervalIntegrable _ _
    · rw [intervalIntegral.integral_const_mul]
      have := integral_exp_neg_le_one u hu1.le
      nlinarith
  have I2 : ‖∫ t in Ioi u, Φ t‖ ≤ K₂ * Real.exp (-u) := by
    refine (norm_integral_le_of_norm_le ((integrableOn_exp_neg_Ioi u).const_mul K₂)
      ((ae_restrict_iff' measurableSet_Ioi).2 (Filter.Eventually.of_forall hb_second))).trans (le_of_eq ?_)
    rw [integral_const_mul, integral_exp_neg_Ioi]
  have hsq : Real.sqrt 2 < 1.42 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have hsq0 : 0 ≤ Real.sqrt 2 := Real.sqrt_nonneg _
  have hδd : δ₀ ≤ 16 / d := by
    rw [hδ₀]
    have : d / 4 ≤ min u D₀ := le_min hdu (by have : d ≤ D₀ := min_le_right _ _; linarith)
    calc 4 / min u D₀ ≤ 4 / (d / 4) := div_le_div_of_nonneg_left (by norm_num) (by linarith) this
      _ = 16 / d := by field_simp; ring
  have hexp : Real.exp (-u) ≤ 4 / d := by
    have h1 : Real.exp (-u) ≤ 1 / (u + 1) := by
      rw [Real.exp_neg, one_div]
      exact inv_anti₀ (by linarith) (by linarith [Real.add_one_le_exp u])
    calc Real.exp (-u) ≤ 1 / (u + 1) := h1
      _ ≤ 1 / (d / 4) := one_div_le_one_div_of_le (by linarith) (by linarith)
      _ = 4 / d := by field_simp
  have hfinal : ‖e ω‖ ≤ K₁ + K₂ * Real.exp (-u) := by
    rw [hTop, norm_neg, hsplit]
    exact (norm_add_le _ _).trans (add_le_add I1 I2)
  have h16 : K₁ ≤ 17 / 2 * (16 / d) * Real.sqrt 2 := by
    rw [hK₁]
    exact mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hδd (by norm_num)) hsq0
  have h4 : K₂ * Real.exp (-u) ≤ 17 / 64 * Real.sqrt 2 * (4 / d) := by
    rw [hK₂]
    exact mul_le_mul_of_nonneg_left hexp (by positivity)
  have hfin2 : 17 / 2 * (16 / d) * Real.sqrt 2 + 17 / 64 * Real.sqrt 2 * (4 / d) ≤ 200 / d := by
    have : 17 / 2 * (16 / d) * Real.sqrt 2 + 17 / 64 * Real.sqrt 2 * (4 / d) =
        Real.sqrt 2 * (137.0625) / d := by field_simp; ring
    rw [this]
    apply div_le_div_of_nonneg_right _ hd0.le
    nlinarith
  exact hfinal.trans ((add_le_add h16 h4).trans hfin2)

end DSS.Strip

-- ===== StripDiagUniq =====

/-!
# The fixed point on Ω₁ is the only bounded solution (#1329, leandiag)

notes/NO_ECHO_LARGE_D.md, step 2: `e` is "the only one that is bounded as Re ω → +∞".  Here: a function `e'` that is continuous
on `OmD R m l`, bounded by `1/2` and solves `e' = e' + b(a, e')` in the open core `OiD` is the fixed point `e` of
`TopD` (`diag_unique`).

* Horizontal part `UhorD`: `ode_to_integral` of `StripStep2.lean` (the integral form along the rays to the right).
* Diagonal part `OcdD`: the fundamental theorem along the ray from `ω` to the line `Im = R` for `e^(−ω) e'(ω)`, and the
  value at the end point on the line, which is the limit of the values above it.
* The rest of `OmD` is in the closure of `OiD` (`OmD_subset_closure`).
-/

set_option autoImplicit false

namespace DSS.Strip

open MeasureTheory Set Filter Topology BoundedContinuousFunction
open DSS.EchoFreeContract
open scoped Interval

theorem OmD_subset_closure (R m l : ℝ) (hR : 0 < R) (hRl : R < l) (hm : 0 < m) :
    OmD R m l ⊆ closure (OiD R m l) := by
  intro ω hω
  rw [Metric.mem_closure_iff]
  intro ε hε
  obtain ⟨h1, h2, h3⟩ := hω
  set δ : ℝ := min (ε / 5) (min ((l - R) / 4) ((l + m) / 4)) with hδ
  have hδ0 : 0 < δ := lt_min (by positivity) (lt_min (by linarith) (by linarith))
  have hδε : δ ≤ ε / 5 := min_le_left _ _
  have hδ1 : δ ≤ (l - R) / 4 := (min_le_right _ _).trans (min_le_left _ _)
  have hδ2 : δ ≤ (l + m) / 4 := (min_le_right _ _).trans (min_le_right _ _)
  obtain ⟨y', hy1, hy2, hy3, hy4, hy5⟩ : ∃ y' : ℝ, -m < y' ∧ y' < l ∧ |y' - ω.im| ≤ δ ∧ (R ≤ ω.im → R < y') ∧
      (ω.im < R → y' = ω.im + δ) := by
    by_cases hyl : ω.im + δ < l
    · refine ⟨ω.im + δ, by linarith, hyl, by rw [add_sub_cancel_left, abs_of_pos hδ0], fun _ => by linarith,
        fun _ => rfl⟩
    · push Not at hyl
      refine ⟨ω.im - δ, by linarith, by linarith, by rw [sub_sub_cancel_left, abs_neg, abs_of_pos hδ0],
        fun _ => by linarith, fun h => by linarith⟩
  have hmk : ∀ x' : ℝ, |x' - ω.re| ≤ 3 * δ → ((x' : ℂ) + (y' : ℂ) * Complex.I) ∈ OiD R m l →
      ∃ b ∈ OiD R m l, dist ω b < ε := by
    intro x' hx' hmem
    refine ⟨_, hmem, ?_⟩
    rw [dist_eq_norm]
    have := Complex.norm_le_abs_re_add_abs_im (ω - ((x' : ℂ) + (y' : ℂ) * Complex.I))
    simp only [Complex.sub_re, Complex.add_re, Complex.ofReal_re, Complex.mul_re, Complex.I_re, Complex.ofReal_im,
      Complex.I_im, mul_zero, sub_zero, add_zero, Complex.sub_im, Complex.add_im, Complex.mul_im, mul_one,
      zero_add] at this
    have e1 : |ω.re - x'| ≤ 3 * δ := by rw [abs_sub_comm]; exact hx'
    have e2 : |ω.im - y'| ≤ δ := by rw [abs_sub_comm]; exact hy3
    linarith
  have hy3' := abs_le.1 hy3
  by_cases hD1 : R ≤ ω.im
  · refine hmk ω.re (by simp; linarith) ⟨by simpa using hy1, by simpa using hy2, Or.inl (by simpa using hy4 hD1)⟩
  · by_cases hD2 : ω.re - ω.im ≤ -2 * R
    · refine hmk (ω.re - 3 * δ) (by rw [sub_sub_cancel_left, abs_neg]; exact (abs_of_pos (by linarith : (0 : ℝ) < 3 * δ)).le)
        ⟨by simpa using hy1, by simpa using hy2, Or.inr (Or.inl ?_)⟩
      simp only [Complex.add_re, Complex.ofReal_re, Complex.mul_re, Complex.I_re, Complex.ofReal_im, Complex.I_im,
        mul_zero, sub_zero, add_zero, Complex.add_im, Complex.mul_im, mul_one, zero_add]
      linarith [hy3'.1, hy3'.2]
    · have hD3 : 0 ≤ ω.im ∧ R ≤ ω.re := by
        rcases h3 with h | h | h
        · exact absurd h hD1
        · exact absurd h hD2
        · exact h
      have hyR : ω.im < R := not_le.1 hD1
      have hy' := hy5 hyR
      refine hmk (ω.re + δ) (by rw [add_sub_cancel_left, abs_of_pos hδ0]; linarith)
        ⟨by simpa using hy1, by simpa using hy2, Or.inr (Or.inr ⟨?_, ?_⟩)⟩
      · simp only [Complex.add_im, Complex.ofReal_im, Complex.mul_im, Complex.ofReal_re, Complex.I_im, Complex.I_re,
          mul_one, mul_zero, zero_add, add_zero]
        rw [hy']; linarith [hD3.1]
      · simp only [Complex.add_re, Complex.ofReal_re, Complex.mul_re, Complex.I_re, Complex.ofReal_im, Complex.I_im,
          mul_zero]
        linarith [hD3.2]

theorem tauR_line (R : ℝ) {ω : ℂ} (h : ω.im = R) : tauR R ω = 0 := by
  unfold tauR; rw [h, sub_self]; exact max_eq_left (min_le_left _ _)

theorem UhorD_inv (R l : ℝ) : ∀ z ∈ UhorD R l, ∀ t : ℝ, 0 ≤ t → z + (t : ℂ) ∈ UhorD R l := by
  rintro z ⟨h1', h2', h3' | h3'⟩ t ht
  · exact ⟨by simpa using h1', by simpa using h2', Or.inl (by simpa using h3')⟩
  · exact ⟨by simpa using h1', by simpa using h2', Or.inr (by simp; linarith)⟩

theorem ray_path (ω : ℂ) (t : ℝ) : ray (ω.re - ω.im) (ω.im + t) = ω + (t : ℂ) * cdir := by
  apply Complex.ext <;> simp [ray_re, ray_im, cdir] <;> ring

theorem diag_unique (R m l : ℝ) (hR : 0 < R) (hRl : R < l) (hm : 0 < m) (hW : DiagInv R (OmD R m l))
    (a1 a2 a3 : ℂ → ℂ) (h1 : ContinuousOn a1 (OmD R m l)) (h2 : ContinuousOn a2 (OmD R m l))
    (h3 : ContinuousOn a3 (OmD R m l)) (hb1 : ∀ ω ∈ OmD R m l, ‖a1 ω‖ ≤ 1 / 32)
    (hb2 : ∀ ω ∈ OmD R m l, ‖a2 ω‖ ≤ 1 / 32) (hb3 : ∀ ω ∈ OmD R m l, ‖a3 ω‖ ≤ 1 / 32)
    (e : OmD R m l →ᵇ ℂ) (hn : ‖e‖ ≤ 1 / 2) (hf : ∀ ω, e ω = TopD R (OmD R m l) hW a1 a2 a3 e ω)
    (e' : ℂ → ℂ) (hc' : ContinuousOn e' (OmD R m l)) (hb' : ∀ ω ∈ OmD R m l, ‖e' ω‖ ≤ 1 / 2)
    (hd' : ∀ ω ∈ OiD R m l, HasDerivAt e' (e' ω + bfun (a1 ω) (a2 ω) (a3 ω) (e' ω)) ω) :
    ∀ ω ∈ OmD R m l, e' ω = extW (OmD R m l) e ω := by
  have hUW : OiD R m l ⊆ (OmD R m l) := OiD_subset R m l
  set g : C((OmD R m l), ℂ) := ⟨fun ω => e' ω.1, continuousOn_iff_continuous_domRestrict.1 hc'⟩ with hg
  set ê : (OmD R m l) →ᵇ ℂ := BoundedContinuousFunction.mkOfBound g 1 (fun x y => by
    calc dist (g x) (g y) ≤ ‖g x‖ + ‖g y‖ := dist_le_norm_add_norm _ _
      _ ≤ 1 := by
        have hx := hb' x.1 x.2
        have hy := hb' y.1 y.2
        show ‖e' x.1‖ + ‖e' y.1‖ ≤ 1
        linarith) with hê
  have hbê : ∀ x, ‖(ê : (OmD R m l) → ℂ) x‖ ≤ 1 / 2 := fun x => hb' x.1 x.2
  have hnê : ‖ê‖ ≤ 1 / 2 := (BoundedContinuousFunction.norm_le (by norm_num)).2 hbê
  have hext : ∀ z ∈ (OmD R m l), extW (OmD R m l) ê z = e' z := fun z hz => by rw [extW_of_mem _ _ z hz]; rfl
  set Ψ := TopD R (OmD R m l) hW a1 a2 a3 ê with hΨ
  have hΨc : Continuous Ψ := TopD_continuous R (OmD R m l) hW a1 a2 a3 ê h1 h2 h3 ê.continuous hb1 hb2 hb3 hbê
  have hΨext : ContinuousOn (extW (OmD R m l) Ψ) (OmD R m l) := extW_continuousOn (OmD R m l) Ψ hΨc
  have hΨeq : ∀ z (hz : z ∈ (OmD R m l)), extW (OmD R m l) Ψ z = Ψ ⟨z, hz⟩ := fun z hz => by simp [extW, hz]
  -- the horizontal part
  have hhor : ∀ ω ∈ UhorD R l, e' ω = extW (OmD R m l) Ψ ω := by
    intro ω hω
    have hsub : UhorD R l ⊆ OiD R m l := UhorD_subset R m l hm.le
    have hsubW : UhorD R l ⊆ (OmD R m l) := hsub.trans hUW
    have hint := ode_to_integral (UhorD R l) (UhorD_inv R l) a1 a2 a3 (h1.mono hsubW) (h2.mono hsubW)
      (h3.mono hsubW) (fun z hz => hb1 z (hsubW hz)) (fun z hz => hb2 z (hsubW hz)) (fun z hz => hb3 z (hsubW hz))
      e' (hc'.mono hsubW) (fun z hz => hb' z (hsubW hz))
      (fun z hz => hd' z (hsub (interior_subset hz))) (by rw [(UhorD_isOpen R l).interior_eq]; exact hω)
    rw [hint, hΨeq ω (hsubW hω), hΨ, TopD_eq_horizontal R (OmD R m l) hW a1 a2 a3 ê ω (hsubW hω) (tauR_zero_of_hor R l hR hω)]
    congr 1
    refine setIntegral_congr_fun measurableSet_Ioi (fun t ht => ?_)
    have hzt : ω + (t : ℂ) ∈ (OmD R m l) := hsubW (UhorD_inv R l ω hω t (le_of_lt ht))
    rw [hext _ hzt]
  -- the line `Im = R` to the left of `−R`
  have hline : ∀ p : ℂ, p.im = R → p.re - p.im < -2 * R → e' p = extW (OmD R m l) Ψ p := by
    intro p hp1 hp2
    have hpO : p ∈ OiD R m l := ⟨by linarith, by linarith, Or.inr (Or.inl hp2)⟩
    set z : ℕ → ℂ := fun k => p + (((1 : ℝ) / ((k : ℝ) + 1) : ℝ) : ℂ) * Complex.I with hz
    have hzt : Tendsto z atTop (𝓝 p) := by
      have h0 : Tendsto (fun k : ℕ => (((1 : ℝ) / ((k : ℝ) + 1) : ℝ) : ℂ) * Complex.I) atTop (𝓝 0) := by
        have := (Complex.continuous_ofReal.tendsto 0).comp tendsto_one_div_add_atTop_nhds_zero_nat
        simpa using this.mul_const Complex.I
      have h1 := h0.const_add p
      rwa [add_zero] at h1
    have hev : ∀ᶠ k : ℕ in atTop, z k ∈ UhorD R l := by
      have := (tendsto_one_div_add_atTop_nhds_zero_nat (𝕜 := ℝ)).eventually (gt_mem_nhds (sub_pos.2 hRl))
      filter_upwards [this] with k hk
      have hpos : (0 : ℝ) < 1 / ((k : ℝ) + 1) := by positivity
      have e1 : (z k).im = p.im + 1 / ((k : ℝ) + 1) := by simp only [hz]; exact shift_im _ _
      refine ⟨?_, ?_, Or.inl ?_⟩ <;> rw [e1] <;> linarith
    have hpW : p ∈ (OmD R m l) := hUW hpO
    have hcl : p ∈ closure (UhorD R l) := mem_closure_of_tendsto hzt hev
    have hEq : EqOn e' (extW (OmD R m l) Ψ) (insert p (UhorD R l)) := by
      refine EqOn.of_subset_closure (s := UhorD R l) (fun z hz => hhor z hz)
        (hc'.mono (insert_subset hpW (UhorD_subset R m l hm.le |>.trans hUW)))
        (hΨext.mono (insert_subset hpW (UhorD_subset R m l hm.le |>.trans hUW))) (subset_insert _ _) ?_
      intro q hq
      rcases hq with rfl | hq
      · exact hcl
      · exact subset_closure hq
    exact hEq (mem_insert _ _)
  -- the diagonal part
  have hGd : ContinuousOn (fun z : ℂ => bfun (a1 z) (a2 z) (a3 z) (extW (OmD R m l) ê z)) (OmD R m l) :=
    Bf_continuousOn R m l a1 a2 a3 h1 h2 h3 hb1 hb3 ê ê.continuous hbê
  have hdiag : ∀ ω ∈ OcdD R m, e' ω = extW (OmD R m l) Ψ ω := by
    intro ω hω
    have hωW : ω ∈ (OmD R m l) := hUW (OcdD_subset R m l hRl.le hω)
    obtain ⟨τ, hτdef⟩ : ∃ τ : ℝ, τ = R - ω.im := ⟨_, rfl⟩
    have hτ0 : 0 < τ := by rw [hτdef]; linarith [hω.2.1]
    set f : ℂ → ℂ := extW (OmD R m l) ê with hfdef
    set G : ℂ → ℂ := fun z => Complex.exp (-z) * bfun (a1 z) (a2 z) (a3 z) (f z) with hGdef
    have hfd : ∀ z ∈ OiD R m l, HasDerivAt f (f z + bfun (a1 z) (a2 z) (a3 z) (f z)) z := by
      intro z hz
      have hev : f =ᶠ[𝓝 z] e' := by
        filter_upwards [(OiD_isOpen R m l).mem_nhds hz] with w hw
        exact hext w (hUW hw)
      have := (hd' z hz).congr_of_eventuallyEq hev
      rwa [← hext z (hUW hz)] at this
    have hray : ∀ t ∈ Icc 0 τ, ω + (t : ℂ) * cdir ∈ OiD R m l := by
      intro t ht
      obtain ⟨h1', h2', h3'⟩ := hω
      have him : (ω + (t : ℂ) * cdir).im = ω.im + t := by simp [cdir]
      have hre : (ω + (t : ℂ) * cdir).re = ω.re + t := by simp [cdir]
      refine ⟨by rw [him]; linarith [ht.1], by rw [him]; linarith [ht.2], Or.inr (Or.inl ?_)⟩
      rw [him, hre]; linarith
    have hpath : ∀ t : ℝ, HasDerivAt (fun t : ℝ => ω + (t : ℂ) * cdir) cdir t := fun t => by
      simpa using (((hasDerivAt_id t).ofReal_comp.mul_const cdir).const_add ω)
    have hφ : ∀ t ∈ Icc 0 τ, HasDerivAt (fun t : ℝ => Complex.exp (-(ω + (t : ℂ) * cdir)) * f (ω + (t : ℂ) * cdir))
        (cdir * G (ω + (t : ℂ) * cdir)) t := by
      intro t ht
      have hz := hray t ht
      have hF := (hfd _ hz).scomp t (hpath t)
      have hE := (Complex.hasDerivAt_exp (-(ω + (t : ℂ) * cdir))).scomp t (hpath t).neg
      refine (hE.mul hF).congr_deriv ?_
      simp only [hGdef, smul_eq_mul, Function.comp_apply, Pi.neg_apply]
      ring
    have hGc : ContinuousOn G (OmD R m l) := (Complex.continuous_exp.comp continuous_neg).continuousOn.mul hGd
    have hcontφ' : ContinuousOn (fun t : ℝ => cdir * G (ω + (t : ℂ) * cdir)) (uIcc 0 τ) := by
      refine continuousOn_const.mul (hGc.comp (by fun_prop) (fun t ht => ?_))
      rw [uIcc_of_le hτ0.le] at ht
      exact hUW (hray t ht)
    have hftc := intervalIntegral.integral_eq_sub_of_hasDerivAt
      (f := fun t : ℝ => Complex.exp (-(ω + (t : ℂ) * cdir)) * f (ω + (t : ℂ) * cdir))
      (fun t ht => hφ t (by rwa [uIcc_of_le hτ0.le] at ht)) hcontφ'.intervalIntegrable
    have hJ : Jd G R ω = ∫ t in (0 : ℝ)..τ, cdir * G (ω + (t : ℂ) * cdir) := by
      have hsh := intervalIntegral.integral_comp_add_left (fun σ : ℝ => G (ray (ω.re - ω.im) σ) * cdir)
        (a := 0) (b := τ) ω.im
      have e1 : ω.im + τ = R := by rw [hτdef]; ring
      rw [add_zero, e1] at hsh
      unfold Jd
      rw [← hsh]
      refine intervalIntegral.integral_congr (fun t _ => ?_)
      simp only [ray_path]; ring
    set p : ℂ := ω + (τ : ℂ) * cdir with hpdef
    have hp1 : p.im = R := by simp [hpdef, cdir, hτdef]
    have hp2 : p.re - p.im < -2 * R := by
      have : p.re - p.im = ω.re - ω.im := by simp [hpdef, cdir]
      rw [this]; exact hω.2.2
    have hpW : p ∈ (OmD R m l) := hUW (hray τ ⟨hτ0.le, le_rfl⟩)
    have hfp : f p = Ψ ⟨p, hpW⟩ := by rw [hext p hpW, hline p hp1 hp2, hΨeq p hpW]
    have hΨp : Ψ ⟨p, hpW⟩ = -(Complex.exp p * Hd G R p) :=
      TopD_eq_Hd R (OmD R m l) hW a1 a2 a3 ê h1 h2 h3 ê.continuous hb1 hb2 hb3 hbê p hpW hp1.le
        (by rw [tauR_line R hp1, hp1]; ring)
    have hHdp : Hd G R p = Kd G R (ω.re - ω.im + R) := by
      unfold Hd Jd
      rw [hp1, intervalIntegral.integral_same, zero_add]
      have h3 : p.re - R = ω.re - ω.im := by
        have h4 : p.re = ω.re + τ := by simp [hpdef, cdir]
        rw [h4, hτdef]; ring
      rw [h3]
    have hΨω : Ψ ⟨ω, hωW⟩ = -(Complex.exp ω * Hd G R ω) :=
      TopD_eq_Hd R (OmD R m l) hW a1 a2 a3 ê h1 h2 h3 ê.continuous hb1 hb2 hb3 hbê ω hωW hω.2.1.le (tauR_Ocd R m hR hω)
    have hexp : Complex.exp ω * Complex.exp (-ω) = 1 := by rw [← Complex.exp_add]; simp
    have hexp' : Complex.exp p * Complex.exp (-p) = 1 := by rw [← Complex.exp_add]; simp
    have hφτ : Complex.exp (-(ω + (τ : ℂ) * cdir)) * f (ω + (τ : ℂ) * cdir) = -Kd G R (ω.re - ω.im + R) := by
      rw [← hpdef, hfp, hΨp, hHdp]
      linear_combination (-(Kd G R (ω.re - ω.im + R))) * hexp'
    have hφ0 : Complex.exp (-(ω + ((0 : ℝ) : ℂ) * cdir)) * f (ω + ((0 : ℝ) : ℂ) * cdir) =
        Complex.exp (-ω) * f ω := by simp
    rw [hφτ, hφ0, ← hJ] at hftc
    have : f ω = -(Complex.exp ω * Hd G R ω) := by
      unfold Hd
      linear_combination (Complex.exp ω) * hftc + (-(f ω)) * hexp
    rw [hΨeq ω hωW, hΨω, ← this]
    exact (hext ω hωW).symm
  have hall : ∀ ω ∈ OiD R m l, e' ω = extW (OmD R m l) Ψ ω := by
    intro ω hω
    rcases OiD_cases R m l hR hRl hω with h | h | h
    · exact hhor ω h
    · exact hdiag ω h
    · exact hline ω h.1 h.2
  have hEqW : EqOn e' (extW (OmD R m l) Ψ) (OmD R m l) :=
    EqOn.of_subset_closure hall hc' hΨext hUW (OmD_subset_closure R m l hR hRl hm)
  have hfix : ∀ ω : (OmD R m l), ê ω = Ψ ω := fun ω => by
    have := hEqW ω.2
    rw [hΨeq ω.1 ω.2] at this
    exact this
  obtain ⟨e0, -, -, huniq, -⟩ := diag_fixed R (OmD R m l) hW a1 a2 a3 h1 h2 h3 hb1 hb2 hb3
  have h1' : ê = e0 := huniq ê hnê hfix
  have h2' : e = e0 := huniq e hn hf
  intro ω hω
  rw [← hext ω hω, h1', ← h2']

end DSS.Strip

-- ===== StripDiagInst =====

/-!
# The coefficients `a_i` on Ω_c, in the variable conjugated to Ω₁ (#1329, leandiag)

`OcD R M L` is the note's Ω_c in the closed slit strip `−Mπ ≤ Im ω ≤ Lπ`: `Im ω ≤ −R`, or `Re ω + Im ω ≤ −2R`, or
`−R ≤ Im ω ≤ 0` and `Re ω ≥ R`.  Complex conjugation maps it onto `OmD R (Lπ) (Mπ)` (`OmD_conj`), the Ω₁-shaped set of
`StripDiagHolo.lean`, with the strip's two heights exchanged.

The inverse of `ω` on Ω_c is `ZcR`: `Zst` for `Re ω ≤ −R` (the closed strip without the slit) and `Zlo` for `Re ω > −R`
(there `Im ω ≤ 0`, below the slit).  The two agree where both are defined (`Zlo_eq_Zst`).  The coefficients of the equation
for `E` on Ω_c are `a_i(ZcR ω)`; for the Ω₁-shaped problem they are `aC_i ω = conj (a_i(ZcR (conj ω)))`.

* `ZcR_continuousOn`, `ZcR_ne_one`: continuity of `ZcR` on Ω_c and `ζ ≠ 1`.
* `ZcR_ai_bound`: `|a_i| ≤ 1/32` on Ω_c (`Wlo_ai_bound` for `Re ω > −R`, Lemma 1 in the strip and an approach from
  inside for `Re ω ≤ −R`).
* `aC_*`: continuity, holomorphy in the interior and realness on the line `Im = Mπ` of the conjugated coefficients.
-/

set_option autoImplicit false

namespace DSS.Strip

open Real Set Filter Topology Metric
open scoped ComplexConjugate
open BoundedContinuousFunction
open DSS.EchoFreeContract (bfun)

/-- The note's Ω_c in the closed slit strip. -/
def OcD (R M L : ℝ) : Set ℂ :=
  {ω | -(M * π) ≤ ω.im ∧ ω.im ≤ L * π ∧ (ω.im ≤ -R ∨ ω.re + ω.im ≤ -2 * R ∨ (ω.im ≤ 0 ∧ R ≤ ω.re))}

/-- The open core of Ω_c. -/
def OiC (R M L : ℝ) : Set ℂ :=
  {ω | -(M * π) < ω.im ∧ ω.im < L * π ∧ (ω.im < -R ∨ ω.re + ω.im < -2 * R ∨ (ω.im < 0 ∧ R < ω.re))}

theorem OmD_conj (R M L : ℝ) (ω : ℂ) : ω ∈ OmD R (L * π) (M * π) ↔ conj ω ∈ OcD R M L := by
  simp only [OmD, OcD, mem_ofPred_eq, Complex.conj_re, Complex.conj_im]
  constructor
  · rintro ⟨h1, h2, h3⟩
    refine ⟨by linarith, by linarith, ?_⟩
    rcases h3 with h | h | h
    · exact Or.inl (by linarith)
    · exact Or.inr (Or.inl (by linarith))
    · exact Or.inr (Or.inr ⟨by linarith [h.1], h.2⟩)
  · rintro ⟨h1, h2, h3⟩
    refine ⟨by linarith, by linarith, ?_⟩
    rcases h3 with h | h | h
    · exact Or.inl (by linarith)
    · exact Or.inr (Or.inl (by linarith))
    · exact Or.inr (Or.inr ⟨by linarith [h.1], h.2⟩)

theorem OiD_conj (R M L : ℝ) (ω : ℂ) : ω ∈ OiD R (L * π) (M * π) ↔ conj ω ∈ OiC R M L := by
  simp only [OiD, OiC, mem_ofPred_eq, Complex.conj_re, Complex.conj_im]
  constructor
  · rintro ⟨h1, h2, h3⟩
    refine ⟨by linarith, by linarith, ?_⟩
    rcases h3 with h | h | h
    · exact Or.inl (by linarith)
    · exact Or.inr (Or.inl (by linarith))
    · exact Or.inr (Or.inr ⟨by linarith [h.1], h.2⟩)
  · rintro ⟨h1, h2, h3⟩
    refine ⟨by linarith, by linarith, ?_⟩
    rcases h3 with h | h | h
    · exact Or.inl (by linarith)
    · exact Or.inr (Or.inl (by linarith))
    · exact Or.inr (Or.inr ⟨by linarith [h.1], h.2⟩)

theorem OcD_isClosed (R M L : ℝ) : IsClosed (OcD R M L) := by
  unfold OcD
  simp only [ofPred_and, ofPred_or]
  refine (isClosed_le continuous_const Complex.continuous_im).inter
    ((isClosed_le Complex.continuous_im continuous_const).inter
      ((isClosed_le Complex.continuous_im continuous_const).union
        ((isClosed_le (Complex.continuous_re.add Complex.continuous_im) continuous_const).union
          ((isClosed_le Complex.continuous_im continuous_const).inter
            (isClosed_le continuous_const Complex.continuous_re)))))

/-- The inverse of `ω` on Ω_c. -/
noncomputable def ZcR (M L R : ℝ) (ω : ℂ) : ℂ := if ω.re ≤ -R then Zst M L ω else Zlo M L ω

theorem OcD_re_le (R M L : ℝ) (hR : 0 < R) {ω : ℂ} (hω : ω ∈ OcD R M L) (hre : ω.re ≤ -R) :
    ω ∈ Yst M L := by
  obtain ⟨h1, h2, -⟩ := hω
  exact ⟨h1, h2, fun h => by linarith [h.2]⟩

theorem OcD_re_ge (R M L : ℝ) (hR : 0 < R) {ω : ℂ} (hω : ω ∈ OcD R M L) (hre : -R ≤ ω.re) :
    ω ∈ Ylo M := by
  obtain ⟨h1, h2, h3⟩ := hω
  have hy : ω.im ≤ 0 := by
    rcases h3 with h | h | h
    · linarith
    · linarith
    · exact h.1
  refine ⟨h1, hy, fun h => ?_⟩
  rcases h3 with h' | h' | h'
  · rw [h] at h'; simp at h'; linarith
  · rw [h] at h'; simp at h'; linarith
  · rw [h] at h'; simp at h'; linarith

theorem ZcR_continuousOn (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 0 < R) :
    ContinuousOn (ZcR M L R) (OcD R M L) := by
  have hcl := OcD_isClosed R M L
  have hs : IsClosed (OcD R M L ∩ {ω : ℂ | ω.re ≤ -R}) := hcl.inter (isClosed_le Complex.continuous_re continuous_const)
  have ht : IsClosed (OcD R M L ∩ {ω : ℂ | -R ≤ ω.re}) := hcl.inter (isClosed_le continuous_const Complex.continuous_re)
  have hU : OcD R M L = (OcD R M L ∩ {ω : ℂ | ω.re ≤ -R}) ∪ (OcD R M L ∩ {ω : ℂ | -R ≤ ω.re}) := by
    ext ω
    simp only [mem_union, mem_inter_iff, mem_ofPred_eq]
    constructor
    · intro h; rcases le_total ω.re (-R) with h' | h'
      · exact Or.inl ⟨h, h'⟩
      · exact Or.inr ⟨h, h'⟩
    · rintro (h | h) <;> exact h.1
  rw [hU]
  refine ContinuousOn.union_of_isClosed ?_ ?_ hs ht
  · refine ((Zst_package M L hM hL).1.mono (fun ω hω => OcD_re_le R M L hR hω.1 hω.2)).congr (fun ω hω => ?_)
    have h2 : ω.re ≤ -R := hω.2
    simp [ZcR, h2]
  · refine ((Zlo_package M L hM hL).1.mono (fun ω hω => OcD_re_ge R M L hR hω.1 hω.2)).congr (fun ω hω => ?_)
    by_cases h : ω.re ≤ -R
    · have hre : ω.re = -R := le_antisymm h hω.2
      simp only [ZcR, h, ↓reduceIte]
      exact (Zlo_eq_Zst M L hM hL (OcD_re_ge R M L hR hω.1 hω.2) (OcD_re_le R M L hR hω.1 h)).symm
    · simp [ZcR, h]

theorem Zst_ne_one (M L : ℝ) (hM : 0 < M) (hL : 0 < L) {ω : ℂ} (hω : ω ∈ Yst M L) : Zst M L ω - 1 ≠ 0 := by
  intro h
  have h1 : Zst M L ω = 1 := sub_eq_zero.1 h
  have h2 := ((Zst_package M L hM hL).2.1 ω hω).2.1
  rw [h1, omegaML_one M L hM hL] at h2
  exact hω.2.2 ⟨by rw [← h2]; simp, by rw [← h2]; simp⟩

theorem ZcR_ne_one (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 0 < R) {ω : ℂ} (hω : ω ∈ OcD R M L) :
    ZcR M L R ω - 1 ≠ 0 := by
  by_cases h : ω.re ≤ -R
  · simp only [ZcR, h, ↓reduceIte]
    exact Zst_ne_one M L hM hL (OcD_re_le R M L hR hω h)
  · simp only [ZcR, h, ↓reduceIte]
    exact Zlo_ne_one M L hM hL (OcD_re_ge R M L hR hω (not_le.1 h).le)

theorem approach_re (w : ℂ) (σ C : ℝ) (k : ℕ) : (approach w σ C k).re = w.re := by
  unfold approach
  simp only [Complex.add_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im]
  ring

/-- Lemma 1 in the strip on a set `S` of the closed strip with `Re ω < 0`: `|a_i| ≤ 4/d` with `d = min(−Re ω, Nπ/2)`,
inside the open strip by `ai_bound_st`, on the two boundary lines by the approach from inside (the real part, hence `d`,
does not change along it). -/
theorem st_ai_bound_d (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 0 < R)
    (hRM : R < M * π) (hRL : R < L * π) (S : Set ℂ) (hSY : ∀ ω ∈ S, ω ∈ Yst M L)
    (hSre : ∀ ω ∈ S, ω.re < 0)
    (hbot : ∀ ω ∈ S, ω.im = -(M * π) → ∀ k, approach ω 1 R k ∈ S)
    (htop : ∀ ω ∈ S, ω.im = L * π → ∀ k, approach ω (-1) R k ∈ S) :
    ∀ ω ∈ S, ‖aOne M L (Zst M L ω)‖ ≤ 4 / min (-ω.re) ((M + L) * π / 2) ∧
      ‖aTwo M L (Zst M L ω)‖ ≤ 4 / min (-ω.re) ((M + L) * π / 2) ∧
      ‖aThree L (Zst M L ω)‖ ≤ 4 / min (-ω.re) ((M + L) * π / 2) := by
  have hMπ : 0 < M * π := by positivity
  have hLπ : 0 < L * π := by positivity
  have hcont := ai_continuousOn M L hL (Zst M L) S
    (((Zst_package M L hM hL).1).mono (fun ω hω => hSY ω hω)) (fun ω hω => Zst_ne_one M L hM hL (hSY ω hω))
  have hint : ∀ ω ∈ S, -(M * π) < ω.im → ω.im < L * π →
      ‖aOne M L (Zst M L ω)‖ ≤ 4 / min (-ω.re) ((M + L) * π / 2) ∧
      ‖aTwo M L (Zst M L ω)‖ ≤ 4 / min (-ω.re) ((M + L) * π / 2) ∧
      ‖aThree L (Zst M L ω)‖ ≤ 4 / min (-ω.re) ((M + L) * π / 2) := by
    intro ω hω h0 h1
    have hS : ω ∈ stripSet M L := ⟨⟨h0, h1⟩, fun h => (hSY ω hω).2.2 h⟩
    have hre := hSre ω hω
    have hdpos : 0 < min (-ω.re) ((M + L) * π / 2) := lt_min (by linarith) (by positivity)
    have hdω : min (-ω.re) ((M + L) * π / 2) ≤ ‖ω‖ := by
      have := Complex.abs_re_le_norm ω
      rw [abs_of_neg hre] at this
      exact (min_le_left _ _).trans this
    exact ai_bound_st M L hM hL hdpos hdω
      (by have := min_le_right (-ω.re) ((M + L) * π / 2); linarith) hre.le hS
  intro ω hω
  by_cases hp : -(M * π) < ω.im ∧ ω.im < L * π
  · exact hint ω hω hp.1 hp.2
  · have hb : ω.im = -(M * π) ∨ ω.im = L * π := by
      by_contra hcon
      push Not at hcon
      exact hp ⟨lt_of_le_of_ne (hSY ω hω).1 (Ne.symm hcon.1), lt_of_le_of_ne (hSY ω hω).2.1 hcon.2⟩
    rcases hb with hb | hb
    · have hk := hbot ω hω hb
      have hint' : ∀ k, -(M * π) < (approach ω 1 R k).im ∧ (approach ω 1 R k).im < L * π := by
        intro k
        have hi := approach_im ω 1 R k
        have h1' := approach_pos R hR k
        have h2' := approach_le R hR k
        exact ⟨by rw [hi]; linarith, by rw [hi]; linarith⟩
      have hr : ∀ k, (approach ω 1 R k).re = ω.re := fun k => approach_re ω 1 R k
      refine ⟨norm_le_of_approach S _ hcont.1 ω hω _ hk (approach_tendsto ω 1 R) _
        (fun k => by have := (hint _ (hk k) (hint' k).1 (hint' k).2).1; rwa [hr k] at this),
        norm_le_of_approach S _ hcont.2.1 ω hω _ hk (approach_tendsto ω 1 R) _
        (fun k => by have := (hint _ (hk k) (hint' k).1 (hint' k).2).2.1; rwa [hr k] at this),
        norm_le_of_approach S _ hcont.2.2 ω hω _ hk (approach_tendsto ω 1 R) _
        (fun k => by have := (hint _ (hk k) (hint' k).1 (hint' k).2).2.2; rwa [hr k] at this)⟩
    · have hk := htop ω hω hb
      have hint' : ∀ k, -(M * π) < (approach ω (-1) R k).im ∧ (approach ω (-1) R k).im < L * π := by
        intro k
        have hi := approach_im ω (-1) R k
        have h1' := approach_pos R hR k
        have h2' := approach_le R hR k
        exact ⟨by rw [hi]; linarith, by rw [hi]; linarith⟩
      have hr : ∀ k, (approach ω (-1) R k).re = ω.re := fun k => approach_re ω (-1) R k
      refine ⟨norm_le_of_approach S _ hcont.1 ω hω _ hk (approach_tendsto ω (-1) R) _
        (fun k => by have := (hint _ (hk k) (hint' k).1 (hint' k).2).1; rwa [hr k] at this),
        norm_le_of_approach S _ hcont.2.1 ω hω _ hk (approach_tendsto ω (-1) R) _
        (fun k => by have := (hint _ (hk k) (hint' k).1 (hint' k).2).2.1; rwa [hr k] at this),
        norm_le_of_approach S _ hcont.2.2 ω hω _ hk (approach_tendsto ω (-1) R) _
        (fun k => by have := (hint _ (hk k) (hint' k).1 (hint' k).2).2.2; rwa [hr k] at this)⟩

theorem st_ai_bound_cone (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 128 ≤ R) (hRL : R ≤ L) (hRM : R ≤ M) :
    ∀ ω ∈ OcD R M L, ω.re ≤ -R → ‖aOne M L (Zst M L ω)‖ ≤ 4 / min (-ω.re) ((M + L) * π / 2) ∧
      ‖aTwo M L (Zst M L ω)‖ ≤ 4 / min (-ω.re) ((M + L) * π / 2) ∧
      ‖aThree L (Zst M L ω)‖ ≤ 4 / min (-ω.re) ((M + L) * π / 2) := by
  have hR0 : 0 < R := by linarith
  have hπ := Real.pi_gt_three
  have hMπ : 2 * R ≤ M * π := by nlinarith
  have hLπ : 2 * R ≤ L * π := by nlinarith
  intro ω hω h
  have hS := st_ai_bound_d M L R hM hL hR0 (by linarith) (by linarith)
    (OcD R M L ∩ {ω : ℂ | ω.re ≤ -R}) (fun ω hω => OcD_re_le R M L hR0 hω.1 hω.2)
    (fun ω hω => by have h2 : ω.re ≤ -R := hω.2; linarith)
    (fun ω hω hb k => by
      have hi := approach_im ω 1 R k
      have hr := approach_re ω 1 R k
      have h1' := approach_pos R hR0 k
      have h2' := approach_le R hR0 k
      refine ⟨⟨?_, ?_, Or.inl ?_⟩, ?_⟩
      · rw [hi]; linarith [hb]
      · rw [hi]; linarith [hb]
      · rw [hi]; linarith [hb]
      · show (approach ω 1 R k).re ≤ -R
        rw [hr]; exact hω.2)
    (fun ω hω ht k => by
      have hi := approach_im ω (-1) R k
      have hr := approach_re ω (-1) R k
      have h1' := approach_pos R hR0 k
      have h2' := approach_le R hR0 k
      obtain ⟨⟨a1, a2, a3⟩, a4⟩ := hω
      have hd2 : ω.re + ω.im ≤ -2 * R := by
        rcases a3 with h' | h' | h'
        · exfalso; linarith [ht]
        · exact h'
        · exfalso; linarith [h'.1, ht]
      refine ⟨⟨?_, ?_, Or.inr (Or.inl ?_)⟩, ?_⟩
      · rw [hi]; linarith
      · rw [hi]; linarith
      · rw [hr, hi]; linarith
      · show (approach ω (-1) R k).re ≤ -R
        rw [hr]; exact a4)
    ω ⟨hω, h⟩
  exact hS

theorem ZcR_ai_bound (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 128 ≤ R) (hRL : R ≤ L) (hRM : R ≤ M) :
    ∀ ω ∈ OcD R M L, ‖aOne M L (ZcR M L R ω)‖ ≤ 1 / 32 ∧ ‖aTwo M L (ZcR M L R ω)‖ ≤ 1 / 32 ∧
      ‖aThree L (ZcR M L R ω)‖ ≤ 1 / 32 := by
  have hR0 : 0 < R := by linarith
  have hπ := Real.pi_gt_three
  have hMπ : 2 * R ≤ M * π := by nlinarith
  have hLπ : 2 * R ≤ L * π := by nlinarith
  intro ω hω
  by_cases h : ω.re ≤ -R
  · simp only [ZcR, h, ↓reduceIte]
    have hS := st_ai_bound_cone M L R hM hL hR hRL hRM ω hω h
    have hmin : (128 : ℝ) ≤ min (-ω.re) ((M + L) * π / 2) := le_min (by linarith) (by nlinarith)
    have h4 : 4 / min (-ω.re) ((M + L) * π / 2) ≤ 1 / 32 := by
      rw [div_le_div_iff₀ (by linarith) (by norm_num)]; linarith
    exact ⟨hS.1.trans h4, hS.2.1.trans h4, hS.2.2.trans h4⟩
  · simp only [ZcR, h, ↓reduceIte]
    have hWlo : ω ∈ Wlo R M := by
      obtain ⟨h1, h2, h3⟩ := hω
      push Not at h
      rcases h3 with h' | h' | h'
      · exact Or.inl ⟨h1, h'⟩
      · exact Or.inl ⟨h1, by linarith⟩
      · by_cases hy : ω.im < -R
        · exact Or.inl ⟨h1, hy.le⟩
        · exact Or.inr ⟨by linarith, h'.1, h'.2⟩
    exact Wlo_ai_bound M L R hM hL hR hRL hRM ω hWlo

theorem OiC_isOpen (R M L : ℝ) : IsOpen (OiC R M L) := by
  unfold OiC
  simp only [ofPred_and, ofPred_or]
  refine (isOpen_lt continuous_const Complex.continuous_im).inter
    ((isOpen_lt Complex.continuous_im continuous_const).inter
      ((isOpen_lt Complex.continuous_im continuous_const).union
        ((isOpen_lt (Complex.continuous_re.add Complex.continuous_im) continuous_const).union
          ((isOpen_lt Complex.continuous_im continuous_const).inter
            (isOpen_lt continuous_const Complex.continuous_re)))))

theorem OiC_subset (R M L : ℝ) : OiC R M L ⊆ OcD R M L := by
  rintro ω ⟨h1, h2, h3 | h3 | h3⟩
  · exact ⟨h1.le, h2.le, Or.inl h3.le⟩
  · exact ⟨h1.le, h2.le, Or.inr (Or.inl h3.le)⟩
  · exact ⟨h1.le, h2.le, Or.inr (Or.inr ⟨h3.1.le, h3.2.le⟩)⟩

theorem OiC_strip (R M L : ℝ) (hR : 0 < R) {ω : ℂ} (hω : ω ∈ OiC R M L) : ω ∈ stripSet M L := by
  obtain ⟨h1, h2, h3⟩ := hω
  refine ⟨⟨h1, h2⟩, fun h => ?_⟩
  rcases h3 with h' | h' | h'
  · linarith [h.1]
  · linarith [h.1, h.2]
  · linarith [h.1, h'.1]

theorem OiC_Yst (R M L : ℝ) (hR : 0 < R) {ω : ℂ} (hω : ω ∈ OiC R M L) : ω ∈ Yst M L :=
  ⟨(OiC_strip R M L hR hω).1.1.le, (OiC_strip R M L hR hω).1.2.le, (OiC_strip R M L hR hω).2⟩

/-- The coefficients of the equation for the Ω₁-shaped problem. -/
noncomputable def aC1 (M L R : ℝ) (ω : ℂ) : ℂ := conj (aOne M L (ZcR M L R (conj ω)))
noncomputable def aC2 (M L R : ℝ) (ω : ℂ) : ℂ := conj (aTwo M L (ZcR M L R (conj ω)))
noncomputable def aC3 (M L R : ℝ) (ω : ℂ) : ℂ := conj (aThree L (ZcR M L R (conj ω)))

theorem aC_continuousOn (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 0 < R) :
    ContinuousOn (aC1 M L R) (OmD R (L * π) (M * π)) ∧ ContinuousOn (aC2 M L R) (OmD R (L * π) (M * π)) ∧
      ContinuousOn (aC3 M L R) (OmD R (L * π) (M * π)) := by
  have hc := ai_continuousOn M L hL (ZcR M L R) (OcD R M L) (ZcR_continuousOn M L R hM hL hR)
    (fun ω hω => ZcR_ne_one M L R hM hL hR hω)
  have hmaps : MapsTo conj (OmD R (L * π) (M * π)) (OcD R M L) := fun ω hω => (OmD_conj R M L ω).1 hω
  have hcj : ContinuousOn conj (OmD R (L * π) (M * π)) := Complex.continuous_conj.continuousOn
  exact ⟨Complex.continuous_conj.comp_continuousOn (hc.1.comp hcj hmaps),
    Complex.continuous_conj.comp_continuousOn (hc.2.1.comp hcj hmaps),
    Complex.continuous_conj.comp_continuousOn (hc.2.2.comp hcj hmaps)⟩

theorem aC_bound (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 128 ≤ R) (hRL : R ≤ L) (hRM : R ≤ M) :
    ∀ ω ∈ OmD R (L * π) (M * π), ‖aC1 M L R ω‖ ≤ 1 / 32 ∧ ‖aC2 M L R ω‖ ≤ 1 / 32 ∧ ‖aC3 M L R ω‖ ≤ 1 / 32 := by
  intro ω hω
  obtain ⟨a, b, c⟩ := ZcR_ai_bound M L R hM hL hR hRL hRM (conj ω) ((OmD_conj R M L ω).1 hω)
  exact ⟨by simpa [aC1] using a, by simpa [aC2] using b, by simpa [aC3] using c⟩

theorem ZcR_eq_Zst (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 0 < R) {ω : ℂ} (hω : ω ∈ OiC R M L) :
    ZcR M L R ω = Zst M L ω := by
  by_cases h : ω.re ≤ -R
  · simp [ZcR, h]
  · simp only [ZcR, h, ↓reduceIte]
    exact Zlo_eq_Zst M L hM hL (OcD_re_ge R M L hR (OiC_subset R M L hω) (not_le.1 h).le)
      (OiC_Yst R M L hR hω)

theorem aC_differentiableOn (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 0 < R) :
    DifferentiableOn ℂ (aC1 M L R) (OiD R (L * π) (M * π)) ∧
      DifferentiableOn ℂ (aC2 M L R) (OiD R (L * π) (M * π)) ∧
      DifferentiableOn ℂ (aC3 M L R) (OiD R (L * π) (M * π)) := by
  have hZ : DifferentiableOn ℂ (Zst M L) (OiC R M L) :=
    ((Zst_package M L hM hL).2.2).mono (fun ω hω => ⟨OiC_strip R M L hR hω, OiC_Yst R M L hR hω⟩)
  have hne : ∀ ω ∈ OiC R M L, Zst M L ω - 1 ≠ 0 := fun ω hω =>
    Zst_ne_one M L hM hL (OiC_Yst R M L hR hω)
  have hd := ai_differentiableOn M L hL (Zst M L) (OiC R M L) hZ hne
  have hopen := OiC_isOpen R M L
  have key : ∀ {F : ℂ → ℂ}, DifferentiableOn ℂ F (OiC R M L) →
      DifferentiableOn ℂ (fun ω => conj (F (conj ω))) (OiD R (L * π) (M * π)) := by
    intro F hF ω hω
    have hcω : conj ω ∈ OiC R M L := (OiD_conj R M L ω).1 hω
    have hat : DifferentiableAt ℂ F (conj ω) := hF.differentiableAt (hopen.mem_nhds hcω)
    have h2 := hat.conj_conj
    rw [Complex.conj_conj] at h2
    exact h2.differentiableWithinAt
  have e : ∀ {G : ℂ → ℂ}, (∀ ω ∈ OiC R M L, G (ZcR M L R ω) = G (Zst M L ω)) →
      ∀ ω ∈ OiD R (L * π) (M * π), (conj (G (ZcR M L R (conj ω)))) = conj (G (Zst M L (conj ω))) := by
    intro G hG ω hω
    rw [hG _ ((OiD_conj R M L ω).1 hω)]
  refine ⟨(key hd.1).congr (fun ω hω => ?_), (key hd.2.1).congr (fun ω hω => ?_),
    (key hd.2.2).congr (fun ω hω => ?_)⟩
  · simp only [aC1, ZcR_eq_Zst M L R hM hL hR ((OiD_conj R M L ω).1 hω)]
  · simp only [aC2, ZcR_eq_Zst M L R hM hL hR ((OiD_conj R M L ω).1 hω)]
  · simp only [aC3, ZcR_eq_Zst M L R hM hL hR ((OiD_conj R M L ω).1 hω)]

theorem aC_real (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 0 < R) {ω : ℂ} (hω : ω ∈ OmD R (L * π) (M * π))
    (him : ω.im = M * π) :
    (aC1 M L R ω).im = 0 ∧ (aC2 M L R ω).im = 0 ∧ (aC3 M L R ω).im = 0 := by
  have hc : conj ω ∈ OcD R M L := (OmD_conj R M L ω).1 hω
  have hci : (conj ω).im = -(M * π) := by simp [him]
  have hreal : (ZcR M L R (conj ω)).im = 0 := by
    by_cases h : (conj ω).re ≤ -R
    · simp only [ZcR, h, ↓reduceIte]
      obtain ⟨x, -, -, hx⟩ := (boundary_values M L hM hL).2.1 (conj ω) (OcD_re_le R M L hR hc h) hci
      rw [hx]; simp
    · simp only [ZcR, h, ↓reduceIte]
      have hY := OcD_re_ge R M L hR hc (not_le.1 h).le
      refine ((Zlo_package M L hM hL).2.1 _ hY).2.2.2.1 ?_
      intro hS
      have := hS.1.1
      rw [hci] at this
      exact lt_irrefl _ this
  obtain ⟨r1, r2, r3⟩ := ai_real M L hreal
  refine ⟨?_, ?_, ?_⟩
  · simp [aC1, r1]
  · simp [aC2, r2]
  · simp [aC3, r3]

/-- The fixed point of the operator on the Ω₁-shaped set `OmD R (Lπ) (Mπ)` for the coefficients `aC_i`. -/
theorem cone_solution_data (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 128 ≤ R) (hRL : R ≤ L) (hRM : R ≤ M) :
    ∃ (hW : DiagInv R (OmD R (L * π) (M * π))) (e : OmD R (L * π) (M * π) →ᵇ ℂ), ‖e‖ ≤ 1 / 2 ∧
      (∀ ω, e ω = TopD R (OmD R (L * π) (M * π)) hW (aC1 M L R) (aC2 M L R) (aC3 M L R) e ω) ∧
      (∀ e' : OmD R (L * π) (M * π) →ᵇ ℂ, ‖e'‖ ≤ 1 / 2 →
        (∀ ω, e' ω = TopD R (OmD R (L * π) (M * π)) hW (aC1 M L R) (aC2 M L R) (aC3 M L R) e' ω) → e' = e) ∧
      DifferentiableOn ℂ (extW (OmD R (L * π) (M * π)) e) (OiD R (L * π) (M * π)) ∧
      (∀ ω ∈ OiD R (L * π) (M * π), HasDerivAt (extW (OmD R (L * π) (M * π)) e)
        (extW (OmD R (L * π) (M * π)) e ω + bfun (aC1 M L R ω) (aC2 M L R ω) (aC3 M L R ω)
          (extW (OmD R (L * π) (M * π)) e ω)) ω) ∧
      (∀ ω : OmD R (L * π) (M * π), ω.1.im = M * π → (e ω).im = 0) := by
  have hR0 : 0 < R := by linarith
  have hπ := Real.pi_gt_three
  have hMπ : 2 * R ≤ M * π := by nlinarith
  have hLπ : 2 * R ≤ L * π := by nlinarith
  have hW : DiagInv R (OmD R (L * π) (M * π)) := diagInv_OmD R (L * π) (M * π) hR0 (by linarith) (by positivity)
  obtain ⟨hc1, hc2, hc3⟩ := aC_continuousOn M L R hM hL hR0
  obtain ⟨hd1, hd2, hd3⟩ := aC_differentiableOn M L R hM hL hR0
  have hb : ∀ ω ∈ OmD R (L * π) (M * π), ‖aC1 M L R ω‖ ≤ 1 / 32 ∧ ‖aC2 M L R ω‖ ≤ 1 / 32 ∧
      ‖aC3 M L R ω‖ ≤ 1 / 32 := aC_bound M L R hM hL hR hRL hRM
  obtain ⟨e, hn, hf, hu, hdiff, hode⟩ := diag_main R (L * π) (M * π) hR0 (by linarith) (by positivity) hW
    (aC1 M L R) (aC2 M L R) (aC3 M L R) hc1 hc2 hc3 hd1 hd2 hd3 (fun ω hω => (hb ω hω).1)
    (fun ω hω => (hb ω hω).2.1) (fun ω hω => (hb ω hω).2.2)
  refine ⟨hW, e, hn, hf, hu, hdiff, hode, ?_⟩
  exact diag_real R (OmD R (L * π) (M * π)) hW (aC1 M L R) (aC2 M L R) (aC3 M L R) hc1 hc2 hc3
    (fun ω hω => (hb ω hω).1) (fun ω hω => (hb ω hω).2.1) (fun ω hω => (hb ω hω).2.2) (M * π)
    (fun ω hω him => by
      unfold tauR
      refine max_eq_left ((min_le_left _ _).trans ?_)
      rw [him]; linarith)
    (fun ω hω him => (aC_real M L R hM hL hR0 hω him).1)
    (fun ω hω him => (aC_real M L R hM hL hR0 hω him).2.1)
    (fun ω hω him => (aC_real M L R hM hL hR0 hω him).2.2) e hn hf

end DSS.Strip

-- ===== StripDiagInst1 =====

/-!
# The coefficients `a_i` on Ω₁ and the solution `f_1` on all of it (#1329, leandiag)

The same as `StripDiagInst.lean` for Ω₁ itself, with no conjugation: Ω₁ in the closed slit strip `−Mπ ≤ Im ω ≤ Lπ` is
`OmD R (Mπ) (Lπ)`.  The inverse of `ω` there is `Z1R`: `Zst` for `Re ω ≤ −R` and `Zup` for `Re ω > −R`, where `Im ω ≥ 0`.

* `Z1R_continuousOn`, `Z1R_ai_bound`: continuity and `|a_i| ≤ 1/32`, with `Wup_ai_bound` for `Re ω > −R` and Lemma 1 in the
  strip, extended to the two boundary lines by approach from inside, for `Re ω ≤ −R`.
* `f1_solution`: the solution `f_1` of the note's step 2 on all of Ω₁, with the same properties as `cone_solution` for `f_c`.
-/

set_option autoImplicit false

namespace DSS.Strip

open Real Set Filter Topology Metric
open scoped ComplexConjugate
open BoundedContinuousFunction
open DSS.EchoFreeContract (bfun)

/-- The inverse of `ω` on Ω₁. -/
noncomputable def Z1R (M L R : ℝ) (ω : ℂ) : ℂ := if ω.re ≤ -R then Zst M L ω else Zup M L ω

theorem OmD_isClosed (R m l : ℝ) : IsClosed (OmD R m l) := by
  unfold OmD
  simp only [ofPred_and, ofPred_or]
  refine (isClosed_le continuous_const Complex.continuous_im).inter
    ((isClosed_le Complex.continuous_im continuous_const).inter
      ((isClosed_le continuous_const Complex.continuous_im).union
        ((isClosed_le (Complex.continuous_re.sub Complex.continuous_im) continuous_const).union
          ((isClosed_le continuous_const Complex.continuous_im).inter
            (isClosed_le continuous_const Complex.continuous_re)))))

theorem Om_re_le (R M L : ℝ) (hR : 0 < R) {ω : ℂ} (hω : ω ∈ OmD R (M * π) (L * π)) (hre : ω.re ≤ -R) :
    ω ∈ Yst M L := by
  obtain ⟨h1, h2, -⟩ := hω
  exact ⟨by linarith, h2, fun h => by linarith [h.2]⟩

theorem Om_re_ge (R M L : ℝ) (hR : 0 < R) {ω : ℂ} (hω : ω ∈ OmD R (M * π) (L * π)) (hre : -R ≤ ω.re) :
    ω ∈ Yup L := by
  obtain ⟨h1, h2, h3⟩ := hω
  have hy : 0 ≤ ω.im := by
    rcases h3 with h | h | h
    · linarith
    · linarith
    · exact h.1
  refine ⟨hy, h2, fun h => ?_⟩
  rcases h3 with h' | h' | h'
  · rw [h] at h'; simp at h'; linarith
  · rw [h] at h'; simp at h'; linarith
  · rw [h] at h'; simp at h'; linarith

theorem Z1R_continuousOn (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 0 < R) :
    ContinuousOn (Z1R M L R) (OmD R (M * π) (L * π)) := by
  have hcl := OmD_isClosed R (M * π) (L * π)
  have hs : IsClosed (OmD R (M * π) (L * π) ∩ {ω : ℂ | ω.re ≤ -R}) :=
    hcl.inter (isClosed_le Complex.continuous_re continuous_const)
  have ht : IsClosed (OmD R (M * π) (L * π) ∩ {ω : ℂ | -R ≤ ω.re}) :=
    hcl.inter (isClosed_le continuous_const Complex.continuous_re)
  have hU : OmD R (M * π) (L * π) =
      (OmD R (M * π) (L * π) ∩ {ω : ℂ | ω.re ≤ -R}) ∪ (OmD R (M * π) (L * π) ∩ {ω : ℂ | -R ≤ ω.re}) := by
    ext ω
    simp only [mem_union, mem_inter_iff, mem_ofPred_eq]
    constructor
    · intro h; rcases le_total ω.re (-R) with h' | h'
      · exact Or.inl ⟨h, h'⟩
      · exact Or.inr ⟨h, h'⟩
    · rintro (h | h) <;> exact h.1
  rw [hU]
  refine ContinuousOn.union_of_isClosed ?_ ?_ hs ht
  · refine ((Zst_package M L hM hL).1.mono (fun ω hω => Om_re_le R M L hR hω.1 hω.2)).congr (fun ω hω => ?_)
    have h2 : ω.re ≤ -R := hω.2
    simp [Z1R, h2]
  · refine ((Zup_package M L hM hL).1.mono (fun ω hω => Om_re_ge R M L hR hω.1 hω.2)).congr (fun ω hω => ?_)
    by_cases h : ω.re ≤ -R
    · simp only [Z1R, h, ↓reduceIte]
      exact (Zup_eq_Zst M L hM hL (Om_re_ge R M L hR hω.1 hω.2) (Om_re_le R M L hR hω.1 h)).symm
    · simp [Z1R, h]

theorem Z1R_ne_one (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 0 < R) {ω : ℂ}
    (hω : ω ∈ OmD R (M * π) (L * π)) : Z1R M L R ω - 1 ≠ 0 := by
  by_cases h : ω.re ≤ -R
  · simp only [Z1R, h, ↓reduceIte]
    exact Zst_ne_one M L hM hL (Om_re_le R M L hR hω h)
  · simp only [Z1R, h, ↓reduceIte]
    exact Zup_ne_one M L hM hL (Om_re_ge R M L hR hω (not_le.1 h).le)

theorem st_ai_bound_om (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 128 ≤ R) (hRL : R ≤ L) (hRM : R ≤ M) :
    ∀ ω ∈ OmD R (M * π) (L * π), ω.re ≤ -R → ‖aOne M L (Zst M L ω)‖ ≤ 4 / min (-ω.re) ((M + L) * π / 2) ∧
      ‖aTwo M L (Zst M L ω)‖ ≤ 4 / min (-ω.re) ((M + L) * π / 2) ∧
      ‖aThree L (Zst M L ω)‖ ≤ 4 / min (-ω.re) ((M + L) * π / 2) := by
  have hR0 : 0 < R := by linarith
  have hπ := Real.pi_gt_three
  have hMπ : 2 * R ≤ M * π := by nlinarith
  have hLπ : 2 * R ≤ L * π := by nlinarith
  intro ω hω h
  have hS := st_ai_bound_d M L R hM hL hR0 (by linarith) (by linarith)
    (OmD R (M * π) (L * π) ∩ {ω : ℂ | ω.re ≤ -R}) (fun ω hω => Om_re_le R M L hR0 hω.1 hω.2)
    (fun ω hω => by have h2 : ω.re ≤ -R := hω.2; linarith)
    (fun ω hω hb k => by
      have hi := approach_im ω 1 R k
      have hr := approach_re ω 1 R k
      have h1' := approach_pos R hR0 k
      have h2' := approach_le R hR0 k
      obtain ⟨⟨a1, a2, a3⟩, a4⟩ := hω
      have hd2 : ω.re - ω.im ≤ -2 * R := by
        rcases a3 with h' | h' | h'
        · exfalso; linarith [hb]
        · exact h'
        · exfalso; linarith [h'.1, hb]
      refine ⟨⟨?_, ?_, Or.inr (Or.inl ?_)⟩, ?_⟩
      · rw [hi]; linarith
      · rw [hi]; linarith
      · rw [hr, hi]; linarith
      · show (approach ω 1 R k).re ≤ -R
        rw [hr]; exact a4)
    (fun ω hω ht k => by
      have hi := approach_im ω (-1) R k
      have hr := approach_re ω (-1) R k
      have h1' := approach_pos R hR0 k
      have h2' := approach_le R hR0 k
      refine ⟨⟨?_, ?_, Or.inl ?_⟩, ?_⟩
      · rw [hi]; linarith [ht]
      · rw [hi]; linarith [ht]
      · rw [hi]; linarith [ht]
      · show (approach ω (-1) R k).re ≤ -R
        rw [hr]; exact hω.2)
    ω ⟨hω, h⟩
  exact hS

theorem Z1R_ai_bound (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 128 ≤ R) (hRL : R ≤ L) (hRM : R ≤ M) :
    ∀ ω ∈ OmD R (M * π) (L * π), ‖aOne M L (Z1R M L R ω)‖ ≤ 1 / 32 ∧ ‖aTwo M L (Z1R M L R ω)‖ ≤ 1 / 32 ∧
      ‖aThree L (Z1R M L R ω)‖ ≤ 1 / 32 := by
  have hR0 : 0 < R := by linarith
  have hπ := Real.pi_gt_three
  have hMπ : 2 * R ≤ M * π := by nlinarith
  have hLπ : 2 * R ≤ L * π := by nlinarith
  intro ω hω
  by_cases h : ω.re ≤ -R
  · simp only [Z1R, h, ↓reduceIte]
    have hS := st_ai_bound_om M L R hM hL hR hRL hRM ω hω h
    have hmin : (128 : ℝ) ≤ min (-ω.re) ((M + L) * π / 2) := le_min (by linarith) (by nlinarith)
    have h4 : 4 / min (-ω.re) ((M + L) * π / 2) ≤ 1 / 32 := by
      rw [div_le_div_iff₀ (by linarith) (by norm_num)]; linarith
    exact ⟨hS.1.trans h4, hS.2.1.trans h4, hS.2.2.trans h4⟩
  · simp only [Z1R, h, ↓reduceIte]
    have hWup : ω ∈ Wup R L := by
      obtain ⟨h1, h2, h3⟩ := hω
      push Not at h
      rcases h3 with h' | h' | h'
      · exact Or.inl ⟨h', h2⟩
      · exact Or.inl ⟨by linarith, h2⟩
      · by_cases hy : R < ω.im
        · exact Or.inl ⟨hy.le, h2⟩
        · exact Or.inr ⟨h'.1, not_lt.1 hy, h'.2⟩
    exact Wup_ai_bound M L R hM hL hR hRL hRM ω hWup

theorem OiD_strip (R M L : ℝ) (hR : 0 < R) {ω : ℂ} (hω : ω ∈ OiD R (M * π) (L * π)) : ω ∈ stripSet M L := by
  obtain ⟨h1, h2, h3⟩ := hω
  refine ⟨⟨by linarith, h2⟩, fun h => ?_⟩
  rcases h3 with h' | h' | h'
  · linarith [h.1]
  · linarith [h.1, h.2]
  · linarith [h.1, h'.1]

theorem Z1R_eq_Zst (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 0 < R) {ω : ℂ}
    (hω : ω ∈ OiD R (M * π) (L * π)) : Z1R M L R ω = Zst M L ω := by
  by_cases h : ω.re ≤ -R
  · simp [Z1R, h]
  · simp only [Z1R, h, ↓reduceIte]
    have hS := OiD_strip R M L hR hω
    exact Zup_eq_Zst M L hM hL (Om_re_ge R M L hR (OiD_subset R _ _ hω) (not_le.1 h).le)
      ⟨hS.1.1.le, hS.1.2.le, hS.2⟩

theorem a1_continuousOn (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 0 < R) :
    ContinuousOn (fun ω => aOne M L (Z1R M L R ω)) (OmD R (M * π) (L * π)) ∧
      ContinuousOn (fun ω => aTwo M L (Z1R M L R ω)) (OmD R (M * π) (L * π)) ∧
      ContinuousOn (fun ω => aThree L (Z1R M L R ω)) (OmD R (M * π) (L * π)) :=
  ai_continuousOn M L hL (Z1R M L R) _ (Z1R_continuousOn M L R hM hL hR)
    (fun _ hω => Z1R_ne_one M L R hM hL hR hω)

theorem a1_differentiableOn (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 0 < R) :
    DifferentiableOn ℂ (fun ω => aOne M L (Z1R M L R ω)) (OiD R (M * π) (L * π)) ∧
      DifferentiableOn ℂ (fun ω => aTwo M L (Z1R M L R ω)) (OiD R (M * π) (L * π)) ∧
      DifferentiableOn ℂ (fun ω => aThree L (Z1R M L R ω)) (OiD R (M * π) (L * π)) := by
  have hY : ∀ ω ∈ OiD R (M * π) (L * π), ω ∈ Yst M L := fun ω hω =>
    ⟨(OiD_strip R M L hR hω).1.1.le, (OiD_strip R M L hR hω).1.2.le, (OiD_strip R M L hR hω).2⟩
  have hZ : DifferentiableOn ℂ (Zst M L) (OiD R (M * π) (L * π)) :=
    ((Zst_package M L hM hL).2.2).mono (fun ω hω => ⟨OiD_strip R M L hR hω, hY ω hω⟩)
  have hd := ai_differentiableOn M L hL (Zst M L) _ hZ (fun ω hω => Zst_ne_one M L hM hL (hY ω hω))
  refine ⟨hd.1.congr (fun ω hω => ?_), hd.2.1.congr (fun ω hω => ?_), hd.2.2.congr (fun ω hω => ?_)⟩ <;>
    simp only [Z1R_eq_Zst M L R hM hL hR hω]

theorem a1_real (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 0 < R) {ω : ℂ}
    (hω : ω ∈ OmD R (M * π) (L * π)) (him : ω.im = L * π) :
    (aOne M L (Z1R M L R ω)).im = 0 ∧ (aTwo M L (Z1R M L R ω)).im = 0 ∧ (aThree L (Z1R M L R ω)).im = 0 := by
  have hreal : (Z1R M L R ω).im = 0 := by
    by_cases h : ω.re ≤ -R
    · simp only [Z1R, h, ↓reduceIte]
      obtain ⟨x, -, hx⟩ := (boundary_values M L hM hL).1 ω (Om_re_le R M L hR hω h) him
      rw [hx]; simp
    · simp only [Z1R, h, ↓reduceIte]
      have hY := Om_re_ge R M L hR hω (not_le.1 h).le
      refine ((Zup_package M L hM hL).2.1 _ hY).2.2.2.1 ?_
      intro hS
      have := hS.1.2
      rw [him] at this
      exact lt_irrefl _ this
  exact ai_real M L hreal

/-- The fixed point on Ω₁ for the coefficients `a_i(ζ(ω))`. -/
theorem f1_solution_data (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 128 ≤ R) (hRL : R ≤ L) (hRM : R ≤ M) :
    ∃ (hW : DiagInv R (OmD R (M * π) (L * π))) (e : OmD R (M * π) (L * π) →ᵇ ℂ), ‖e‖ ≤ 1 / 2 ∧
      (∀ ω, e ω = TopD R (OmD R (M * π) (L * π)) hW (fun z => aOne M L (Z1R M L R z))
        (fun z => aTwo M L (Z1R M L R z)) (fun z => aThree L (Z1R M L R z)) e ω) ∧
      (∀ e' : OmD R (M * π) (L * π) →ᵇ ℂ, ‖e'‖ ≤ 1 / 2 →
        (∀ ω, e' ω = TopD R (OmD R (M * π) (L * π)) hW (fun z => aOne M L (Z1R M L R z))
          (fun z => aTwo M L (Z1R M L R z)) (fun z => aThree L (Z1R M L R z)) e' ω) → e' = e) ∧
      DifferentiableOn ℂ (extW (OmD R (M * π) (L * π)) e) (OiD R (M * π) (L * π)) ∧
      (∀ ω ∈ OiD R (M * π) (L * π), HasDerivAt (extW (OmD R (M * π) (L * π)) e)
        (extW (OmD R (M * π) (L * π)) e ω + bfun (aOne M L (Z1R M L R ω)) (aTwo M L (Z1R M L R ω))
          (aThree L (Z1R M L R ω)) (extW (OmD R (M * π) (L * π)) e ω)) ω) ∧
      (∀ ω : OmD R (M * π) (L * π), ω.1.im = L * π → (e ω).im = 0) ∧
      (∀ ω : OmD R (M * π) (L * π), ω.1.re ≤ -2 * R → |ω.1.im| ≤ |ω.1.re| →
        ‖e ω‖ ≤ 200 / min ‖ω.1‖ ((M + L) * π / 2)) ∧
      (∀ e' : ℂ → ℂ, ContinuousOn e' (OmD R (M * π) (L * π)) → (∀ ω ∈ OmD R (M * π) (L * π), ‖e' ω‖ ≤ 1 / 2) →
        (∀ ω ∈ OiD R (M * π) (L * π), HasDerivAt e' (e' ω + bfun (aOne M L (Z1R M L R ω))
          (aTwo M L (Z1R M L R ω)) (aThree L (Z1R M L R ω)) (e' ω)) ω) →
        ∀ ω ∈ OmD R (M * π) (L * π), e' ω = extW (OmD R (M * π) (L * π)) e ω) := by
  have hR0 : 0 < R := by linarith
  have hπ := Real.pi_gt_three
  have hMπ : 2 * R ≤ M * π := by nlinarith
  have hLπ : 2 * R ≤ L * π := by nlinarith
  have hW : DiagInv R (OmD R (M * π) (L * π)) :=
    diagInv_OmD R (M * π) (L * π) hR0 (by linarith) (by positivity)
  obtain ⟨hc1, hc2, hc3⟩ := a1_continuousOn M L R hM hL hR0
  obtain ⟨hd1, hd2, hd3⟩ := a1_differentiableOn M L R hM hL hR0
  have hb := Z1R_ai_bound M L R hM hL hR hRL hRM
  obtain ⟨e, hn, hf, hu, hdiff, hode⟩ := diag_main R (M * π) (L * π) hR0 (by linarith) (by positivity) hW
    _ _ _ hc1 hc2 hc3 hd1 hd2 hd3 (fun ω hω => (hb ω hω).1) (fun ω hω => (hb ω hω).2.1)
    (fun ω hω => (hb ω hω).2.2)
  refine ⟨hW, e, hn, hf, hu, hdiff, hode, ?_, ?_, ?_⟩
  · exact diag_real R (OmD R (M * π) (L * π)) hW _ _ _ hc1 hc2 hc3
      (fun ω hω => (hb ω hω).1) (fun ω hω => (hb ω hω).2.1) (fun ω hω => (hb ω hω).2.2) (L * π)
      (fun ω hω him => by
        unfold tauR
        refine max_eq_left ((min_le_left _ _).trans ?_)
        rw [him]; linarith)
      (fun ω hω him => (a1_real M L R hM hL hR0 hω him).1)
      (fun ω hω him => (a1_real M L R hM hL hR0 hω him).2.1)
      (fun ω hω him => (a1_real M L R hM hL hR0 hω him).2.2) e hn hf
  · have hD0 : (128 : ℝ) ≤ (M + L) * π / 2 := by nlinarith
    intro ω hx hy
    exact diag_decay R (M * π) (L * π) hR hW _ _ _ hc1 hc2 hc3
      (fun ω hω => (hb ω hω).1) (fun ω hω => (hb ω hω).2.1) (fun ω hω => (hb ω hω).2.2) ((M + L) * π / 2) hD0
      (fun s hs hre => by
        have := st_ai_bound_om M L R hM hL hR hRL hRM s hs hre
        simp only [Z1R, hre, ↓reduceIte]
        exact this) e hn hf ω hx hy
  · intro e' hc hbd hd
    exact diag_unique R (M * π) (L * π) hR0 (by linarith) (by positivity) hW _ _ _ hc1 hc2 hc3
      (fun ω hω => (hb ω hω).1) (fun ω hω => (hb ω hω).2.1) (fun ω hω => (hb ω hω).2.2) e hn hf e' hc hbd hd

end DSS.Strip

-- ===== StripDiagStep3 =====

/-!
# Step 3 of Theorem A without a hypothesis on `f_c` (#1329, leandiag)

`cone_solution`: the center's solution `f_c` of the note's step 2 on the whole of Ω_c: continuous there, `|f_c| ≤ 1/2`,
holomorphic in the open core `OiC`, solving `E' = E + b(a(ζ(ω)), E)` there, real on the bottom line.  It is the
conjugate of the fixed point of `StripDiagHolo.lean` on `OmD R (Lπ) (Mπ)`.

`step3_closed`: with `X = Lπ + 4R` and `ω_t = −X + iLπ` on the top line, `f_c ∘ ω` extends analytically to a disc
around the cone `ζ = −κ` exactly if `f_c(ω_t)` is real, and exactly if `f_c(ω_t) − f_1(ω_t)` is real, `f_1` being the
solution of `step2_upper` (real on the top line).  The ODE on the top line is a consequence of the ODE inside
(`boundary_ode`); real values spread along the top line by `real_of_ode` in the variable `ω`, where the Lipschitz constant
`79/64` is uniform.
-/

set_option autoImplicit false

namespace DSS.Strip

open Real Set Filter Topology Metric
open scoped ComplexConjugate
open BoundedContinuousFunction
open DSS.EchoFreeContract (bfun)

theorem cone_solution (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 128 ≤ R) (hRL : R ≤ L) (hRM : R ≤ M) :
    ∃ E : ℂ → ℂ, ContinuousOn E (OcD R M L) ∧ (∀ ω ∈ OcD R M L, ‖E ω‖ ≤ 1 / 2) ∧
      DifferentiableOn ℂ E (OiC R M L) ∧
      (∀ ω ∈ OiC R M L, HasDerivAt E (E ω + DSS.EchoFreeContract.bfun (aOne M L (ZcR M L R ω))
        (aTwo M L (ZcR M L R ω)) (aThree L (ZcR M L R ω)) (E ω)) ω) ∧
      (∀ ω ∈ OcD R M L, ω.im = -(M * π) → (E ω).im = 0) ∧
      (∀ x : ℝ, x < -(L * π) - 2 * R →
        HasDerivAt (fun t : ℝ => E ((t : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I))
          (E ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I) + DSS.EchoFreeContract.bfun
            (aOne M L (ZcR M L R ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)))
            (aTwo M L (ZcR M L R ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)))
            (aThree L (ZcR M L R ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)))
            (E ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I))) x) ∧
      (∀ ω ∈ OcD R M L, ω.re ≤ -2 * R → |ω.im| ≤ |ω.re| → ‖E ω‖ ≤ 200 / min ‖ω‖ ((M + L) * π / 2)) ∧
      (∀ E' : ℂ → ℂ, ContinuousOn E' (OcD R M L) → (∀ ω ∈ OcD R M L, ‖E' ω‖ ≤ 1 / 2) →
        (∀ ω ∈ OiC R M L, HasDerivAt E' (E' ω + DSS.EchoFreeContract.bfun (aOne M L (ZcR M L R ω))
          (aTwo M L (ZcR M L R ω)) (aThree L (ZcR M L R ω)) (E' ω)) ω) → ∀ ω ∈ OcD R M L, E' ω = E ω) := by
  have hR0 : 0 < R := by linarith
  have hπ := Real.pi_gt_three
  have hMπ : 2 * R ≤ M * π := by nlinarith
  have hLπ : 2 * R ≤ L * π := by nlinarith
  obtain ⟨hW, e, hn, hf, hu, hdiff, hode, hreal⟩ := cone_solution_data M L R hM hL hR hRL hRM
  have hbe : ∀ x, ‖(e : (OmD R (L * π) (M * π)) → ℂ) x‖ ≤ 1 / 2 := fun x => (norm_coe_le_norm e x).trans hn
  set E : ℂ → ℂ := fun ω => conj (extW (OmD R (L * π) (M * π)) e (conj ω)) with hE
  have hmaps : MapsTo conj (OcD R M L) (OmD R (L * π) (M * π)) := fun ω hω => by
    rw [OmD_conj]; simpa using hω
  have hcj : ContinuousOn conj (OcD R M L) := Complex.continuous_conj.continuousOn
  refine ⟨E, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact Complex.continuous_conj.comp_continuousOn
      ((extW_continuousOn (OmD R (L * π) (M * π)) e e.continuous).comp hcj hmaps)
  · intro ω hω
    simp only [hE, RCLike.norm_conj]
    exact extW_norm (OmD R (L * π) (M * π)) e (1 / 2) hbe (by norm_num) _
  · intro ω hω
    have hcω : conj ω ∈ OiD R (L * π) (M * π) := by
      rw [OiD_conj]; simpa using hω
    have hat : DifferentiableAt ℂ (extW (OmD R (L * π) (M * π)) e) (conj ω) :=
      hdiff.differentiableAt ((OiD_isOpen R (L * π) (M * π)).mem_nhds hcω)
    have h2 := hat.conj_conj
    rw [Complex.conj_conj] at h2
    exact h2.differentiableWithinAt
  · intro ω hω
    have hcω : conj ω ∈ OiD R (L * π) (M * π) := by
      rw [OiD_conj]; simpa using hω
    have h1 := (hode (conj ω) hcω).conj_conj
    rw [Complex.conj_conj] at h1
    refine h1.congr_deriv ?_
    simp only [hE, map_add, bfun_conj, aC1, aC2, aC3, Complex.conj_conj]
  · intro ω hω him
    have hcω : conj ω ∈ (OmD R (L * π) (M * π)) := hmaps hω
    have him' : (conj ω).im = M * π := by simp [him]
    have := hreal ⟨conj ω, hcω⟩ him'
    simp only [hE]
    have hext : extW (OmD R (L * π) (M * π)) e (conj ω) = e ⟨conj ω, hcω⟩ := by simp [extW, hcω]
    rw [hext]
    simpa using this

  · intro x hx
    obtain ⟨hc1, hc2, hc3⟩ := aC_continuousOn M L R hM hL hR0
    have hb : ∀ ω ∈ (OmD R (L * π) (M * π)), ‖aC1 M L R ω‖ ≤ 1 / 32 ∧ ‖aC2 M L R ω‖ ≤ 1 / 32 ∧ ‖aC3 M L R ω‖ ≤ 1 / 32 :=
      aC_bound M L R hM hL hR hRL hRM
    set f : ℂ → ℂ := extW (OmD R (L * π) (M * π)) e with hf'
    set Φ : ℂ → ℂ := fun z => f z + DSS.EchoFreeContract.bfun (aC1 M L R z) (aC2 M L R z) (aC3 M L R z) (f z) with hΦ
    set y₀ : ℝ := -(L * π) with hy₀
    set S : Set ℂ := {z : ℂ | y₀ ≤ z.im ∧ z.im ≤ y₀ + 1 ∧ x - 1 ≤ z.re ∧ z.re ≤ -(L * π) - 2 * R} with hS
    have hSW : S ⊆ (OmD R (L * π) (M * π)) := by
      rintro z ⟨h1, h2, h3, h4⟩
      refine ⟨by rw [hy₀] at h1; linarith, by rw [hy₀] at h2; linarith, Or.inr (Or.inl ?_)⟩
      rw [hy₀] at h1; linarith
    have hfc : ContinuousOn f S := (extW_continuousOn (OmD R (L * π) (M * π)) e e.continuous).mono hSW
    have hBc := Bf_continuousOn R (L * π) (M * π) (aC1 M L R) (aC2 M L R) (aC3 M L R) hc1 hc2 hc3
      (fun ω hω => (hb ω hω).1) (fun ω hω => (hb ω hω).2.2) e e.continuous hbe
    have hΦc : ContinuousOn Φ S := ((extW_continuousOn (OmD R (L * π) (M * π)) e e.continuous).mono hSW).add (hBc.mono hSW)
    have hd : ∀ z : ℂ, y₀ < z.im → z.im ≤ y₀ + 1 → x - 1 < z.re → z.re < -(L * π) - 2 * R →
        HasDerivAt f (Φ z) z := by
      intro z h1 h2 h3 h4
      refine hode z ⟨by rw [hy₀] at h1; linarith, by rw [hy₀] at h2; linarith, Or.inr (Or.inl ?_)⟩
      rw [hy₀] at h1; linarith
    have hbd := boundary_ode f Φ y₀ 1 (x - 1) (-(L * π) - 2 * R) one_pos hfc hΦc hd x (by linarith) hx
    have h2 := hbd.star
    have hfun : (fun t : ℝ => E ((t : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)) =
        fun t : ℝ => star (f ((t : ℂ) + (y₀ : ℂ) * Complex.I)) := by
      funext t
      simp only [hE, hf', hy₀]
      apply Complex.ext <;> simp
    rw [hfun]
    refine h2.congr_deriv ?_
    have hz : conj ((x : ℂ) + (y₀ : ℂ) * Complex.I) = (x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I := by
      apply Complex.ext <;> simp [hy₀]
    have hz' : conj ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I) = (x : ℂ) + (y₀ : ℂ) * Complex.I := by
      apply Complex.ext <;> simp [hy₀]
    have hE0 : E ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I) = conj (f ((x : ℂ) + (y₀ : ℂ) * Complex.I)) := by
      simp only [hE, hf', hz']
    rw [hE0, Complex.star_def]
    simp only [hΦ, map_add, bfun_conj, aC1, aC2, aC3, Complex.conj_conj, hz]

  · intro ω hω hx hy
    obtain ⟨hc1, hc2, hc3⟩ := aC_continuousOn M L R hM hL hR0
    have hb : ∀ ω ∈ (OmD R (L * π) (M * π)), ‖aC1 M L R ω‖ ≤ 1 / 32 ∧ ‖aC2 M L R ω‖ ≤ 1 / 32 ∧ ‖aC3 M L R ω‖ ≤ 1 / 32 :=
      aC_bound M L R hM hL hR hRL hRM
    have hcω : conj ω ∈ (OmD R (L * π) (M * π)) := hmaps hω
    have hA : ∀ s ∈ (OmD R (L * π) (M * π)), s.re ≤ -R → ‖aC1 M L R s‖ ≤ 4 / min (-s.re) ((M + L) * π / 2) ∧
        ‖aC2 M L R s‖ ≤ 4 / min (-s.re) ((M + L) * π / 2) ∧ ‖aC3 M L R s‖ ≤ 4 / min (-s.re) ((M + L) * π / 2) := by
      intro s hs hre
      have hcs : conj s ∈ OcD R M L := (OmD_conj R M L s).1 hs
      have hre' : (conj s).re ≤ -R := by simpa using hre
      obtain ⟨c1, c2, c3⟩ := st_ai_bound_cone M L R hM hL hR hRL hRM (conj s) hcs hre'
      have hz : ZcR M L R (conj s) = Zst M L (conj s) := by simp only [ZcR, hre', ↓reduceIte]
      simp only [aC1, aC2, aC3, hz, RCLike.norm_conj]
      exact ⟨c1, c2, c3⟩
    have hD0 : (128 : ℝ) ≤ (M + L) * π / 2 := by nlinarith
    have := diag_decay R (L * π) (M * π) hR hW (aC1 M L R) (aC2 M L R) (aC3 M L R) hc1 hc2 hc3
      (fun ω hω => (hb ω hω).1) (fun ω hω => (hb ω hω).2.1) (fun ω hω => (hb ω hω).2.2) ((M + L) * π / 2) hD0
      hA e hn hf ⟨conj ω, hcω⟩ (by simpa using hx) (by simpa using hy)
    have hext : extW (OmD R (L * π) (M * π)) e (conj ω) = e ⟨conj ω, hcω⟩ := by simp [extW, hcω]
    simpa [hE, hext] using this

  · intro E' hc hb hd ω hω
    obtain ⟨hc1, hc2, hc3⟩ := aC_continuousOn M L R hM hL hR0
    have hbb : ∀ ω ∈ (OmD R (L * π) (M * π)), ‖aC1 M L R ω‖ ≤ 1 / 32 ∧ ‖aC2 M L R ω‖ ≤ 1 / 32 ∧ ‖aC3 M L R ω‖ ≤ 1 / 32 :=
      aC_bound M L R hM hL hR hRL hRM
    have hcω : conj ω ∈ (OmD R (L * π) (M * π)) := hmaps hω
    have hmaps' : MapsTo conj (OmD R (L * π) (M * π)) (OcD R M L) := fun z hz => (OmD_conj R M L z).1 hz
    have hcont : ContinuousOn (fun z => conj (E' (conj z))) (OmD R (L * π) (M * π)) :=
      Complex.continuous_conj.comp_continuousOn (hc.comp Complex.continuous_conj.continuousOn hmaps')
    have hbd : ∀ z ∈ (OmD R (L * π) (M * π)), ‖conj (E' (conj z))‖ ≤ 1 / 2 := fun z hz => by
      rw [RCLike.norm_conj]; exact hb _ (hmaps' hz)
    have hode' : ∀ z ∈ OiD R (L * π) (M * π), HasDerivAt (fun z => conj (E' (conj z)))
        (conj (E' (conj z)) + DSS.EchoFreeContract.bfun (aC1 M L R z) (aC2 M L R z) (aC3 M L R z)
          (conj (E' (conj z)))) z := by
      intro z hz
      have hcz : conj z ∈ OiC R M L := (OiD_conj R M L z).1 hz
      have h1 := (hd (conj z) hcz).conj_conj
      rw [Complex.conj_conj] at h1
      refine h1.congr_deriv ?_
      simp only [map_add, bfun_conj, aC1, aC2, aC3]
    have key := diag_unique R (L * π) (M * π) hR0 (by linarith) (by positivity) hW (aC1 M L R) (aC2 M L R)
      (aC3 M L R) hc1 hc2 hc3 (fun ω hω => (hbb ω hω).1) (fun ω hω => (hbb ω hω).2.1)
      (fun ω hω => (hbb ω hω).2.2) e hn hf _ hcont hbd hode' (conj ω) hcω
    have h2 : conj (E' ω) = extW (OmD R (L * π) (M * π)) e (conj ω) := by simpa using key
    have h3 : E' ω = conj (extW (OmD R (L * π) (M * π)) e (conj ω)) := by rw [← h2]; simp
    exact h3

theorem phi_lip (A1 A2 A3 z z' : ℂ) (a1 : ‖A1‖ ≤ 1 / 32) (a2 : ‖A2‖ ≤ 1 / 32) (a3 : ‖A3‖ ≤ 1 / 32)
    (hz : ‖z‖ ≤ 1 / 2) (hz' : ‖z'‖ ≤ 1 / 2) :
    ‖(z + bfun A1 A2 A3 z) - (z' + bfun A1 A2 A3 z')‖ ≤ 79 / 64 * ‖z - z'‖ := by
  have hb := DSS.EchoFreeContract.bfun_lip (1 / 32) (by norm_num) le_rfl A1 A2 A3 z z' a1 a2 a3 hz hz'
  have e : (z + bfun A1 A2 A3 z) - (z' + bfun A1 A2 A3 z') = (z - z') + (bfun A1 A2 A3 z - bfun A1 A2 A3 z') := by
    ring
  rw [e]
  calc _ ≤ ‖z - z'‖ + ‖bfun A1 A2 A3 z - bfun A1 A2 A3 z'‖ := norm_add_le _ _
    _ ≤ ‖z - z'‖ + 15 / 2 * (1 / 32) * ‖z - z'‖ := by linarith
    _ = 79 / 64 * ‖z - z'‖ := by ring

theorem top_real_spread (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 128 ≤ R) (hRL : R ≤ L) (hRM : R ≤ M)
    (E : ℂ → ℂ) (hEb : ∀ ω ∈ OcD R M L, ‖E ω‖ ≤ 1 / 2)
    (hode : ∀ x : ℝ, x < -(L * π) - 2 * R →
        HasDerivAt (fun t : ℝ => E ((t : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I))
          (E ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I) + DSS.EchoFreeContract.bfun
            (aOne M L (ZcR M L R ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)))
            (aTwo M L (ZcR M L R ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)))
            (aThree L (ZcR M L R ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)))
            (E ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I))) x)
    {α β x₁ : ℝ} (hβ : β ≤ -(L * π) - 2 * R) (hx₁ : x₁ ∈ Ioo α β)
    (h0 : (E ((x₁ : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)).im = 0) :
    ∀ x ∈ Ioo α β, (E ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)).im = 0 := by
  have hR0 : 0 < R := by linarith
  have hπ := Real.pi_gt_three
  have hLπ : 2 * R ≤ L * π := by nlinarith
  have hmem : ∀ x : ℝ, x ≤ -(L * π) - 2 * R → ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I) ∈ OcD R M L := by
    intro x hx
    have hMπ : 0 < M * π := by positivity
    refine ⟨by simp; linarith, by simp, Or.inr (Or.inl ?_)⟩
    simp; linarith
  set Φ : ℝ → ℂ → ℂ := fun x z => z + DSS.EchoFreeContract.bfun
    (aOne M L (ZcR M L R ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)))
    (aTwo M L (ZcR M L R ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)))
    (aThree L (ZcR M L R ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I))) z with hΦ
  set K : NNReal := ⟨79 / 64, by norm_num⟩ with hK
  have hKc : (K : ℝ) = 79 / 64 := rfl
  have hAreal : ∀ x : ℝ, x ≤ -(L * π) - 2 * R →
      (aOne M L (ZcR M L R ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I))).im = 0 ∧
      (aTwo M L (ZcR M L R ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I))).im = 0 ∧
      (aThree L (ZcR M L R ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I))).im = 0 := by
    intro x hx
    have hc := hmem x hx
    have hre : ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I).re ≤ -R := by simp; linarith
    have hY := OcD_re_le R M L hR0 hc hre
    obtain ⟨x', -, hx'⟩ := (boundary_values M L hM hL).1 _ hY (by simp)
    have : ZcR M L R ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I) = (x' : ℂ) := by
      simp only [ZcR, hre, ↓reduceIte]; exact hx'
    rw [this]
    exact ai_real M L (by simp)
  refine DSS.Koebe.real_of_ode (α := α) (β := β) (t₀ := x₁) (Φ := Φ) (s := fun _ => Metric.closedBall (0 : ℂ) (1 / 2))
    (K := K) (u := fun x : ℝ => E ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)) hx₁ ?_ ?_ ?_ ?_ h0
  · intro x hx z
    obtain ⟨r1, r2, r3⟩ := hAreal x (by linarith [hx.2])
    have c1 := Complex.conj_eq_iff_im.2 r1
    have c2 := Complex.conj_eq_iff_im.2 r2
    have c3 := Complex.conj_eq_iff_im.2 r3
    simp only [hΦ, map_add, bfun_conj, c1, c2, c3]
  · intro x hx
    obtain ⟨a1, a2, a3⟩ := ZcR_ai_bound M L R hM hL hR hRL hRM _ (hmem x (by linarith [hx.2]))
    refine LipschitzOnWith.of_dist_le_mul (fun z hz z' hz' => ?_)
    have hz1 : ‖z‖ ≤ 1 / 2 := mem_closedBall_zero_iff.1 hz
    have hz2 : ‖z'‖ ≤ 1 / 2 := mem_closedBall_zero_iff.1 hz'
    rw [dist_eq_norm, dist_eq_norm, hKc]
    exact phi_lip _ _ _ z z' a1 a2 a3 hz1 hz2
  · intro x hx
    exact hode x (by linarith [hx.2])
  · intro x hx
    have := hEb _ (hmem x (by linarith [hx.2]))
    exact ⟨mem_closedBall_zero_iff.2 this, mem_closedBall_zero_iff.2 (by simpa using this)⟩

theorem step3_closed (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 128 ≤ R) (hRL : R ≤ L) (hRM : R ≤ M) :
    ∃ E : ℂ → ℂ, ContinuousOn E (OcD R M L) ∧ (∀ ω ∈ OcD R M L, ‖E ω‖ ≤ 1 / 2) ∧
      DifferentiableOn ℂ E (OiC R M L) ∧
      (∀ ω ∈ OiC R M L, HasDerivAt E (E ω + DSS.EchoFreeContract.bfun (aOne M L (ZcR M L R ω))
        (aTwo M L (ZcR M L R ω)) (aThree L (ZcR M L R ω)) (E ω)) ω) ∧
      (∀ ω ∈ OcD R M L, ω.im = -(M * π) → (E ω).im = 0) ∧
      ∀ {ρ : ℝ}, 0 < ρ → ρ ≤ coneRadius M L (L * π + 4 * R + 1) →
        ((∃ h : ℂ → ℂ, DifferentiableOn ℂ h (ball (((-(L / M) : ℝ)) : ℂ) ρ) ∧
            ∀ w ∈ ball (((-(L / M) : ℝ)) : ℂ) ρ, 0 < w.im → h w = E (omegaML M L w)) ↔
          (E (((-(L * π + 4 * R) : ℝ) : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)).im = 0) := by
  have hR0 : 0 < R := by linarith
  have hπ := Real.pi_gt_three
  have hLπ : 2 * R ≤ L * π := by nlinarith
  have hMπ : 0 < M * π := by positivity
  obtain ⟨E, hEc, hEb, hEd, hEode, hEr, htop, -, -⟩ := cone_solution M L R hM hL hR hRL hRM
  refine ⟨E, hEc, hEb, hEd, hEode, hEr, ?_⟩
  intro ρ hρ0 hρ
  set X : ℝ := L * π + 4 * R with hX
  have hk : 0 < L / M := div_pos hL hM
  have hSig : ∀ w : ℂ, w.re ≤ -X → -(M * π) ≤ w.im → w.im ≤ L * π → w ∈ OcD R M L := fun w h1 h2 h3 =>
    ⟨h2, h3, Or.inr (Or.inl (by linarith))⟩
  have hSigo : ∀ w : ℂ, w.re < -X → -(M * π) < w.im → w.im < L * π → w ∈ OiC R M L := fun w h1 h2 h3 =>
    ⟨h2, h3, Or.inr (Or.inl (by linarith))⟩
  obtain ⟨hc, hd, hb, hr⟩ := cone_transport M L X (1 / 2) hM hL E
    (hEc.mono (fun w hw => hSig w hw.1 hw.2.1 hw.2.2))
    (hEd.mono (fun w hw => hSigo w hw.1 hw.2.1 hw.2.2))
    (fun w h1 h2 h3 => hEb w (hSig w h1 h2 h3)) (fun w h1 h2 => hEr w (hSig w h1 (le_of_eq h2.symm) (by
      rw [h2]; linarith)) h2) hρ0 hρ
  have hline : ∀ s : ℝ, -(L / M) - ρ < s → s < -(L / M) →
      omegaML M L (s : ℂ) = ((Fre M L s : ℝ) : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I ∧ Fre M L s ≤ -(X + 1) := by
    intro s hs1 hs2
    have hne : (s : ℂ) + ((L / M : ℝ) : ℂ) ≠ 0 := by
      have : (s : ℂ) + ((L / M : ℝ) : ℂ) = ((s + L / M : ℝ) : ℂ) := by push_cast; ring
      rw [this]; exact_mod_cast (by linarith : s + L / M ≠ 0)
    have hnorm : ‖(s : ℂ) + ((L / M : ℝ) : ℂ)‖ < ρ := by
      have : (s : ℂ) + ((L / M : ℝ) : ℂ) = ((s + L / M : ℝ) : ℂ) := by push_cast; ring
      rw [this, Complex.norm_real, Real.norm_eq_abs, abs_lt]
      constructor <;> linarith
    have hre := cone_re_le M L (X + 1) hM hL hρ0 hρ hnorm hne
    rw [omegaML_re_real] at hre
    refine ⟨Complex.ext ?_ ?_, hre⟩
    · simp [omegaML_re_real]
    · rw [omegaML_im_top M L s hM hL hs2]; simp
  set u : ℝ → ℂ := fun x => E ((x : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I) with hu
  have hg : ∀ s : ℝ, -(L / M) - ρ < s → s < -(L / M) → E (omegaML M L (s : ℂ)) = u (Fre M L s) := by
    intro s h1 h2
    rw [(hline s h1 h2).1]
  have hspread : ∀ {α x₁ : ℝ}, x₁ ∈ Ioo α (-X + R) → (u x₁).im = 0 → ∀ x ∈ Ioo α (-X + R), (u x).im = 0 := by
    intro α x₁ hx₁ h0
    exact top_real_spread M L R hM hL hR hRL hRM E hEb htop (α := α) (β := -X + R) (x₁ := x₁)
      (by rw [hX]; linarith) hx₁ h0
  set t₀ : ℝ := -(L / M) - ρ / 2 with ht₀
  have ht₀' : -(L / M) - ρ < t₀ ∧ t₀ < -(L / M) := ⟨by rw [ht₀]; linarith, by rw [ht₀]; linarith⟩
  have hx₀ : Fre M L t₀ ≤ -(X + 1) := (hline t₀ ht₀'.1 ht₀'.2).2
  have hmain := DSS.Koebe.cone_smooth_iff (-(L / M)) hρ0 (g := fun ζ => E (omegaML M L ζ)) hc hd hb hr
    (t₀ := t₀) ⟨by linarith [ht₀'.1], ht₀'.2⟩ (by
      intro h0 t ht1 ht2
      have h1 := hline t (by linarith) ht2
      have h2 := hline t₀ ht₀'.1 ht₀'.2
      have hx₀' : Fre M L t₀ ∈ Ioo (min (Fre M L t) (Fre M L t₀) - 1) (-X + R) :=
        ⟨by linarith [min_le_right (Fre M L t) (Fre M L t₀)], by linarith⟩
      have hxt : Fre M L t ∈ Ioo (min (Fre M L t) (Fre M L t₀) - 1) (-X + R) :=
        ⟨by linarith [min_le_left (Fre M L t) (Fre M L t₀)], by linarith⟩
      rw [hg t₀ ht₀'.1 ht₀'.2] at h0
      rw [hg t ht1 ht2]
      exact hspread hx₀' h0 _ hxt)
  rw [hmain, hg t₀ ht₀'.1 ht₀'.2]
  have hxm : -X ∈ Ioo (min (Fre M L t₀) (-X) - 1) (-X + R) :=
    ⟨by linarith [min_le_right (Fre M L t₀) (-X)], by linarith⟩
  have hxt₀ : Fre M L t₀ ∈ Ioo (min (Fre M L t₀) (-X) - 1) (-X + R) :=
    ⟨by linarith [min_le_left (Fre M L t₀) (-X)], by linarith⟩
  constructor
  · intro h
    have := hspread hxt₀ h (-X) hxm
    simpa [hu] using this
  · intro h
    exact hspread hxm (by simpa [hu] using h) _ hxt₀

/-- `f_1` is real on the top line, so `f_c(ω_t)` is real exactly if `f_c(ω_t) − f_1(ω_t)` is. -/
theorem step3_difference (L R : ℝ) (hR : 128 ≤ R) (hRL : R ≤ L) (E : ℂ → ℂ) (e₁ : Wup R L →ᵇ ℂ)
    (he₁ : ∀ ω : Wup R L, ω.1.im = L * π → (e₁ ω).im = 0) :
    (E (((-(L * π + 4 * R) : ℝ) : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)).im = 0 ↔
      (E (((-(L * π + 4 * R) : ℝ) : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I) -
        extW (Wup R L) e₁ (((-(L * π + 4 * R) : ℝ) : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I)).im = 0 := by
  have hπ := Real.pi_gt_three
  have hRLπ : R ≤ L * π := by nlinarith
  have hmem : (((-(L * π + 4 * R) : ℝ) : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I) ∈ Wup R L :=
    Or.inl ⟨by simpa using hRLπ, by simp⟩
  have h0 := he₁ ⟨_, hmem⟩ (by simp)
  have hext : extW (Wup R L) e₁ (((-(L * π + 4 * R) : ℝ) : ℂ) + ((L * π : ℝ) : ℂ) * Complex.I) =
      e₁ ⟨_, hmem⟩ := extW_of_mem (Wup R L) e₁ _ hmem
  rw [hext, Complex.sub_im, h0, sub_zero]

theorem Wlo_subset_OcD (R M L : ℝ) (hR : 0 < R) (hRM : R ≤ M * π) (hLπ : 2 * R ≤ L * π) :
    Wlo R M ⊆ OcD R M L := by
  rintro ω (h | h)
  · exact ⟨h.1, by linarith [h.2], Or.inl h.2⟩
  · exact ⟨by linarith [h.1], by linarith [h.2.1], Or.inr (Or.inr ⟨h.2.1, h.2.2⟩)⟩

theorem Wlo_interior_subset (R M L : ℝ) (hR : 0 < R) (hRM : R ≤ M * π) (hL : 0 < L) {ω : ℂ}
    (hω : ω ∈ interior (Wlo R M)) : ω ∈ OiC R M L := by
  obtain ⟨h1, h2⟩ := Wlo_interior R M hR hRM hω
  have hLπ : 0 < L * π := by positivity
  refine ⟨h1, by linarith, ?_⟩
  by_cases hy : ω.im < -R
  · exact Or.inl hy
  · push Not at hy
    obtain ⟨ε, hε, hball⟩ := Metric.mem_nhds_iff.1 (mem_interior_iff_mem_nhds.1 hω)
    have hp : ω + ((-(ε / 4) : ℝ) : ℂ) + ((ε / 4 : ℝ) : ℂ) * Complex.I ∈ Wlo R M := by
      apply hball
      rw [Metric.mem_ball, dist_eq_norm]
      have : ω + ((-(ε / 4) : ℝ) : ℂ) + ((ε / 4 : ℝ) : ℂ) * Complex.I - ω =
          ((-(ε / 4) : ℝ) : ℂ) + ((ε / 4 : ℝ) : ℂ) * Complex.I := by ring
      rw [this]
      refine lt_of_le_of_lt (Complex.norm_le_abs_re_add_abs_im _) ?_
      simp only [Complex.add_re, Complex.ofReal_re, Complex.mul_re, Complex.I_re, Complex.ofReal_im, Complex.I_im,
        mul_zero, sub_zero, add_zero, Complex.add_im, Complex.mul_im, mul_one, zero_add]
      rw [abs_neg, abs_of_pos (by positivity : 0 < ε / 4)]
      linarith
    have him : (ω + ((-(ε / 4) : ℝ) : ℂ) + ((ε / 4 : ℝ) : ℂ) * Complex.I).im = ω.im + ε / 4 := by simp
    have hre : (ω + ((-(ε / 4) : ℝ) : ℂ) + ((ε / 4 : ℝ) : ℂ) * Complex.I).re = ω.re - ε / 4 := by simp; ring
    rcases hp with hp | hp
    · exfalso
      have := hp.2
      rw [him] at this
      linarith
    · have := hp.2.2
      rw [hre] at this
      exact Or.inr (Or.inr ⟨h2, by linarith⟩)

/-- On the part of Ω_c that horizontal rays reach, `f_c` is the solution of `step2_lower`. -/
theorem cone_agrees_lower (M L R : ℝ) (hM : 0 < M) (hL : 0 < L) (hR : 128 ≤ R) (hRL : R ≤ L) (hRM : R ≤ M)
    (E : ℂ → ℂ) (hc : ContinuousOn E (OcD R M L)) (hb : ∀ ω ∈ OcD R M L, ‖E ω‖ ≤ 1 / 2)
    (hd : ∀ ω ∈ OiC R M L, HasDerivAt E (E ω + DSS.EchoFreeContract.bfun (aOne M L (ZcR M L R ω))
      (aTwo M L (ZcR M L R ω)) (aThree L (ZcR M L R ω)) (E ω)) ω) :
    ∃ e : Wlo R M →ᵇ ℂ, ‖e‖ ≤ 1 / 2 ∧
      (∀ ω, e ω = Top (Wlo R M) (Wlo_invariant R M) (fun z => aOne M L (Zlo M L z))
        (fun z => aTwo M L (Zlo M L z)) (fun z => aThree L (Zlo M L z)) e ω) ∧
      ∀ ω ∈ Wlo R M, E ω = extW (Wlo R M) e ω := by
  have hR0 : 0 < R := by linarith
  have hπ := Real.pi_gt_three
  have hRMπ : R ≤ M * π := by nlinarith
  have hLπ : 2 * R ≤ L * π := by nlinarith
  obtain ⟨e, hn, hf, -, -, -, huniq, -⟩ := step2_lower M L R hM hL hR hRL hRM
  refine ⟨e, hn, hf, huniq E (hc.mono (Wlo_subset_OcD R M L hR0 hRMπ hLπ))
    (fun ω hω => hb ω (Wlo_subset_OcD R M L hR0 hRMπ hLπ hω)) (fun ω hω => ?_)⟩
  have hO := Wlo_interior_subset R M L hR0 hRMπ hL hω
  have hZ : ZcR M L R ω = Zlo M L ω := by
    by_cases h : ω.re ≤ -R
    · simp only [ZcR, h, ↓reduceIte]
      have hm := Wlo_mem R M hR0 hRMπ (interior_subset hω)
      have hYlo : ω ∈ Ylo M := ⟨hm.2.1, hm.2.2, fun h0 => by rw [h0] at hm; simp at hm; linarith [hm.1]⟩
      exact (Zlo_eq_Zst M L hM hL hYlo (OiC_Yst R M L hR0 hO)).symm
    · simp [ZcR, h]
  have := hd ω hO
  rwa [hZ] at this

end DSS.Strip


/-!
#1329 leandiag: mutated statements of `DSS/StripDiagCR.lean`, `DSS/StripDiagGlue.lean`, `DSS/StripDiagInt.lean`, `DSS/StripDiagBdry.lean` (proof/FORMAL.md rows 91 to 93).
This file must NOT compile. From `lean/`:

    lake env lean review/MustFail_leandiag.lean     -- exit 1, with 19 errors

Each `wrong_x`, declared in the namespace of the library's `x`, is its statement changed so that it is false or
unprovable (a changed constant, a dropped hypothesis), or, for a helper lemma, its conclusion with a false conjunct
`0 = 1` added. The proof is `apply x <;> assumption`, which cannot close it, so every break fails for that reason and
not because a name is unknown. Made by `review/gen_leandiag.py`.
-/

set_option autoImplicit false

namespace DSS.Strip
open Real Set Filter Topology Metric MeasureTheory BoundedContinuousFunction
open DSS.EchoFreeContract (bfun)
open scoped ComplexConjugate Interval

theorem wrong_norm_cdir  :
    (‖cdir‖ = Real.sqrt 2) ∧ (0 : ℕ) = 1 := by
  apply norm_cdir <;> assumption

theorem wrong_cd_of_partials (f D : ℂ → ℂ) (ω₀ : ℂ) (hD : ContinuousAt D ω₀)
    (h1 : ∀ᶠ ω in 𝓝 ω₀, HasDerivAt (fun t : ℝ => f (ω + (t : ℂ))) (D ω) 0)
    (h2 : ∀ᶠ ω in 𝓝 ω₀, HasDerivAt (fun t : ℝ => f (ω + (t : ℂ) * cdir)) (cdir * D ω) 0) :
    HasDerivAt f (-D ω₀) ω₀ := by
  apply cd_of_partials <;> assumption

theorem wrong_glue_bd_upper {U : Set ℂ} (hU : IsOpen U) (y₀ : ℝ) {f : ℂ → ℂ} (hc : ContinuousOn f U)
    (hd : DifferentiableOn ℂ f (U ∩ {z | y₀ < z.im})) {z w : ℂ} (hR : Complex.Rectangle z w ⊆ U) (hz : y₀ ≤ z.im)
    (hw : y₀ ≤ w.im) :
    (DSS.Reflection.bd f z w = 0) ∧ (0 : ℕ) = 1 := by
  apply glue_bd_upper <;> assumption

theorem wrong_glue_bd_lower {U : Set ℂ} (hU : IsOpen U) (y₀ : ℝ) {f : ℂ → ℂ} (hc : ContinuousOn f U)
    (hd : DifferentiableOn ℂ f (U ∩ {z | z.im < y₀})) {z w : ℂ} (hR : Complex.Rectangle z w ⊆ U) (hz : z.im ≤ y₀)
    (hw : w.im ≤ y₀) :
    (DSS.Reflection.bd f z w = 0) ∧ (0 : ℕ) = 1 := by
  apply glue_bd_lower <;> assumption

theorem wrong_glue_horizontal {U : Set ℂ} (hU : IsOpen U) (y₀ : ℝ) {f : ℂ → ℂ} (hc : ContinuousOn f U)
    (hd1 : DifferentiableOn ℂ f (U ∩ {z | z.im < y₀})) (hd2 : DifferentiableOn ℂ f (U ∩ {z | y₀ < z.im})) :
    (DifferentiableOn ℂ f U) ∧ (0 : ℕ) = 1 := by
  apply glue_horizontal <;> assumption

theorem wrong_ray_re (s σ : ℝ) :
    ((ray s σ).re = s + σ) ∧ (0 : ℕ) = 1 := by
  apply ray_re <;> assumption

theorem wrong_ray_im (s σ : ℝ) :
    ((ray s σ).im = σ) ∧ (0 : ℕ) = 1 := by
  apply ray_im <;> assumption

theorem wrong_ray_self (ω : ℂ) :
    (ray (ω.re - ω.im) ω.im = ω) ∧ (0 : ℕ) = 1 := by
  apply ray_self <;> assumption

theorem wrong_ray_R (s R : ℝ) :
    (ray s R = (((s + R : ℝ) : ℂ)) + (R : ℂ) * Complex.I) ∧ (0 : ℕ) = 1 := by
  apply ray_R <;> assumption

theorem wrong_Kd_hasDerivAt (G : ℂ → ℂ) (R : ℝ) (hc : Continuous fun σ : ℝ => G ((σ : ℂ) + (R : ℂ) * Complex.I))
    (hint : ∀ ξ : ℝ, IntegrableOn (fun σ : ℝ => G ((σ : ℂ) + (R : ℂ) * Complex.I)) (Ioi ξ)) (ξ : ℝ) :
    HasDerivAt (Kd G R) (G ((ξ : ℂ) + (R : ℂ) * Complex.I)) ξ := by
  apply Kd_hasDerivAt <;> assumption

theorem wrong_continuous_ray (s : ℝ) :
    (Continuous (ray s)) ∧ (0 : ℕ) = 1 := by
  apply continuous_ray <;> assumption

theorem wrong_hasDerivAt_ray_σ (s σ : ℝ) :
    (HasDerivAt (ray s) cdir σ) ∧ (0 : ℕ) = 1 := by
  apply hasDerivAt_ray_σ <;> assumption

theorem wrong_hasDerivAt_ray_s (s σ t : ℝ) :
    (HasDerivAt (fun t : ℝ => ray (s + t) σ) 1 t) ∧ (0 : ℕ) = 1 := by
  apply hasDerivAt_ray_s <;> assumption

theorem wrong_Jd_dirc (G : ℂ → ℂ) (R : ℝ) (ω : ℂ) (V : Set ℂ) (hV : IsOpen V) (hG : DifferentiableOn ℂ G V)
    (hseg : ∀ σ ∈ Icc ω.im R, ray (ω.re - ω.im) σ ∈ V) (hy : ω.im ≤ R) :
    HasDerivAt (fun t : ℝ => Jd G R (ω + (t : ℂ) * cdir)) (cdir * G ω) 0 := by
  apply Jd_dirc <;> assumption

theorem wrong_Jd_dir1 (G : ℂ → ℂ) (R : ℝ) (ω : ℂ) (V : Set ℂ) (hV : IsOpen V) (hG : DifferentiableOn ℂ G V)
    (hseg : ∀ σ ∈ Icc ω.im R, ray (ω.re - ω.im) σ ∈ V) (hy : ω.im ≤ R) :
    HasDerivAt (fun t : ℝ => Jd G R (ω + (t : ℂ))) (G (ray (ω.re - ω.im) R) + G ω) 0 := by
  apply Jd_dir1 <;> assumption

theorem wrong_Hd_dir_one (G : ℂ → ℂ) (R : ℝ) (ω : ℂ) (V : Set ℂ) (hV : IsOpen V) (hG : DifferentiableOn ℂ G V)
    (hseg : ∀ σ ∈ Icc ω.im R, ray (ω.re - ω.im) σ ∈ V) (hy : ω.im ≤ R)
    (hlc : Continuous fun σ : ℝ => G ((σ : ℂ) + (R : ℂ) * Complex.I))
    (hlint : ∀ ξ : ℝ, IntegrableOn (fun σ : ℝ => G ((σ : ℂ) + (R : ℂ) * Complex.I)) (Ioi ξ)) :
    HasDerivAt (fun t : ℝ => Hd G R (ω + (t : ℂ))) (G ω) 0 := by
  apply Hd_dir_one <;> assumption

theorem wrong_Hd_dir_c (G : ℂ → ℂ) (R : ℝ) (ω : ℂ) (V : Set ℂ) (hV : IsOpen V) (hG : DifferentiableOn ℂ G V)
    (hseg : ∀ σ ∈ Icc ω.im R, ray (ω.re - ω.im) σ ∈ V) (hy : ω.im ≤ R) :
    HasDerivAt (fun t : ℝ => Hd G R (ω + (t : ℂ) * cdir)) (-G ω) 0 := by
  apply Hd_dir_c <;> assumption

theorem wrong_diag_hasDerivAt (G : ℂ → ℂ) (R : ℝ) (V O : Set ℂ) (hV : IsOpen V) (hO : IsOpen O)
    (hG : DifferentiableOn ℂ G V) (hOR : ∀ ω ∈ O, ω.im ≤ R)
    (hseg : ∀ ω ∈ O, ∀ σ ∈ Icc ω.im R, ray (ω.re - ω.im) σ ∈ V)
    (hlc : Continuous fun σ : ℝ => G ((σ : ℂ) + (R : ℂ) * Complex.I))
    (hlint : ∀ ξ : ℝ, IntegrableOn (fun σ : ℝ => G ((σ : ℂ) + (R : ℂ) * Complex.I)) (Ioi ξ)) :
    ∀ ω ∈ O, HasDerivAt (Hd G R) (G ω) ω := by
  apply diag_hasDerivAt <;> assumption

theorem wrong_boundary_ode (f Φ : ℂ → ℂ) (y₀ δ a b : ℝ) (hδ : 0 < δ)
    (hfc : ContinuousOn f {z : ℂ | y₀ ≤ z.im ∧ z.im ≤ y₀ + δ ∧ a ≤ z.re ∧ z.re ≤ b})
    (hΦc : ContinuousOn Φ {z : ℂ | y₀ ≤ z.im ∧ z.im ≤ y₀ + δ ∧ a ≤ z.re ∧ z.re ≤ b})
    (hd : ∀ z : ℂ, y₀ < z.im → z.im ≤ y₀ + δ → a < z.re → z.re < b → HasDerivAt f (Φ z) z) :
    ∀ x : ℝ, a < x → x < b →
      HasDerivAt (fun t : ℝ => f ((t : ℂ) + (y₀ : ℂ) * Complex.I)) (-Φ ((x : ℂ) + (y₀ : ℂ) * Complex.I)) x := by
  apply boundary_ode <;> assumption

end DSS.Strip
