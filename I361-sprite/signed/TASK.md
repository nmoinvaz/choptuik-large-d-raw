# Task: an end-term bound that keeps the signs, for the tuned constants f_nu (#361)

**Why.** Conjecture C (notes/P6_route3.md 10.12.6) is a bound on the tuned constants f_nu for every odd nu. 10.13 proved that no induction in absolute values gives it with the lemmas we have: lemma B8s alone stops the
decay at 0.49998 per unit of nu, and L6 feeding L5 grows by (nu - 3)/8 a step. The truth is 0.0925 per unit, and 0.1932 would do. The end terms cancel, and absolute values throw that away. **Find and prove a bound of
the end terms that keeps the cancellation, or show precisely what blocks it.**

1. Read P6_route3.md 1, 10.4, 10.9 (the 1/j identity), 10.10 to 10.13, and `solver/proof/route3_open.py`, `route3_abs.py`, `route3_cancel.py`. State in three lines which sums cancel, against what, and how much
   (10.13.4's loss table: `--loss`).
2. **The structure of the cancellation**, on exact data first (nu = 3 to 17, the tables): is the end-term sum a discrete derivative (summation by parts), a telescoping part plus a rest, or a residue of a generating
   function? f_nu/f_{nu-2} tends to 0.008562392 with a branch exponent of 0.0009, which reads as a pole at x* = 116.79 of F(x) = sum f_nu x^((nu-1)/2). If F is meromorphic near x*, the recursion for f_nu is a
   convolution equation for F, and a bound of f_nu for every nu is a bound of F on a circle |x| = r with 1/r at most 0.1932^2 (r at least 26.8). Write that equation exactly (10.12.6 has the triangular recursion) and say
   whether F's equation closes on a disc of radius 26.8 or more with the lemmas' kernels summed **before** absolute values are taken.
3. **Forecast** in `~/out361j/forecast.md` which of the routes (by parts, generating function, a signed envelope) gives a rate below 0.1932, before computing.
4. **Then the best route**: the lemma with its hypotheses and proof by hand, each constant from arb (python-flint) in `solver/proof/route3_signed.py`. Test it against the tables at nu = 5 to 17: every step must lie above
   the table, and the gain per step must be at most 0.037 of itself at large nu. A step that is only a numerical sup is called *numerical evidence*, never proved.
5. **Controls** (exit 1): the sign of one of the two cancelling sums flipped, one kernel term dropped, a planted F with a branch point at 60 (your method must not return a pole's rate), a planted F with a second
   pole at 90.
6. **Write-up**: notes/P6_route3.md 10.14, verdict first, at most 100 lines. If the route fails, the first inequality that fails, by hand, is the result.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/w361j` on branch `wip/i361-signed`, made from origin/main. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch origin/main..HEAD -o ~/out361j/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/out361j/<name>.log 2>&1 &` and wait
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
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/out361j/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since origin/main`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- This sprite also runs the repository's number test for t5 now and then (8 processes, 70 s). Keep your own runs under 3 GB in all.
- Cap: 3 hours from your start. Write `date -u` to `~/out361j/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/out361j/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
