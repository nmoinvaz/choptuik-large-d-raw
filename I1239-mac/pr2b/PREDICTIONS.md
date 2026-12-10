# PR 2b loop check: predictions, written 2026-12-10 15:26 UTC before the build finished

Branch wip/i1239-newton-loop-gcr f3c59ae0c, state highm15_D3.7000_M80.npz, loop_check.py --threads=6.

1. The 12 bit-for-bit cases stay bit for bit: the dd, f64 and f64h paths change only in the factor's wrapper (StepF::Lu)
   and the observer's extra argument, which is (0, True, [], 0.0) for them.
2. f64g, f64hg, f64gblock: within the bound. Both engines converge; step counts equal or within one; 3 to 6 products
   per step away from the floor; |Delta_py - Delta_rs| below 1e-27.
3. Control --cases=f64g --mutate=gcr_tol (rust step_tol 1e-2): fires on the step count, the rust engine taking at
   least two more steps than the Python one (its steps nearly the plain f64 ones, whose f64 case takes more steps).

## Run 1 (f3c59ae0c + fixup 1c02ef874), 15:41-16:06 UTC: what came out
- 1: held, the 12 cases bit for bit.
- 2: held, f64g, f64hg and f64gblock: 3 steps and products [3, 3, 3] on both engines, the same final Delta bits.
- 3: MISSED. gcr_tol did not fire: with step_tol 1e-2 the rust loop took 2 products per step and still converged in 3
  steps to the same Delta. On this state the plain f64 step already converges in 3 steps (the f64 case), so the
  refinement's tolerance cannot change the outcome. The control is replaced.
- run.sh reported rc 0 for every step: its echo read $? after $(date). ulp.log shows FAIL (fires); the rc lines are
  wrong, not the checks.

## Run 2 predictions, written 2026-12-10 16:09 UTC before its build
The sized cases now also compare each step's retry_dd, switch_dd and gmres_converged flags and its products (within
one). New case f64gfar (far start, jac f64hg). New control --mutate=jvp (rust products with JVP_MUT_HORIZON).
4. The 12 cases stay bit for bit; f64g, f64hg, f64gblock pass as in run 1.
5. f64gfar: 5 to 7 steps on each engine, the same path, products 3 to 6 per step, Delta within the bound.
6. --cases=f64g,f64gfar --mutate=jvp fires on both: the wrong products give the rust steps a wrong Jacobian, so its
   correction loop does not converge (gmres_converged False, products at 30) or its steps are refused and retried.
