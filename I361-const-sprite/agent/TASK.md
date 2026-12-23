# Task: the constants under Lemma U for every order, and for an interval of omega (#361)

You run on a Fly sprite for t5, the coordinator of choptuik-large-d.

**Where it stands.** Route 3 of #361 bounds the tail of the harmonics at the first tuned order (notes/P6_route3.md 10.10, 10.16 to 10.20). Lemma Z, the cut-tail bound and Lemma U with the crude bounds L1 to L5 have each had an independent review with a second program (proof/lemmaZ_review.md, lemmaZ_cut_group_review.md, lemmaU_review.md). Two things under them have not:
1. the constants of 10.10.2 (t_1, tau, r_1, cbar, c_S, B_a, B_b, Theta_s, Theta_v, Theta_d), whose sups are claimed for *every* l and j by a grouped bound beyond 60. The review of Lemma U recomputed them to l, j = 1500 only;
2. everything is at one value of omega (2 pi/1.64389375 as a ball). omega* and omega_M differ from it and from each other, so no statement about |omega* - omega_M| can use the constants until they hold on an interval that contains both.

**Part 1, blind.** Read 10.10 to 10.10.1 and only the table of 10.10.2. Before reading the rest of 10.10.2, D_entire.md 6.3, B5 and `route3_rest.py`, write your own proof that each sup is finite with your own tail bound for l, j beyond a cut of your choice, and commit it as `~/out361w/derivation.md` (its own git repository).

**Part 2, second implementation.** `solver/proof/route3_const_second.py`, python-flint balls, nothing imported from `route3_*`: each constant of the table for every l and j (a finite part and your tail bound), against the table: yours at most the table's, or an explained difference. Lemma C (the constant tau, for every n) the same way. Controls that must exit 1: tau = 2; the interior group of the tail dropped; the far-end terms i = j, j + 1 dropped from V and V'.

**Part 3, the interval.** Find which numbers of Lemma U, of Crude's levels (`solver/proof/data/route3_h1_crude.csv`) and of the gate G (10.19.3) depend on omega, and how. Then:
(a) the constants of Part 2 with omega as a ball of relative radius r, for r = 1e-6, 1e-5, 1e-4, 1e-3: a table of each constant's upper end;
(b) the closing step of Lemma U at K = 4.2 with those constants (`lemmau_second.py --closing` has the step; import it, that file is a reviewed second program): the largest r at which it closes;
(c) the interval needed: from solver/inner_stokes/data/zeros_by_M.csv and proof/B_tail_M7.md, |omega_M/omega* - 1| for M = 3, 5, 7, 9. For which M does the interval of (b) cover it?
(d) Lemma Z and the cut-tail bound: list each place where omega enters (kappa_0, mu, q, C, w_m, the tables), and say for each whether a ball of omega goes through, needs a new table, or breaks the argument. No code for this item.
State plainly what is proved for the interval and what is not. A table computed at one omega does not bound its neighbours unless you bound the derivative.

Write-up: `proof/route3_const_review.md`, at most 110 lines, the verdict first, then the table of constants (theirs, yours, tail bound), then the interval. Edit no other file but `solver/proof/check_la_sites.py` (exemptions) and the generated index. If a sup is wrong, give the smallest counterexample and say which statements fall with it.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/w361w` on branch `wip/i361-const`, made from commit 081a1de59 (about to be merged). Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch 081a1de59..HEAD -o ~/out361w/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/out361w/<name>.log 2>&1 &` and wait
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
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/out361w/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since 081a1de59`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 7 hours from your start. Write `date -u` to `~/out361w/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/out361w/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
- Before your report, run `check_csv_makers.py` (every CSV you add must be named in a tracked script, with the command that writes it) and `make_doc_index.py write`. Say in the script if it needs an 80-bit `np.longdouble`:
  ARM Macs have only 64 bits, so such a script must stop there with a message.
