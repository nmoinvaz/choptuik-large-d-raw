**The constants of this system (13.8.1, with the weight w on the horizon).**
1. X = ℝ¹⁰ × (ℓ¹_w)¹² × (ℓ¹_{ρc})¹², max norm; ζ scaled as in 13.4; H = (F, y − T(y; ζ)); F is linear in y, so D²H = (0, −D²T).
2. Domain: the horizon series in ‖a‖_w = Σ|a_q| w_q (w_q = C(s+q−1,q) ν^q), the centre geometric at ρ_c = 0.72.
   Products by ‖ab‖_w ≤ ‖a‖_w ‖b‖_w (13.10.1). The shift t· has norm w₁ = sν (not ν), 1/(1−t) has norm (1−ν)^{−s}.
3. Image after the division by L_k: T_k = −L_k⁻¹ r_k. The x-derivative of r_k is (m+1)U_{m+1} at order m, and its largest
   factor k is the one L_k divides by, so T maps ℓ¹_w to itself with no gap between two weights (13.8 used the same
   causality). What the weight changes is the ratio w_{q+1}/w_q = ν(s+q)/(q+1) of each shift and each ∫.
4. The join at the join point: row_j(y) = Σ_q t_l^q y_q has norm sup_q t_l^q/w_q ≤ 1 iff the ratio w_{q+1}/w_q stays ≥ t_l,
   so the weight must end in ratio ≥ t_l = 0.51 (a smaller ν is unbounded) and, for λ < 1, in ratio ≤ 0.54: ν ∈ [0.51, 0.54].
5. Y₀ = ‖A H(x̄)‖: ‖Y F_s‖ = 10⁻²⁹⁹ (finite orders), the tails' floor 10⁻¹²⁰; the norm of the point's own series is 1.1 to 2.3 (grid), so no price there.
6. Z₀ = 0: Â is the exact inverse of the finite block (A = [[Â, 0], [CÂ, I]]).
7. Z₁ = max(κ, λ_w + ‖C‖κ): κ = ‖Â_rows‖_w (sup_{q>K0} t_l^q/w_q + (x_l/ρ_c)^{K+1}), Â_rows = (Y, S Y) = A4 below; λ_w ≤ λ(ν_eff),
   ν_eff = ν (s+K0+1)/(K0+2) the largest ratio on q > K0 (13.8.3's λ at that geometric weight bounds λ_w, since the kernel is a
   nonnegative majorant); ‖C‖ (the tail's response to the finite orders) is not computed.
8. Z₂ = ‖A D²H‖/r: Â acts on the finite outputs of D²T and the identity on its tail outputs, so Z₂ ≈ ‖Â D²T_fin‖ + μ_tail
   (horizon about 2, centre 48.4), not ‖A‖ ‖D²T‖. The scan forms Σ|D²T[(c,j); a, b]| ‖Â e_(c,j)‖_w / (w_a w_b) over pairs (Z2r).
