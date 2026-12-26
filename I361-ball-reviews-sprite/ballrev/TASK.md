# Task: an independent review of the ball-arithmetic count of solution 2's growing modes (#361, P13 of notes/PROOF_QUEUE.md)

You run on a Fly sprite for t5, the coordinator of choptuik-large-d. You wrote none of this work. The issue text is in ~/outballrev/issue.md. Your worktree starts from the branch under review, wip/i361-modes-ball (296bee7dc).

**The claim** (proof/A_all_modes_cut.md section 9, solver/inner_conv/mode_cut_ball.py): the criterion (**) of that note, evaluated in python-flint balls, bounds the difference between the whole linearized system's monodromy and that of its head of J layers and N harmonics, so that the number of multipliers outside the unit circle is the head's: 5 for the second solution at D = infinity (3 growing modes and 2 gauge ones). t5 is running the full size, J 80 and N 101, on another machine now. You review the program and its lemmas, not that run.

**Read first:** proof/A_all_modes.md, A_all_modes_tail.md and A_all_modes_cut.md sections 1 to 7 (the system, hypotheses H1 to H4, the criterion), proof/A_all_modes_tail_review.md. Read section 9 and the code only after step 2.

**Steps**
1. **Forecast** (forecast.md, before any run): where an error is most likely.
2. **On paper**, from the equations and before reading section 9: (a) a bound for the remainder of a Taylor step of Phi' = A(theta) Phi with A a trigonometric polynomial; (b) how an approximate Schur form gives a rigorous count of multipliers outside the circle and a rigorous bound of the resolvent there, with every defect carried; (c) an upper bound of the largest eigenvalue of a Hermitian ball matrix from an approximate eigenbasis; (d) how the cells of theta and of the resolvent's angle must overlap so that no point is missed. Then compare with Lemmas T, Q and L. t5 read the three lemmas and found them right: look for what is not in them.
3. **A second implementation**: your own script solver/inner_conv/review_mode_ball.py that does not import mode_cut_ball.py, for the head: matrices, steps, monodromy, count and resolvent bound in balls, by another route than theirs (for example another step method or a Krawczyk-type enclosure, and a winding count of det(z - M) instead of the Schur form). At J = 20 or 30 with N = 41, compare monodromy (balls overlap), count and |R| with theirs. State what the two share.
4. **The trusted float64 majorants** of mode_tail.py: which numbers of (**) come from them, how large their rounding can be, and whether 1 + 1e-12 per operation holds for the longest sum. Redo the three largest contributions in balls.
5. **The open hypotheses.** H2 speaks of the profile's radius 1.37e-20 only: (a) bound on paper what a change of omega by the same radius does to the monodromy and to the left side of (**); (b) the same for the harmonics above the stored 131. If either is a few lines, write it as a lemma and say so; if not, say what is missing. Do the same reading for H1 and H3 and state in one sentence each what still has to be proved.
6. **Planted faults** in copies of the program, by --mutate of a runner script of your own, each with exit 1 or a refused count: the coupling k_J <- h_(J+1) with the wrong sign, the last cell of theta left out, a multiplier moved across the circle after the Schur form, the 1 - delta factors dropped, omega changed by 1e-6. Say which the program's own checks do not catch.
7. **Verdict:** if t5's run closes, which status word does the count deserve, and under which named hypotheses?

**Rules of evidence.** Planted truth first. A control's exit 1 counts only if its output shows the right line and the unmutated run exits 0.

**Deliverables:** proof/A_all_modes_ball_review.md (at most 120 lines, verdict first, numbered findings with a severity), solver/inner_conv/review_mode_ball.py with its data file, REPORT.md with text changes for main's notes. Do not edit mode_cut_ball.py or section 9: report a defect with a diff. The second solution's center is ~/in361b (read only) or the path in ~/out361cert/start.txt and forecast.md's commands.

**Memory.** At most 5 GB in all, 4 processes, no single run over 20 minutes. No solver builds. Stop at 5 hours.

If the permission check declines a command, stop that line of work and write it in the report. Do not try the same thing in another form.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/wballrev` on branch `wip/i361-ball-review`, made from commit 296bee7dc. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch 296bee7dc..HEAD -o ~/outballrev/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/outballrev/<name>.log 2>&1 &` and wait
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
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/outballrev/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since 296bee7dc`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 5 hours from your start. Write `date -u` to `~/outballrev/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/outballrev/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
- Before your report, run `check_csv_makers.py` (every CSV you add must be named in a tracked script, with the command that writes it) and `make_doc_index.py write`. Say in the script if it needs an 80-bit `np.longdouble`:
  ARM Macs have only 64 bits, so such a script must stop there with a message.
- If the permission check declines a command, stop that line of work and write it in the report. Do not try the same
  thing in another form.
