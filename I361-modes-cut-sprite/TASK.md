# Task: a bound on the cut of the mode monodromy that uses the computed propagators, sharp enough for solution 2 (#361, P13 of notes/PROOF_QUEUE.md)

You run on a Fly sprite for t5, the coordinator of choptuik-large-d. The issue text is in ~/out361ehh/issue.md.

**Where it stands.** The count of growing modes of the second solution at D = infinity (3 growing, 5 with the two shifts) is numerical evidence. proof/A_all_modes_tail.md bounds the change E of the monodromy M when the system is cut at power J and harmonic N, and its review (proof/A_all_modes_tail_review.md) shows that the bound does not reach the margin: 2.3e-11 in the plain scaled l2 norm, against 3.5e-11 at J = 126 at best. But the review's direct test finds the block E_hh about 1e6 times smaller than its bound. The bound multiplies norms of whole propagators and then pays |C||C^-1| = 4e9. Both losses come from the method.

**The idea to work out** (check each step yourself; if one is wrong, say so and repair it or stop):
1. In y' = A(theta) y with layers (h_j, k_j), only the entry k_j <- h_(j+1) goes down in power. So the block A_ht from the tail j > J into the head has one nonzero entry, k_J <- h_(J+1), and E_hh is an integral over s of the column g(s) = Phi_J(pi, s) e_(k_J), times the coefficient, times the tail's h_(J+1)(s) that the head's data drives. g(s) is small in the low powers and can be computed.
2. The count needs only this (homotopy, Gohberg and Sigal; Lemma 1 of the tail note): on the circle |z| = r, z - M_0 - tE is invertible for t in [0, 1], M_0 = M_J plus zero. With the resolvent of the computed head, a bound on the spectral radius or on any one norm of (z - M_0)^-1 E does it. Take the norm after the resolvent has been applied to g(s) and after the rows A_th(r) Phi_J(r, 0) have been formed, so that no condition number of a weighted norm appears, and no mode has to be split off (the pair 2.207 +- 1.187 i is then no problem: finding F4).
3. The tail's own propagator needs only the crude weighted log norm of the tail note (its decay is fast), with H2 replaced by the certificate's radius (1.37e-20 at rho = 1/36) and H3 by the proved decay 0.80 beyond power 130 (review, section 4).
4. The same for the harmonics beyond N: E_N is an integral of Phi_J(pi, s) A_N(s) Phi_J(s, 0) with the entries beyond N small, bounded after the resolvent, not by norms of propagators.
5. Between the nodes in s and z: a proved allowance (a derivative bound per cell), not a sample.

**Read first:** the two notes above; proof/A_all_modes_second.md sections 1 to 7 and "The second solution"; solver/inner_conv/{mode_tail.py, review_mode_tail.py, mode_second.py, mode_margin_check.py}. You may import from them; say what you share.

Input: ~/in361b/centre_36_m131.json (the second solution's centre at rho = 1/36, read only).

**Steps**
1. **Forecast** (forecast.md, before any run): the bound you expect at J = 64, 80, 96, 112, the smallest J that passes, and where the idea may fail.
2. **The lemma** with its proof, in the note, every constant derived.
3. **Planted truth.** (a) A small system with the same structure and a known monodromy: the bound holds and is within 100 of the truth. (b) The real system: monodromy at J = 120 against J_0 = 40, 48, 56, 64; the new bound must lie above every measured block and nearer than the old one. (c) A planted change of the size of mode_margin_check.py's that moves the count must be refused by your criterion.
4. **The numbers for solution 2:** the criterion's left side for J = 64 to 126 and N = 81 to 121, its parts, the smallest J and N that pass with a factor 10 to spare. The same for solution 1 (its count at D = infinity is certified by another program, proof/A_all_modes.md, so this is a test).
5. **What a certificate needs:** the precision of the head's monodromy (its error enters the same criterion), the size of the matrices, and the time of one theta step with python-flint at 128 bits at that J (measured on one step), so the total on 12 threads. No long run.
6. **Status:** which of H1 to H4 remain with your bound, one line each.

**Rules of evidence.** Planted truth first. At least three `--mutate=` controls with exit 1 (for example: the bound halved, the entry k_J <- h_(J+1) left out, the resolvent left out). Every script finishes in minutes. Float64 is fine for this step: call it numerical evidence.

**Deliverables:** proof/A_all_modes_cut.md (at most 150 lines, verdict first), solver/inner_conv/mode_cut.py, its table solver/inner_conv/data/mode_cut.csv, REPORT.md with text changes for the other notes. Do not edit the other programs or notes.

**Memory.** At most 5 GB in all, 4 processes, no single run over 20 minutes. No solver builds. Stop at 6 hours.

**Memory.** At most 5 GB in all, 4 processes, no single run over 20 minutes. No solver builds. Stop at 6 hours.

If the permission check declines a command, stop that line of work and write it in the report. Do not try the same thing in another form.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/w361ehh` on branch `wip/i361-modes-ehh`, made from commit 0014e096b. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch 0014e096b..HEAD -o ~/out361ehh/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/out361ehh/<name>.log 2>&1 &` and wait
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
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/out361ehh/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since 0014e096b`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 6 hours from your start. Write `date -u` to `~/out361ehh/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/out361ehh/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
- Before your report, run `check_csv_makers.py` (every CSV you add must be named in a tracked script, with the command that writes it) and `make_doc_index.py write`. Say in the script if it needs an 80-bit `np.longdouble`:
  ARM Macs have only 64 bits, so such a script must stop there with a message.
- If the permission check declines a command, stop that line of work and write it in the report. Do not try the same
  thing in another form.
