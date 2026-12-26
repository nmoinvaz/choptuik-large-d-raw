# Task: do the tensor-type (gravitational-wave) perturbations of the critical solution decay at large D? (#361, P13)

You run on a cloud machine for t5, the coordinator of choptuik-large-d. Read AGENTS.md first and follow it.

**The question.** The echoing solution has exactly one growing spherical mode for every D >= 1114 (proof/A_all_modes_box.md, A_all_modes_energy.md). Nothing here says that a non-spherical perturbation decays. notes/DIRECTION_REVIEW.md 2.1 names the cheapest sector: perturbations of tensor type on the sphere S^n, n = D - 2 >= 3, angular number l >= 2. A scalar field has no source of tensor type, so they decouple. Porto Veronese and Gundlach (arXiv:2209.08404) find numerically that waves of this kind decay in D = 5. Nobody in our notes has a number for them. notes/L2_MODE.md is about the scalar-type l = 2 sector: a different one, do not touch it.

**t5's start. Not reviewed: rederive each step, and say first if one fails.**
1. *One wave equation.* With R_mu nu = kappa d_mu phi d_nu phi, a tensor perturbation h_ij = r^2 psi(t, r) T_ij, T_ij a transverse traceless harmonic on S^n with Laplacian -(l(l + n - 1) - 2), gives delta R_ij = 0 and hence
   box_2 psi + (n / r) (D r . D psi) - l(l + n - 1) / r^2 psi = 0
   on the fixed background: the equation of a massless test field of angular number l. (Kodama-Ishibashi's tensor equation, with no source.) Check it with sympy against the linearized Ricci tensor for one explicit tensor harmonic (e.g. on S^3, l = 2) with alpha(t, r), a(t, r) free and phi(t, r) in the background equations.
2. *The variables of proof/A_all.md section 1.* The background's own scalar field obeys the l = 0 case, which is there the pair (Y, Z) with c. Derive the pair for psi = r^l chi with even chi, in tau and u = e x^2, at finite e = 1/n and at e = 0. The angular term carries l(l + n - 1)/r^2: at e = 0 with l fixed only l n / r^2 stays. Expect: the mode equation h = K_l(lambda) h with the background's c and E as known fields, no perturbed constraint, and A, B of solver/inner_conv/mode_count.py with shifted diagonals.
3. *What must come out.* (a) l = 0: lambda = 0 with the background field itself as the mode. (b) Flat background, c = 1: the regular solutions are homogeneous polynomials, so lambda = -l, -l - 1, -l - 2, ... at finite n (say first which of them survive at e = 0 in these variables). (c) Both controls must be able to fail: `--mutate=angular` (l(l + n - 1) replaced by l^2) and `--mutate=parity`.

**Work.**
1. Search notes/DIRECTION_REVIEW.md, L2_MODE.md, LIT_REVIEW.md, MODE_COUNT.md and matter/ first. Reuse solver/inner_conv/{conv.py, mode_probe.py, mode_count.py} and their stored states where they fit; name what you reuse.
2. A program solver/inner_conv/mode_tensor.py: `eqs` (the sympy checks), `flat`, `zero` (l = 0), `modes L D|inf` (the rightmost eigenvalues lambda with both signs of the half period, at two truncations in J and in M, with the last change as the error) and `count` (a winding number of det(1 - K_l) on Re lambda = -0.1 from Im 0 to omega, closed far to the right, float64: numerical evidence).
3. Table: the rightmost lambda for l = 2, 3, 4, 6, 10 and 20 at D = infinity and at D = 10000, 2002, 1114, 500, 200 for the first solution, and l = 2, 3 at D = infinity for the second. Write the forecast first: from the flat case, the size of the shift is of order one, so l = 2 is the case to watch. States: `conv.py zero first 46 0.05 3,7,13,17 --out=inf17.npz`, then `conv.py go inf17.npz 17:46:0.05:D --out=st` (seconds each).
4. If every rightmost lambda is well left of 0: look for a short proof for all l >= 2 (an energy or a comparison argument: the angular term is a positive potential, and the weight r^n favors decay; proof/A_all_modes_energy.md has the energy norm and its boundary term). A clean partial statement, for instance for l >= some l0, is worth more than a covered gap. If some lambda is right of 0: that is the finding. Then test it twice (more harmonics, another u-range) before you write it, and say so in the first line of the report.
5. A comparison at D = 5 with arXiv:2209.08404 is not part of this task; say in the note what it would need.

**Deliverables:** proof/A_all_modes_tensor.md, at most 180 lines, the verdict first and plain sentences before symbols; the program; `solver/inner_conv/data/mode_tensor.csv` (solution, D, l, lambda real and imaginary part, J, M, change in J, change in M). Status words: *checked symbolically* for the equation, *numerical evidence* for the rates, *proved* only for what you prove by hand. No claim that anything is new. Cite Kodama and Ishibashi and Porto Veronese and Gundlach from our notes; verify the entry by the arXiv listing if you can reach it, otherwise mark it *(unverified)*.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/wtensor` on branch `wip/i361-tensor-modes`, made from commit 39b2a7dac. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch 39b2a7dac..HEAD -o ~/outtensor/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, sympy, numpy). At most 4 processes, all
  under `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/outtensor/<name>.log 2>&1 &` and wait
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
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/outtensor/forecast.md`, then score it.
- Before you finish, run from the root: `wrap_prose.py --since 39b2a7dac`, `proof_status_lint.py`,
  `check_links.py`, `make_doc_index.py check`, and `check_la_sites.py` in solver/proof. Each must exit 0. A literal |
  inside a table cell must be written \| even in a code span.
- Cap: 7 hours from your start. Write `date -u` to `~/outtensor/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/outtensor/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
- Before your report, run `check_csv_makers.py` (every CSV you add must be named in a tracked script, with the command that writes it) and `make_doc_index.py write`. Say in the script if it needs an 80-bit `np.longdouble`:
  ARM Macs have only 64 bits, so such a script must stop there with a message.
- If the permission check declines a command, stop that line of work and write it in the report. Do not try the same
  thing in another form.
