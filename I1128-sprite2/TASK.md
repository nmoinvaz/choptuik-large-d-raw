# Task: a D-uniform bound for form S's slaving solve (#1128, question 1), choptuik-large-d

**Why.** In form S the metric function B = 1/a² is slaved at each x to p, m and c by a periodic linear solve in θ:

    L (B − 1) = q,   L = ω ∂_θ − (n − 1) − q,   q = ((x − c) p² + (x + c) m²)/x,   n = D − 2.

notes/LIT_GAPS_DSS.md §2 measured (n − 1)‖L⁻¹‖₂ = 0.9987 to 1.0000 at D 68 to 264. A proof at large D needs this as a
lemma with an explicit constant, uniform in D. #1128's first question is that lemma. This is a desk task with a numerical
check, not a certificate.

**Steps.**
1. Read notes/LIT_GAPS_DSS.md §2 (and `solver/lit_gaps_dss/`), notes/FORM_S_NK.md, `hp/form_s.py` (its docstrings give form
   S's equations and the state's layout), notes/RT_FORMULATION.md §5b and #89's plan in PROOF.md §6. Derive the
   equation for B yourself from the momentum constraint and check it symbolically against the code's (sympy).
2. Prove a bound on L⁻¹ in the sup norm, in L²(θ) and in the analytic norm of a strip |Im θ| ≤ σ (weighted Fourier
   coefficients), each with an explicit constant and its hypotheses on q stated. Where q ≥ 0 (x ≥ c) an integrating
   factor or the maximum principle should give 1/(n − 1); inside the light cone (x < c) q need not have a sign, so say what
   lower bound on q the lemma needs, and prove what can be said about q there from the regularity at the centre
   (p − m = O(x)). Cover the horizon, where the equation is taken at its own point. Do the same for the first and
   second derivatives of B with respect to p, m and c, which is what a Newton-Kantorovich estimate uses.
3. State what the bound gives for B − 1 itself (its size in n) and for the sign of B.
4. A script `solver/lit_gaps_dss/slaving_bound.py` that reads form S states (`~/states/release_ls_h*_D*.npz`: D 250, 300,
   519, 1000, 2000, 4000, 8000, 20000 and 32000, eight-part numbers in fields zh, zl, z2 ... z7 with a `meta` JSON), builds
   L at every node and at the horizon by the state's own collocation in θ, and prints the measured norms beside your bounds.
   The bound must hold at every node and D. Include a planted case with a known inverse, and a `--mutate=` that breaks the
   sign of q's c term and must fail. Write a forecast for D 8000 and 32000 from the smaller D before you read them.
5. Say what this does and does not give for a certificate at one D or for all large D (#89): the other parts of form S's
   linearization stay unbounded, so name them.

Write `notes/SLAVING_BOUND.md` with the lemma, its proof, the table and the limits. Status words as in AGENTS.md:
*proved* only for a complete proof by hand, marked "not reviewed". Prior work: say what notes/LIT_GAPS_DSS.md already
holds, and make no claim of novelty. Edit only that note and that script (and the generated index, `make_doc_index.py
write`).

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/w1128` on branch `wip/i1128-slaving`, made from origin/main. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch origin/main..HEAD -o ~/out1128/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/out1128/<name>.log 2>&1 &` and wait
  on its log. Your shell's background jobs die after 2 hours. `hpkernel` is not installed and must not be built.
- Edit only the files your task names. Never edit README.md or the papers. If a note or a log says something wrong,
  report it; do not fix it unless the task says to.
- Commit messages: a title of at most 72 characters (count it), with a prefix the repository's history uses (`proof:`,
  `notes:` or the script's name), a body of 1-3 sentences, no attribution lines, and no mention of AI.
- Every number you quote comes from a file a script wrote. Read times from `date -u`. Say what each ± is.
- Every new check must be able to fail: give it a `--mutate=` that makes it fail, run that, and give the exit code.
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/out1128/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since origin/main`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 3 hours from your start. Write `date -u` to `~/out1128/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/out1128/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
