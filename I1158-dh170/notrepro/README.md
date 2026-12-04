# I1158-dh170/notrepro: the audit's 11 "not reproducible" files, their commands found or their rows written

Machine: dh170 (Fedora, i7-7700, python 3.14.10, numpy 2.5.4, python-flint 0.9.0). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1158
Code under test: origin/main 640c3ee6 (worktree `~/Source/choptuik-1158nr`, branch `wip/i1158-notrepro`). Order: t5's hc after the
#1157 check. Source of the list: `I1158-dh370/audit/audit.tsv`, status `not reproducible` (11 rows, all under `solver/proof/`).

## Criteria (written before the refine reruns; what was done earlier is listed under "Done before this file")

**Where I look for a command, per file:** the message and diff of the commit that added it (`git log --diff-filter=A`), the metadata
of the JSON it belongs to (`history[i]`: `p_in`, `mode`, `mixed`, `steps`), the notes that cite it (`proof/*.md`, `notes/`), the
script's own usage text and signature.

**Found** = a command line whose every argument is recorded in one of those places, with the start point taken from a stored
`p_in`, and whose stored header values (iteration count, modes, mixed flag, step counts) are the ones that command's first
iteration prints. A command that I assemble from the script's signature and a stored `p_in` counts as found only if the rerun below
passes; otherwise it is reported as a candidate and the file keeps its row.

**Rerun** = one process, `nice -n 10`, `OPENBLAS_NUM_THREADS=1`, `timeout 1800`, in a private `git archive` tree of main's `solver/`,
so no stored file is overwritten (the refine centres are inputs and stay as they are). Python as the audit's.

**Pass** = the audit's comparison, `audit_run.compare` of `I1158-dh370/audit`: JSON leaves equal as text, ignoring time keys; log
text equal line by line after times are removed. Zero differing lines or leaves; a difference is listed with its size and cause and
is not rounded away. The plan logs are compared byte for byte.

**Controls (each must fire):** `compare_rerun.py selftest` shows (a) a stored log against itself equal, (b) the same log with one
digit of one `p_out` changed differs, (c) a stored JSON with one `Dg` digit changed differs, (d) a wrong start `--p` (one digit of
`p_in` changed) in a short M = 3 run reproduces neither the log nor the JSON.

**For a file with no command:** one row in the note that cites it, saying whether it is a stored input or a historical record and why
it cannot be rerun, and what, if anything, I could check about it (a recomputation from stored data is disclosed as that and not
called a rerun). No certificate output changes.

**Plan logs (`certify_M.py plan --centre=...`):** rerun against every refine centre; a match is byte equality of the 10 printed
lines. A difference in the Schur complement `S` is checked against `S` computed exactly (arb, 300 bits) from the same stored `Dg`,
with a planted control: the real M = 5 `Dg` with its outer block replaced so that `S` equals a chosen matrix; the exact path must
return the chosen matrix, and the float64 path's error on it is reported.

## Done before this file (disclosed)

- The `plan` command was run on all seven refine centres to find which one the two plan logs came from (`plan/`). The byte
  comparison rule was fixed by the obvious choice, not by a prior statement. The exact-`S` check was made after seeing that M = 5
  differs; it is an explanation, not a criterion.
- The b3 logs were recomputed from the stored JSONs in an inline snippet before the b3 criterion above was written; the script is
  now `b3_derive.py` and was rerun after.

## Files

See `VERDICT.md` (verdict, findings, criteria against results, mistakes) and its tree of this folder. The criteria above were not
changed after the refine reruns; the corrections to `VERDICT.md` made before pushing are to its own statements of fact.
