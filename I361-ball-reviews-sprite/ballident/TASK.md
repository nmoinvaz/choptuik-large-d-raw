# Task: write the missing lemmas of solution 2's mode count (#361, P13 of notes/PROOF_QUEUE.md)

You run on a Fly sprite for t5, the coordinator of choptuik-large-d. The issue text is in ~/outballident/issue.md. Your worktree starts from the branch wip/i361-ball-review2 (2a5e9a117), which holds the note, the programs and the second review.

**The state.** proof/A_all_modes_cut.md counts the multipliers of the second echoing solution at D = infinity: five outside |z| = exp(-0.1 pi/omega). The run in balls closed (left side 3.154e-3, ~/outballrev2/go2.log). The second review (proof/A_all_modes_cut_review2.md) found every closing lemma true, and lists in section 8 what is still missing before the count may be called a count of growing modes. You write what is missing. A third agent, not you and not the reviewer, will read it.

**Work, in this order**
1. **Lemma I.** The multipliers nu of the monodromy M and the growing modes lambda, nu = -exp(lambda pi/omega), correspond with equal algebraic multiplicity. The review's section 7 has a sketch. Write the full proof as a section of proof/A_all_modes_cut.md: the spaces and domains named, the Jordan chains, what holds one per strip |Im lambda| <= omega. Then the point the sketch leaves out: find the definition of a growing mode in proof/A_all_modes.md and A_all_modes_second.md (analytic at the center and across the light cone, in the l1 space of scaled coefficients) and prove that such a mode is an eigenvector in the space of M, and conversely. If one direction fails, say which modes the count then covers. No claim of completeness is needed; say so.
2. **H1 without the cited theorems.** The review's section 6 gives a Dyson series in the semigroup of D that yields the evolution family, the compactness of M and the log-norm bound. Write it out in full with its constants, and prove that gamma is finite for the true solution by the moment argument given there (the printed gamma is a sum for the center with a flat slack, not a bound for the true solution: correct that sentence).
3. **The crop.** State that the ball fields are cut at |mu| = 215 with no remainder, and why the allowance TRUNC covers it: cite the review's check `trunc` with its two numbers. If a lemma is possible with little work, prove it instead.
4. **H2x.** The review's finding 1: the weight in `tail_terms` that made Lemma H2x necessary is itself not needed. Rewrite section 11 so that the count does not rest on H2x: the run used the envelope (H2ENV 147:1:0.2231), the review confirmed it in balls, and the flat run gives the same count. Say which of the three the certificate cites.
5. **The second circle.** The count outside r = 0.928 does not locate the two multipliers that are not exact modes. t5 runs the same criterion at Re lambda = 0.5, |z| = 1.4535, on the stored steps (`mode_cut_ball.py run --circle=0.5 --want=4`, branch wip/i361-ball-close b3f89ff5b). Write the section: why every bound of the tail holds at the larger radius (check each place where r enters: a21, a22, Lemma 4), and the conclusion from the two counts together: exactly four multipliers with Re lambda > 0.5, two of them exact modes 1 and 2, so exactly three growing modes besides the two that only change the coordinates, or say precisely which of lambda = 0, 1, 2 are of that kind and why (A_all_modes_second.md section 2). Leave the numbers of that run as `TODO(t5)`: they come in ~/outballident/circle.txt.
6. **Status.** A closing table: each ingredient, its status word (AGENTS.md), and the trusted code. *Certified* only for what all lemmas and the runs support; anything else keeps *conditional* with the hypothesis named.

**Rules of evidence.** Every statement that the review calls *(unverified)* or a sketch is proved, or keeps that label. Where you find the review wrong, say so with the reason. A check by program for each new constant (python-flint, with --mutate=), in solver/inner_conv/ball_ident_check.py.

**Deliverables:** the changed proof/A_all_modes_cut.md, solver/inner_conv/ball_ident_check.py, REPORT.md. The other notes and programs stay as they are; what they say wrongly goes into the report. The center is ~/in361b/centre_36_m131.json (read only).

**Memory.** At most 3 GB in all, 2 processes, no single run over 20 minutes; a Lean agent shares this sprite. Stop at 6 hours.

If the permission check declines a command, stop that line of work and write it in the report. Do not try the same thing in another form.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/wballident` on branch `wip/i361-ball-ident`, made from commit 2a5e9a117. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch 2a5e9a117..HEAD -o ~/outballident/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/outballident/<name>.log 2>&1 &` and wait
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
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/outballident/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since 2a5e9a117`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 7 hours from your start. Write `date -u` to `~/outballident/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/outballident/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
- Before your report, run `check_csv_makers.py` (every CSV you add must be named in a tracked script, with the command that writes it) and `make_doc_index.py write`. Say in the script if it needs an 80-bit `np.longdouble`:
  ARM Macs have only 64 bits, so such a script must stop there with a message.
- If the permission check declines a command, stop that line of work and write it in the report. Do not try the same
  thing in another form.
