"""steps_law.py LAM D_SIGMA [TOL]: forecast of the residual-inverse-iteration step count from the distance d = |lam - sigma|.
Law (from jobs 1 and 5 of #1274, a fit of two runs, not a theorem): the asymptotic ratio of successive changes is
r = 0.55 d (job 1: 0.0265 at d 0.0453; job 5: 0.254 at d 0.476), and the step-k change is about 0.35 d r^(k-1), good to
a factor 3 (job 1 steps 3, 5, 8: 1.2e-5, 4.4e-9, 8.5e-14 observed against 1.1e-5, 7.8e-9, 1.3e-13; job 5 step 6 5.4e-4
against 1.8e-4). The run stops at the first step with change <= tol lam. Steps are capped at max_it 16."""
import sys, math
def steps(lam, d, tol, f=1.0):
    r = 0.55 * d
    k = 1
    while k < 99 and 0.35 * f * d * r ** (k - 1) > tol * lam:
        k += 1
    return k
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "selftest":
        assert steps(7.27297, 0.0453, 1e-13) == 8, steps(7.27297, 0.0453, 1e-13)
        print("job 1 at tol 1e-13: 8 steps, as observed; job 5 d 0.476 at tol 1e-15:", steps(8.76033, 0.4762, 1e-15))
        sys.exit(0)
    lam, d = float(sys.argv[1]), float(sys.argv[2]); tol = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-15
    print(f"lam {lam} d {d}: ratio r {0.55 * d:.3g}; steps {steps(lam, d, tol)} (factor-3 range {steps(lam, d, tol, 1/3)} to {steps(lam, d, tol, 3)}); cap 16")
