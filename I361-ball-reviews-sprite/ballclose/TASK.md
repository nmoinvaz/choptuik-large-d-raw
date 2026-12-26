# Task: close the gaps of the ball-arithmetic count of solution 2's growing modes (#361, P13 of notes/PROOF_QUEUE.md)

You run on a Fly sprite for t5, the coordinator of choptuik-large-d. The issue text is in ~/outballclose/issue.md. Your worktree starts from the branch wip/i361-ball-review (9e48ee1d0): the program (solver/inner_conv/mode_cut_ball.py), its note (proof/A_all_modes_cut.md, section 9 above all) and an independent review of both (proof/A_all_modes_ball_review.md).

**The state.** The criterion (**) of the note bounds the change of the monodromy by the parts left out of a head of 80 powers and 101 harmonics, so that the count of growing modes is the head's: five multipliers outside the unit circle for solution 2 at D = infinity, two of them gauge. The review found the method right and two items missing from the budget. With both, the left side is at most 8.6e-3 against 1. The count stays *conditional* on H1, on H2 for sums weighted by e^(sigma |mu|) and for harmonics above 131, and on H3's envelope. t5's full run in balls is under way elsewhere; you do not repeat it.

**Read first:** proof/A_all_modes.md, A_all_modes_tail.md, A_all_modes_cut.md, the review, then proof/A_all_second.md and A_all_second_nk.md (the certificate of solution 2: its weighted norm, kappa_o, kappa_f, the radii).

**Steps**
1. **The program.** Take the review's F1 (entries_delta in place of max(e1 - e0, 0), in mode_cut_ball.py cmd_profile and mode_cut.py cmd_logprofile), F2 (Lemma Omega: a line a_Omega in (**), with the constant computed in balls) and F3 (the center's sha256 and omega stored in the profile's cache; run refuses a mismatch). Give each a control that must fail: the old slack must come out below the exact matrix, omega changed by 1e-6 must be refused. The reassembly must work from an existing step file and cache, since t5 will apply it to the finished run: write the exact commands.
2. **H2, on paper and in balls.** The certificate gives |x - center| <= r in a norm with weights over powers and harmonics, the far harmonics included. Derive from it a bound for Sum_mu e^(sigma |mu|) |delta Y_(mu, j)| rho^j for every sigma the note uses (up to 0.75), at every power, for harmonics up to 131 and beyond. If the certificate's weights grow too slowly for sigma = 0.75, find the largest sigma they carry, and show whether (**) still closes with that sigma (the shift of the contour is a free choice: a smaller one costs a factor in a_1 and a_Delta; compute it). State it as a lemma with its proof.
3. **H3's envelope.** Replace "0.8 per power, times 2e4" by a proved envelope for Y, c, W, Z and G at powers above 128, in the units each is used in: the certificate's norm has weights in the power too, so the same lemma may give it. If not, say which inequality is missing.
4. **H1.** Write the statement with its proof: the evolution family on the weighted space (existence, continuity, Phi(t, s) Phi(s, r) = Phi(t, r), the bound by the logarithmic norm) and the compactness or the essential radius of the monodromy, so that "multipliers outside the circle" is a finite count and the homotopy argument is allowed. Use textbook theorems by name with their hypotheses checked; the unbounded part is the diagonal one.
5. **The float64 majorants** (review sections 3 and 7): either redo the ones that carry the budget in balls (a_1, a_Delta, d and Delta of tail_terms), or state precisely what is trusted.
6. **Section 9 and the status table** rewritten to the new state: what is proved, what is computed in balls, what is trusted, what stays a hypothesis. No status word higher than the weakest link allows: t5 decides on *certified* after another reader.

**Rules of evidence.** Planted truth first. A control's exit 1 counts only if its output shows the right line and the unmutated run exits 0. Another agent will check your proofs, so write each step out.

**Deliverables:** the two programs, proof/A_all_modes_cut.md sections 7 and 9 (and a new section for the lemmas), REPORT.md. The center is ~/in361b/centre_36_m131.json (read only). The review's outputs are in ~/outballrev.

**Memory.** At most 4 GB in all, 3 processes, no single run over 20 minutes; a Lean agent shares this sprite. Stop at 7 hours.

If the permission check declines a command, stop that line of work and write it in the report. Do not try the same thing in another form.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/wballclose` on branch `wip/i361-ball-close`, made from commit 9e48ee1d0. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch 9e48ee1d0..HEAD -o ~/outballclose/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/outballclose/<name>.log 2>&1 &` and wait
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
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/outballclose/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since 9e48ee1d0`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 7 hours from your start. Write `date -u` to `~/outballclose/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/outballclose/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
- Before your report, run `check_csv_makers.py` (every CSV you add must be named in a tracked script, with the command that writes it) and `make_doc_index.py write`. Say in the script if it needs an 80-bit `np.longdouble`:
  ARM Macs have only 64 bits, so such a script must stop there with a message.
- If the permission check declines a command, stop that line of work and write it in the report. Do not try the same
  thing in another form.
