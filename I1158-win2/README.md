# I1158-win2: the audit's long units (the 34 stored files dh370 skipped as over 30 minutes), rerun at main on win2

Machine win2 (Core Ultra 7 265K, 20 threads, 95 GB, Windows 11), runner t2b (account claude-me).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1158 (the order is win2's row of t5's comment, 2026-12-04 02:22 UTC).

- `audit-long/`: the run, its tools, results and new outputs, and the rows to add to `I1158-dh370/audit/audit.tsv`; its README is the record.

Result (4 Dec 2026): the 34 files, 14 units, at main 983dd23b: 7 equal, 27 differ with no verdict change; the causes (stored run cut or resumed,
the #1159 la switch, a key added since) and the controls are in `audit-long/README.md`.
