# Task: an independent review of the cone condition for every D >= 200 (#89, P10 and P12 of notes/PROOF_QUEUE.md)

You run on a Fly sprite for t5, the coordinator of choptuik-large-d. You wrote none of this work. The issue text is in ~/out89conerev/issue.md. Your worktree starts from the branch under review, wip/i89-cone-range (9d704989c).

**The claim** (proof/A_finite_D.md section 6, solver/inner_conv/cone_range.py): for every real e = 1/(D - 2) in (0, 1/198] and every solution in the ball of the certificate's box that holds e, sup |c| <= m, e m^2 <= 0.011661 < rho = 41/1024 and |Y(0, 1)| >= 2.719. So the theorem of proof/A_all_spacetime.md section 5 (the certified solution is a spacetime) applies to the whole family.

**Read first:** proof/A_finite_D.md, proof/A_all.md sections 1, 2 and 7 (the equations, the norm, the boxes), proof/A_all_spacetime.md sections 3 to 5 (Proposition 3b and what the theorem needs), proof/A_finite_D_review.md section 3. Read cone_range.py only after step 2.

**Inputs**, read only: ~/in89cone (box1p, box2p, box3p: poly.json, join logs, samples) and ~/in361box4/join (box 4). The author's logs are in ~/out89cone.

**Steps**
1. **Forecast** (forecast.md, before any run): where an error is most likely.
2. **On paper.** Derive from the equations, before reading the code: (a) a bound of |c| for the center over an interval of e, with the powers above the window; (b) the change of c, Z, P and E when Y and omega move by at most r in the certificate's norm, with E free; (c) why a self-map and a contraction in a ball of E give existence and uniqueness there without continuity along a segment; (d) that the certificate's radius r is in the norm |dY| + |dw| with weights rho^p: trace it through nk_point.py and nk_box.py join, which the author did not; (e) that sup |c| on the domain the theorem needs is bounded by the norm (Proposition 3b), and that e m^2 < rho is the condition there, not a weaker or a different one. Each constant that comes out larger than the code's is a finding.
3. **A second implementation**: your own script solver/inner_conv/review_cone_range.py, importing neither cone_range.py nor c_change_89.py, in python-flint balls. Do whole intervals of e, not points: at least the first and the last interval of each of the four boxes with your own window, and the whole of box 4 with your own splitting. Compare m, e m^2 and |Y(0, 1)| with data/cone_range.csv.
4. **Reading Y(0, 1).** The theorem needs the center amplitude not to vanish. Check which harmonic and which normalization it needs, and that the bound is of that number.
5. **Planted faults**, each with exit 1, in copies of cone_range.py, by `--mutate` of a runner script of your own: the tail beyond the window dropped, e1 = e/(1 - e) replaced by e, the Lipschitz constant halved, the interval's width of e left out (the midpoint used), r taken 1e12 times too small at rscale 1e6, one coefficient of the center changed by 1e-3. Say which the program's own checks do not catch.
6. **The gap between runs.** The statement is about the later centers (box1p to box3p); main's records data/nk_box1.json to nk_box3.json are of earlier runs. t5 measured on another machine that the centers of boxes 1 and 3 of both runs agree to 7e-17 in the norm's coefficients without weights; for box 2 the earlier polynomial is not at hand. With that, does the claim hold for the solutions of main's records of boxes 1 and 3? Say what is missing for box 2.
7. **Verdict:** does the claim stand as written, and with which status word?

**Rules of evidence.** Planted truth first. A control's exit 1 counts only if its output shows the right line and the unmutated run exits 0. Every script finishes in minutes.

**Deliverables:** proof/A_finite_D_cone_review.md (at most 120 lines, verdict first, numbered findings with a severity), solver/inner_conv/review_cone_range.py with its data file, REPORT.md with text changes for main's notes. Do not edit cone_range.py or its section: report a defect with a diff.

**Memory.** This sprite has 8 GB in all: at most 5 GB for you, 4 processes, no single run over 20 minutes.

**Memory.** At most 5 GB in all, 4 processes, no single run over 20 minutes. No solver builds. Stop at 5 hours.

If the permission check declines a command, stop that line of work and write it in the report. Do not try the same thing in another form.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/w89conerev` on branch `wip/i89-cone-review`, made from commit 9d704989c. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch 9d704989c..HEAD -o ~/out89conerev/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/out89conerev/<name>.log 2>&1 &` and wait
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
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/out89conerev/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since 9d704989c`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 5 hours from your start. Write `date -u` to `~/out89conerev/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/out89conerev/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
- Before your report, run `check_csv_makers.py` (every CSV you add must be named in a tracked script, with the command that writes it) and `make_doc_index.py write`. Say in the script if it needs an 80-bit `np.longdouble`:
  ARM Macs have only 64 bits, so such a script must stop there with a message.
- If the permission check declines a command, stop that line of work and write it in the report. Do not try the same
  thing in another form.
