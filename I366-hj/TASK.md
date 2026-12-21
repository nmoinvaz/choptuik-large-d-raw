# Task: scope (H-J) below ln n₀ = 73.89 (#366), choptuik-large-d

**Why.** Theorem B(1)'s chain (proof/B_chain.md) uses Lemma J (§14), whose hypothesis (H-J) needs the light-cone-gauge
solution of Lemma LC on the segment (1, x*], x* = (ν*)^{1/2}. Lemma J is certified only from the full-mode record at
ln n₀ = 73.89. Below that, the chain runs Lemma LC in arc mode, which covers only the sector |x| ≤ n^0.3, and x*/n^0.3 =
u*^{1/2} n^{0.2} grows without bound (about 750 at ln n₀ = 45). So the chain below 73.89 has no (H-J): the B8 side holds
from 45 (findings F784, F800), but the chain needs another proof of (H-J). proof/B8_arc_review.md §10 and
notes/P7_scope.md §7 item 6 state the gap.

**This is a scoping task, not a proof.** Steps:
1. Read B_chain.md §13 and §14, proof/B8_constants.md, proof/B5_inner.md (B5(1)'s bounds), B8_arc_review.md §10 and
   P7_scope.md 4.4.7. Say exactly what Lemma J uses on (1, x*]: which quantity, which bound, at which points, and where
   in `b8m_lcj.py` it is read.
2. List at least two routes to (H-J) on (n^0.3, x*] for ln n₀ from 45 to 73.89, for example: B5(1)'s bounds on that
   segment; the full-mode Lemma LC run at a lower ln n₀; a separate continuation from n^0.3 to x*. For each, say what is
   already certified, what is missing, and its cost (code to write, runs and their times).
3. A numerical probe, `solver/proof/hj_probe.py`: at ln n₀ = 45 and 50, evaluate the quantity Lemma J needs on (n^0.3,
   x*] next to what each route gives (numerical evidence, not a certificate), with a `--mutate=` that must fail and a
   planted case with a known answer. Forecast its numbers before running it.
4. A decision: which route to try first, and the smallest run that would show it fails.

Write `proof/HJ_scope.md` with these four parts and the status word of each statement. Edit only `proof/HJ_scope.md`
and the new `solver/proof/hj_probe.py`.

## How you work (read first)

You run headless on a Fly sprite (x86-64 Linux, 8 cores) for t5, the coordinator of choptuik-large-d. Read AGENTS.md
first and follow it. You have no GitHub credentials and no `gh`: you cannot push or post, and t5 copies your branch to
GitHub and posts for you.

- Your worktree is `~/w366j` on branch `wip/i366-hj`, made from origin/main. Commit at each step that works and at least every
  10 minutes, and after each commit run `git format-patch origin/main..HEAD -o ~/out366j/patches/`. The sprite can restart
  without warning and kill you, so anything not committed can be lost.
- Python: `~/venv/bin/python` (python-flint 0.9.0, FLINT 3.6.0, mpmath 1.3.0, numpy). At most 4 processes, all under
  `nice -n 10`. Run anything longer than 2 minutes as `nohup nice -n 10 ... > ~/out366j/<name>.log 2>&1 &` and wait on its
  log. Your shell's background jobs die after 2 hours.
- Raw data: `~/raw366j` is a shallow sparse clone of choptuik-large-d-raw with `I366-mac` checked out, read only. Add a folder with `git -C ~/raw366j sparse-checkout add <folder>`. Never write into it; your outputs go in `~/out366j/`.
- Edit only the files your task names. Never edit README.md or the papers. If a note or a log says something wrong,
  report it; do not fix it unless the task says to.
- Commit messages: a title of at most 72 characters (count it), with a prefix the repository's history uses (`proof:`,
  `notes:` or the script's name), a body of 1–3 sentences, no attribution lines, and no mention of AI.
- Every number you quote comes from a file a script wrote. Read times from `date -u`. Say what each ± is.
- Every new check must be able to fail: give it a `--mutate=` that makes it fail, run that, and give the exit code.
- Before a run longer than 10 minutes, write its forecast (time and result) in `~/out366j/forecast.md`, then score it.
- Cap: 3 hours from your start. Write `date -u` to `~/out366j/start.txt` first. At the cap, commit what works, write the
  report and stop.
- Finish by writing `~/out366j/REPORT.md`: the verdict first; then the branch's commits; each command you ran, with its
  exit code and its decisive line; what is not done; anything wrong in the notes; a proposed findings row (at most 400
  characters, with its status word from AGENTS.md); and a proposed issue comment.
