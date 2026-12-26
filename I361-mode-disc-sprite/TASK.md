# Task: a growing mode with a small radius of convergence has the full radius (#361, P13)

You run on the cloud machine choptuik-sprite2 for t5, the coordinator of choptuik-large-d. Read AGENTS.md first and follow it.

**The gap.** The counts of growing modes at D = infinity (proof/A_all_modes.md for the first solution, proof/A_all_modes_cut.md sections 13 to 15 for the second) count the modes in 𝒫: series in u with sum |h_(j,mu)| rho^j finite, rho the certificate's radius. A mode that is analytic at the center but whose series converges only for |u| < r with r < rho is not counted (gap G1 of proof/A_all_modes_cut_review3.md, item 6 of proof/A_all_spacetime_review.md section 7).

**t5's argument that no such mode exists at D = infinity. It is not reviewed. Rederive it before you use it, and say if it fails.**
Write 𝒜(r) for the space of A_all.md section 2 with radius r. K(lambda) is the operator of A_all_modes.md section 1:
K(lambda)h = A_lambda( G I(Yh) + c B_lambda( W I(Yh) + c h ) ).
1. For 0 < r <= rho the fields Y, c, W, G lie in 𝒜(r), with norms no larger than in 𝒜(rho). Multiplication by f has norm at most ||f||_r, I has norm at most r/2, and B_lambda has norm at most (1/r) sup_j 2(j+1)/|2j+2+lambda+i mu omega|. So the bracket is a bounded operator on 𝒜(r), with a bound C(r) that is finite for every r > 0.
2. Let the head be the block j <= J, |mu| <= M, and the tail the rest. On an output coefficient in the tail |A_lambda| is at most 1 / min(2J + 3 - |lambda|, (M + 1) omega - |lambda|). So the tail-to-tail part K_tt has norm at most C(r) times that, and J and M can be chosen so that this is below 1 for r and for rho at once.
3. Let h in 𝒜(r) solve h = K h. Its head h_h is a finite block, so it lies in both spaces. The tail solves h_t = K_tt h_t + K_th h_h. In 𝒜(rho) this equation has a solution; it also lies in 𝒜(r), because 𝒜(rho) is contained in 𝒜(r); in 𝒜(r) the solution is unique. So h_t lies in 𝒜(rho), and h does.
4. The same with a source in 𝒜(rho) gives the chains (Jordan blocks), one link after the other.
5. With the weight (1 + |mu|)^s, s negative, in place of 1 the same proof works (multiplication by f is bounded by the norm of f with the weight (1 + |mu|)^|s|, finite by Lemma 1 of A_all.md), and then A gains one power of |mu| per step. So "sum |h| r^j finite" can be weakened to: analytic in u for |u| < r, with coefficients that grow at most like a power of |mu|. That covers every mode that is analytic in u near the center uniformly in theta.

**Work.**
1. Write your own proof of steps 1 to 5 with explicit constants, for both parities of mu and for Re lambda > -0.1. Say where a pole of A_lambda or B_lambda could enter and why it does not. Decide whether the statement is true as it stands.
2. Say exactly which modes then remain uncounted at D = infinity. The light cone of the limit equations lies at u = 0 (t5's reading: the principal symbol at finite D gives the cone at u = c^2/n; check it). So what remains should be modes that are smooth but not analytic at u = 0, with a divergent series. Work out how fast the series of a single harmonic of the free equation (Y = 0, c = 1) grows, and state the remaining question as one precise sentence. Do not try to close it unless the proof is short.
3. Finite D. Linearize the equations of A_all.md section 1 at e = 1/n > 0. There A_lambda has the factor 1 + e(2j + 1), so it no longer tends to 0 in j but to e, and step 2 needs a condition such as (e/r) ||c||_r^2 + (smaller terms) < 1. That should say: the disc |u| < r contains the light cone. Derive the exact condition from the equations, with all terms (the equation for E changes too), and prove: every mode in 𝒜(r) with that condition is in 𝒜(rho). Compare the least r with the cone's position in proof/A_finite_D.md section 6 and its table at D = 200, 1000 and 100000. Say what this gives for Theorem M (A_all_spacetime_review.md section 5) and what it does not.
4. A program, solver/inner_conv/mode_disc_check.py, that computes the constants C(r), J and M for the first solution (center: raw I361-modes, copy in ~/in361b if present; otherwise use the coefficients that the notes' programs read, and say which) and for the second (~/in361b/centre_36_m131.json), at r = rho/2 and rho/8, and that tests step 3 on a truncated system: solve the tail equation at radius r and at radius rho for an exact mode (lambda = 1) and compare with the mode itself. Three mutations must fail, one of them a wrong power of r in B_lambda.

**Deliverables:** proof/A_all_modes_disc.md, at most 170 lines, the verdict first, plain sentences before symbols; the program; a CSV for the constants. Propose, in the report only, the sentences that should change in A_all_modes.md, A_all_modes_cut.md section 15 and A_all_spacetime_review.md. Status words: *proved* for what you prove by hand. If a step of t5's argument is wrong, say so first, with the sentence that fails.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/wmodedisc` on branch `wip/i361-mode-disc`, made from commit c7e69e142. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch c7e69e142..HEAD -o ~/outmodedisc/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/outmodedisc/<name>.log 2>&1 &` and wait
  on its log. Your shell's background jobs die after 2 hours. `hpkernel` is not installed and must not be built.
- The sprite may have only 8 GB and no swap, and it restarts when memory runs out. Run every sympy command, and any Python run that builds large tables, as
  `( ulimit -v 4500000; nice -n 10 ~/venv/bin/python ... )`, so it fails with a traceback instead. Do not cap Lean. `sympy.simplify` and `solve` on logarithms with
  rational coefficients can fill the memory in a minute; solve linear equations by their coefficients.
- Scripts take output paths as arguments. Never write a path of your own home folder into a script in the repository.
- Edit only the files your task names. Never edit README.md or the papers. If a note or a log says something wrong,
  report it; do not fix it unless the task says to.
- Commit messages: a title of at most 72 characters (count it), with a prefix the repository's history uses (`proof:`,
  `notes:` or the script's name), a body of 1-3 sentences, no attribution lines, and no mention of AI.
- Every number you quote comes from a file a script wrote. Read times from `date -u`. Say what each ± is.
- Every new check must be able to fail: give it a `--mutate=` that makes it fail, run that, and give the exit code.
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/outmodedisc/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since c7e69e142`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 6 hours from your start. Write `date -u` to `~/outmodedisc/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/outmodedisc/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
- Before your report, run `check_csv_makers.py` (every CSV you add must be named in a tracked script, with the command that writes it) and `make_doc_index.py write`. Say in the script if it needs an 80-bit `np.longdouble`:
  ARM Macs have only 64 bits, so such a script must stop there with a message.
- If the permission check declines a command, stop that line of work and write it in the report. Do not try the same
  thing in another form.
