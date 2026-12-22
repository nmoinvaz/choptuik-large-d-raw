# Task: test whether S₁ exists on a circle of complex amplitude, and what a Cauchy bound there would give (#363)

**Why.** #363 asks for a proved bound on the coefficients σ_k of the multiplier S₁(x), x = A². The kernel route failed (`~/w363c/proof/P5_scope.md`
§6). The first remaining option (proof/D_entire.md §4 item 2) is a Cauchy estimate: if |S₁| ≤ M on |x| = R then |σ_k| ≤ M/R^k for every k.
It needs the tuned inner solution to exist at every complex amplitude on that circle. Nobody has looked. You look, numerically, and say
whether the route is worth a proof attempt. Numerical evidence only: no certificate, no proof.

1. Read D_entire.md §§1 to 5, P5_scope.md §§1, 2, 6, notes/LARGE_D_INNER.md's equations, AGENTS.md's inner-selection rules, and the code:
   `solver/inner_stokes/lateral_np.py`, `full_M.py`, `nested.py`, `hier.py`; `solver/inner_amp/amp_flint_par.py` and its stored σ_k (22 orders; find the
   file `solver/proof/entire_cert.py` reads).
2. Extend the inner problem to complex A holomorphically: at real A harmonic −μ is the conjugate of harmonic μ, so carry both as independent
   unknowns, with no conjugate or absolute value anywhere (a conjugate makes the result non-holomorphic and the Cauchy estimate void). Say which
   tuning conditions hold (the higher multipliers S_ν = 0, ν ≥ 3) and at which M. Write `solver/inner_stokes/complex_amp.py --M=3|5`.
3. Checks before any reading, each with a mutation that must fail: at real A it reproduces `full_M.py` or `nested.py` (S₁, f_ν) to 1e-9; the
   Cauchy–Riemann test (the difference quotient along the real and the imaginary direction of x agree); at |x| = 1 S₁ agrees with the series Σ σ_k x^k
   to the truncation of M (the σ_k are for all harmonics, so say what M = 3 and 5 leave out and compare M = 3 with 5); a mutation that puts one conjugate
   back must fail the Cauchy–Riemann test.
4. Commit the forecast, from the 22 stored σ_k alone: sup |S₁| on |x| = R for R = 2, 5, 10, 15, 20, and where on the circle it sits (the observed
   type is an arc, D_entire.md §7.1). Then continue the solution from the real axis around the circle, at R = 2, 5, 10, 15, 20, in steps of the
   argument you justify, with a stop rule: a step halved more than 8 times, or a tuning Jacobian that turns singular, is a failure to continue,
   recorded with its x and what goes wrong there (a pole of the inner solution crossing the path, a fold of the tuning, or lost digits).
   After a full circle S₁ must return to its start value: a mismatch means a branch point of the tuned family inside, which ends the route at that R.
5. For each R that closes: sup |S₁| on the circle (at least 64 points, and twice as many to show it is resolved), the coefficients recovered by the
   discrete Cauchy integral against the stored σ_k for k ≤ 12 (this is the strongest check: they must agree to M's truncation), and the tail bound
   M (x₀/R)^{K+1}/(1 − x₀/R) at x₀ = A*² for K = 12 and 22, against the size the certificate needs (D_entire.md §3).
6. Verdict: the largest R that closes, whether the bound there is small enough, what fails first beyond it, and what a proof would need (validated
   integration over a complex 2-dimensional set, how many boxes at a guess from the widths AGENTS.md quotes). If S₁ is not single-valued, or the
   solution does not exist on a needed circle, the route is closed: say so plainly. That is a result.
7. Write P5_scope.md §7 with the verdict first, and one CSV of the circles in `solver/inner_stokes/` or `data/` named by the script.

A single solve must take seconds. If one takes minutes, profile it before scaling up, and use fewer R rather than a coarser check.
## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/w363c` on branch `wip/i363-circle`, made from origin/main. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch origin/main..HEAD -o ~/out363c/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/out363c/<name>.log 2>&1 &` and wait
  on its log. Your shell's background jobs die after 2 hours. `hpkernel` is not installed and must not be built.
- Edit only the files your task names. Never edit README.md or the papers. If a note or a log says something wrong,
  report it; do not fix it unless the task says to.
- Commit messages: a title of at most 72 characters (count it), with a prefix the repository's history uses (`proof:`,
  `notes:` or the script's name), a body of 1-3 sentences, no attribution lines, and no mention of AI.
- Every number you quote comes from a file a script wrote. Read times from `date -u`. Say what each ± is.
- Every new check must be able to fail: give it a `--mutate=` that makes it fail, run that, and give the exit code.
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/out363c/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since origin/main`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 3 hours from your start. Write `date -u` to `~/out363c/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/out363c/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
