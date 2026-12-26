# Task: last review of solution 2's count of growing modes (#361, P13)

You run on the cloud machine choptuik-sprite1 for t5, the coordinator of choptuik-large-d. Read AGENTS.md first and follow it. You wrote none of what you review. Be a skeptical referee: assume there is an error until each step has been rederived.

**What is claimed.** proof/A_all_modes_cut.md at commit 7e7214203: the second echoing solution at D = infinity has exactly three growing modes besides the two shifts, counted with multiplicity. It rests on two ball-arithmetic counts of the multipliers of the monodromy M (five outside the circle Re lambda = -0.1, four outside Re lambda = 0.5) and on lemmas by hand. Two reviews exist (A_all_modes_cut_review.md, A_all_modes_cut_review2.md); they did not cover sections 9 (Lemma Crop), 10.4, 10.5, 12 (H1), 13 (Lemma I), 14 (second circle) and 15 in their present text. Those are yours.

**Work, in this order.**
1. Section 13, Lemma I, both directions. Write your own proof first, then compare. Look hardest at: the space the modes live in and whether a physical growing mode could lie outside it; multiplicity and Jordan chains; the map lambda -> nu = -exp(lambda pi/omega) on the strip -omega < Im lambda <= omega, and modes with the other parity in the echo (nu against -nu); whether the exact modes 0, 1, 2 have the sign stated.
2. Section 12, H1: the Dyson series and its constant K_n, that it converges for the true solution and not only for the center, Lemma Mom and Lemma gamma, compactness of M, the Riesz projection under the perturbation from head to full system.
3. Section 9, Lemma Crop, and sections 10.4 and 10.5: which statement the two ball runs really use, and whether the envelope of Lemma H2x holds for the true solution.
4. Section 14.3, step by step: five and four multipliers give exactly three growing modes besides the shifts. In particular that lambda = 0 lies between the circles, is simple, and that lambda = 1 takes one dimension and lambda = 2 is counted among the three.
5. The program: `--circle` in solver/inner_conv/mode_cut_ball.py (commit "count at another circle on the same stored steps"): what depends on r and what was read from the stored steps of the first run. Rerun by yourself what is cheap: `plant` with a multiplier moved across the second circle, and `ball_ident_check.py` with its mutations. The two runs' logs are ~/outballrev2/go2.log (first) and ~/outballrev3/circle.txt (second); compare every number of the table in 14.2 with them. Do not rerun the two ball runs (hours).
6. One count of your own, in floating point, by code that shares nothing with mode_cut*.py or ball_ident_check.py: the multipliers of the second solution's monodromy with modulus above exp(-0.1 pi/omega), from the center (~/in361b/centre_36_m131.json, read only) and the linearized equations derived by yourself. It must give five, with rates 0, 1, 2 and 2.207 +- 1.187 i, and a planted wrong term must change it.

**Verdict.** For each step one of: holds as written; holds with a repair, which you write out; a gap, with the exact sentence that fails. Do not soften a gap. Do not edit A_all_modes_cut.md: t5 passes your findings on.

**Deliverables:** proof/A_all_modes_cut_review3.md, at most 170 lines, the verdict first; solver/inner_conv/ball_final_review.py with your own checks and at least three mutations that must fail; a CSV for the numbers you quote if there are more than ten.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/wballrev3` on branch `wip/i361-ball-review3`, made from commit 7e7214203. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch 7e7214203..HEAD -o ~/outballrev3/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/outballrev3/<name>.log 2>&1 &` and wait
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
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/outballrev3/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since 7e7214203`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 7 hours from your start. Write `date -u` to `~/outballrev3/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/outballrev3/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
- Before your report, run `check_csv_makers.py` (every CSV you add must be named in a tracked script, with the command that writes it) and `make_doc_index.py write`. Say in the script if it needs an 80-bit `np.longdouble`:
  ARM Macs have only 64 bits, so such a script must stop there with a message.
- If the permission check declines a command, stop that line of work and write it in the report. Do not try the same
  thing in another form.
