# Task: independent review of the group bound for cut tails, blind (#361)

You run on a Fly sprite for t5, the coordinator of choptuik-large-d. You did not write `proof/lemmaZ_cut_group.md` or `solver/proof/route3_cut_group.py` and have not seen them.

**Where it stands.** Lemma Z of route 3 (the harmonic tail falls fast enough at every odd order nu) needs one inequality for products of tails, some of them cut. F916 found it missing; F924 records a proof by hand, written on 2026-12-23. t5 has checked its algebra line by line. Nobody else has, and Lemma Z for every odd nu >= 553 rests on it. Your job is to break it or confirm it.

**The statement.** nu odd >= 203, omega = 2 pi/1.64389375, kappa_0 = 0.9 omega^2/4, c = 1.81, gamma = 2/(nu omega + 1), K = kappa_0 e^gamma, u = 1.02, q = 0.035, r_k = |a^1_k|, t_l = prod_{k<l} r_k, L0(m) = ceil(c m), w_m = (99/m)^2. The tail of odd order m >= 101 is f_m(l) = u (K m^2)^l / l! for l < L0(m) and U_m t_l e^{gamma l} / (C q^{m/2} w_m) for l >= L0(m). Given the level gate G: U_m t_{L0(m)} <= 10^{-9.65} T_m(L0(m)) for every odd m >= 101 (T_m of `notes/P6_route3.md` 10.19). Claim: for n >= 2 odd orders m_i >= 101 with sum m_i <= nu and every L < L0(nu), the convolution f_{m_1} * ... * f_{m_n} at L is at most u^n (K nu^2)^L / L!.

**Part 1, blind (commit before opening the two files above).** From `notes/P6_route3.md` 10.10, 10.17, 10.19, 10.20 and `proof/lemmaZ_review.md`, WITHOUT 10.19's correction paragraph's link, write `~/out361s/derivation.md`: your own proof of the claim, or the place where yours stops. Any route is welcome (induction on n, a generating function, a different split). Say what the claim needs from G and what from r_l.

**Part 2, a second numerical test, by your own code.** `solver/proof/lemmaz_group_second.py` in python-flint balls (the first uses float64 logarithms): enclose the ratio group/bound for (a) every pair at nu = 203, 303, 553 and every L < L0(nu), not a sample of L; (b) triples and quadruples of the smallest orders and of orders next to nu/2 and nu - 202, at the same nu; (c) the pairs with sum m_i = nu - 1 at nu = 1437 for L within 60 of each L0(m_i) and within 60 of L0(nu). Print the largest ratio of each class and where it sits. Decide from it where the claim is tightest, and compare with the proof's own answer (its margin is said to be thinnest when all tails are cut and sum m_i = nu - 1). Controls that must exit 1: the gate 10^{-9.65} replaced by 10^{+9}; the cut tail replaced by twice the slot of order nu; e^{gamma l} dropped from the slots but kept in the tails must be judged by you: say beforehand whether it should fail.

**Part 3, the proof line by line.** A table of its steps (L1, the subsets, (i), (ii), L2, Stirling, the maximum over lambda, Lemma E in its four ranges of y, the number of terms, the weights, (F) in its cases) with a verdict each: holds, holds with a different constant, or fails (with numbers). Check its constants (0.001, 1.01/y, 0.63, 183, 0.98, 179k, 0.6 nu, 0.45 T, 2.7k + 1.9) by hand or in balls over their whole ranges. Recompute Lemma E on 0.5 <= y <= 0.9991 by your own branch and bound, not by calling the first script.

**Part 4, what G rests on.** G is checked in balls for m <= 6001 and by the closed argument "f rises" of 10.19.3 beyond. Read 10.19.3 and Lemma U (10.18.1): does the closed argument prove G for every odd m > 6001, with the constant 10^{-9.65}, given Lemma U? Prove it in at most 15 lines, or say what is missing.

Write-up: `proof/lemmaZ_cut_group_review.md`, at most 100 lines, the verdict first. Edit no other file but `solver/proof/check_la_sites.py` (exemptions) and the generated index. Tables you need: `~/tab361r/t99_2910.pkl` and `~/tab361r/crude351.pkl` (made by `route3_super.py`; reading them is fine, say that they are shared).

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/w361s` on branch `wip/i361-cutgroup-review`, made from origin/main. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch origin/main..HEAD -o ~/out361s/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/out361s/<name>.log 2>&1 &` and wait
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
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/out361s/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since origin/main`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 6 hours from your start. Write `date -u` to `~/out361s/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/out361s/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
- Before your report, run `check_csv_makers.py` (every CSV you add must be named in a tracked script, with the command that writes it) and `make_doc_index.py write`. Say in the script if it needs an 80-bit `np.longdouble`:
  ARM Macs have only 64 bits, so such a script must stop there with a message.
