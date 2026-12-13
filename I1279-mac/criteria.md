# Pass criteria, written 2026-12-12 before the first run

## A. Stored weights (i x[i]) for the first-factor-weighted sums: bit-neutral

Premise check (decides whether A is worth building):
- bench_jac's block 0 (the horizon block, no Taylor steps) share of the Du and Fun<4> totals on
  ctx_D3.7_M48.bin, from main's build. If block 0 is under 10% of both totals, the most A can save
  (the weight's multiply on 2 of the horizon's ~7.5 sums) is under ~1.5% of a Jacobian: report and stop A.

If built:
1. Bits: the residual and every Jacobian column of the four horizon forms on ctx_D3.7_M48.bin, hashed
   per lane (Du, Fu, Fun<4>, Dtn<4>; DV, QV, OV residuals), equal main's build bit for bit.
   Control: the same hash with one input coefficient moved one ulp (PLANT=1) differs.
2. hp's lib tests: 58 passed, 0 failed, 11 ignored, as on main.
3. hp_bits on the PR passes unchanged against I1276-mac's references on all three platforms
   (ref, scaled, jets, lu, controls firing). No reference is saved again.
4. Speed: block 0's time falls on Du and Fun<4>, median of 3 alternating rounds; no total rises
   by more than the rounds' spread.

## B. Form S's centre and horizon series in fewer sums: bits change

1. Exact in rationals: each rewrite equals the old expression on random rational series
   (Fraction arithmetic), with a control (one sign flipped) that breaks the match.
2. Accuracy: on a form S state, the new series' error against a quad-double (or octo) evaluation
   is no larger than main's, per coefficient order, at double-double.
3. hp's lib tests pass (58/0/11) and the form S tests that compare forms bitwise still pass.

### A, decided after the premise check (2026-12-12 15:40)
The horizon is block 13, not block 0: 23% of Du's total, 4-5.5% of the f64 lanes'. A saves at most the weight's
multiply on 2 of ~7.5 sums (bound ~4% of Du, 0.8% of Fun<4>; likely a quarter of that) and needs two kept series and
new series_split slots in the jet-by-order form. Set aside.

## B, made concrete before the first run (2026-12-12 15:45)
State: raw I1088-dh610/L2000/lastnode_D2000.0000_step.npz (D 2000, Moebius horizon, ks 2618), git hash
392276089bb4a24974e8359adad661a2a0bb72ba. Baseline: refs-venv (release build of main 36d53150e; form_s.rs unchanged
since). Branch: its own venv, same recipe.
- B0. mob_identity.py: the rewritten Moebius loop equals the current one exactly in rationals; planted sign fires.
  (PASS, 15:30, before any Rust.)
- B1. relaxed_build_check.py on the branch build: |F_relaxed - F_naive| <= 1e-50 and its control > 1e-40, as on main.
- B2. horizon_mp_check.py: the Moebius values against mpmath within --bar 1e-40 on the branch, control firing; the
  branch's Moebius and u-sum differences from mpmath no larger than main's (same run, both builds).
- B3. The branch's form S residual at the state differs from main's by no more than main's own error against mpmath
  (B2's numbers), i.e. the rewrite moves only rounding.
- B4. hp's Rust lib tests: 58 passed, 0 failed, 11 ignored; fmt and clippy clean.
- B5. Speed, reported without a pass bar (load): horizon_mob's time at the state, naive and relaxed, main vs branch,
  alternating, 3 rounds.
- B4, made exact before the run (16:10): main 5053faa48's lib-test binary lists 73 tests, 10 ignored, so the branch
  must give 63 passed, 0 failed, 10 ignored.

## Results so far (17:20)
- B1 PASS on the three-commit branch: 3.41e-58 (bar 1e-50), control 3.69e-05.
- B2 FAILED for the u series on the three-commit branch: kernel u against mpmath's partial sum 1.21e-119 (main
  1.27e-120). Moebius equal to main's, 1.209e-53, PASS. Knock-out variants (HP_FS_UVAR, uvar_switch.patch): cs_sq
  squares neutral; the one-sum x q and the s/d pairing of r and rest each lose about half a digit; with both
  reverted the errors are main's to three digits. Third commit cut to the squares alone; B1-B4 rerun on it.
- B3: centre 2.2e-134 (D 300), 8.2e-136 (D 2000); Moebius horizon 2.1e-129 (D 300), 1.2e-125 (D 2000, where main's own
  naive-relaxed spread is 8.2e-126); steps and phase bit-identical. Control: main twice, 577/577 rows bit-identical.
- B4 PASS on the three-commit branch: 63 passed, 0 failed, 10 ignored.
- B5 method: quiet machine (load under 2 on the 1-minute average), main and branch alternating, three rounds,
  medians reported; D 300 u, mob0, mob1 and D 2000 mob1, threads 4.
