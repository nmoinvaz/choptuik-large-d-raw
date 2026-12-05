# REPORT: #1081, the c1check claims that do not hold at the excited zeros (t5, 2026-12-05, 00:43 to 00:58 UTC)

Machine: Fly sprite, 8 CPUs; every command under `nice -n 10`, one process at a time, none over 1 min. Python 3.14.4
(`~/venv`). Worktree `~/w1081b` at main 9d7ad239, changes uncommitted. Nothing committed, pushed or posted. One API call
(raw-repo folder lookup, 404; `api_calls.txt`), so 3 of 50 with the two of the earlier run. Evidence is my earlier run
`~/out1081` (logs in `~/out1081/logs`, called `logs/` below). No hp build, no hpkernel.

## 0. Result

| item | status |
|---|---|
| 1. false claims corrected | 4 places edited: `A_lemmas_M.md` 916-972, `c1_tol` docstring, `fixed_point_guards.sh` (2 comments), `step5_inventory.py` (1 comment) |
| 2. finding 5's code option | not applied; one sentence as an open choice (`A_lemmas_M.md:971`) |
| 3. checks | `theorem_A5` 28 of 28, `step5_inventory.py check` 0 unlisted, selftest PASS; extra lints pass (§4) |
| code unchanged | AST with docstrings blanked is identical for both `.py` files; `.sh` differs only in comment lines (§4) |

`changes.patch` is `git diff` of the worktree: the 4 text edits and finding 2's refreshed `fixed_point_guards.log` (3 lines
added, 1 changed; the log was already in the worktree; the patch applies to HEAD with `git apply --cached --check`).

**The new text cites raw `I1081-t5/logs/...`, a folder that does not exist** (API call: 404). Until the 23 files of `~/out1081/logs`
named in §3 and `scripts/` are pushed there, the citations dangle. I cannot push (no credentials).

## 1. What was false, and the evidence

Task numbers checked against `logs/` (printed values are `c1check`'s two digits; ratios and radii are `scale_scan.py`'s, in
`logs/scan2_*.txt`; `scripts/check_quoted.py` re-reads every one: 124 of 124 agree, 6 of 6 planted changes caught, §4).

`nov` control (smallest excess of an off-centre point over the centre set before inflation; exit 3 = does not fire):

| centre | h | inflation | fires | smallest excess | / h | log (`logs/`) |
|---|---|---|---|---|---|---|
| fundamental | 1.1e-9 | 1e-11 | yes | 3.7e-10 | 0.335 | stored `lemmas_M_runs/c1check_M3_cert_nov.log` |
| fundamental | 1e-11 | 1e-12 | yes | 3.4e-12 | 0.335 | `c1_fund_h11_nov.log` |
| fundamental | 1e-13 | 1e-14 | yes | 3.2e-14 | 0.322 | `c1_fund_h13_nov.log` |
| excited 1 | 1e-9 | 1e-11 | yes | 3.1e-10 | 0.309 | `c1_exc1_h9_nov.log` |
| excited 1 | 1e-11 | 1e-12 | yes | 3.1e-12 | 0.307 | `exc1_h11_new_nov.log` |
| excited 1 | 1e-13 | 1e-14 | **no, exit 3** | 0 | 0 | `c1_exc1_h13_nov.log` |
| excited 2 | 1e-9 | 1e-11 | yes | 2.1e-10 | 0.213 | `c1_exc2_h9_nov.log` |
| excited 2 | 1e-11 | 1e-12 | yes | 2.1e-12 | 0.207 | `exc2_h11_new_nov.log` |
| excited 2 | 1e-12 | 1e-13 | **no, exit 3** | 0 | 0 | `c1_exc2_h12_nov.log` |
| excited 2 | 1e-13 | 1e-14 | **no, exit 3** | 0 | 0 | `c1_exc2_h13_nov.log` |

Cause: the centre set's radius r_c (`scan2_<centre>_h1e-9.txt`, JSON line, `.rows[row].r_c`) does not shrink with h.

| centre | r_c row 1 | row 6 | row 9 | row 11 | smallest column entry |
|---|---|---|---|---|---|
| fundamental | 3.7e-15 | 6.1e-14 | 4.9e-13 | 4.2e-12 | 0.335 |
| excited 1 | 3.2e-14 | 7.0e-13 | 3.1e-12 | 1.1e-11 | 0.309 |
| excited 2 | 6.9e-14 | 2.0e-12 | 9.6e-12 | 3.1e-11 | 0.213 |

- Fundamental r_c is the same to six digits at h = 1.1e-9, 1e-9, 1e-11, 1e-13 (row 11: 4.17801e-12 in all four).
- Excited 2, h = 1e-12: smallest displacements 1e-12 × 2.87 and 1e-12 × 10.5 at rows 9, 11 sit below r_c = 9.6e-12, 3.1e-11;
  the excess is 0 against the uninflated set, so no tolerance, 0 included, fires the control.
- Margin at h = 1e-11: 3.35, 3.07, 2.07 times the inflation 0.1 h (fundamental, excited 1, excited 2).
- Fundamental h = 1e-13 (`c1_fund_h13_nov.log`, `scan2_fund_h1e-13.txt`): row 11 `centre OUT`, `exC0` = 1.86e-13, the same
  1.86e-13 at 1.1e-9, 1e-9, 1e-11 (spread 5e-6 relative); in at 1e-11 and up because tol 1e-12 exceeds it
  (`c1_fund_h11_nov.log`). Moved points' smallest excess by row 1, 6, 9, 11: 3.2e-14, 6.7e-14, 1.8e-13, 8.9e-13.

Reproduce one number (all of these print from `logs/`):
`grep -E 'smallest excess|every off-centre|^exit|centre OUT' logs/c1_fund_h13_nov.log` and
`sed -n 's/^JSON //p' logs/scan2_exc2_h1e-9.txt | jq -c '{exN_over_h, r_c: (.rows|map_values(.r_c)), Vmin: (.rows|map_values(.Vmin))}'`.

## 2. Every changed sentence

### 2.1 `proof/A_lemmas_M.md` 916-972 (old: 8 lines 916-923; new: 57 lines; one hunk)

| old sentence | verdict | new |
|---|---|---|
| "…lies in the saved sets inflated by 10⁻¹¹." | true only at h = 1.1e-9; the next sentences then say the inflation is `c1_tol(h)` | "inflated by `c1_tol(h)`: 10⁻¹¹ at h = 1.1×10⁻⁹, and 0.1 h from h = 10⁻¹³ to 10⁻¹⁰ (10⁻¹² at the excited zeros' h = 10⁻¹¹)"; the later sentence of the same content is dropped |
| "With the derivative columns dropped (`--mutate=nov`), all eight off-centre points fall outside while the centre stays inside, so the control discriminates." | true at the certificate's h = 1.1e-9 (stored log: centre in at all 4 rows); false at the fundamental h = 1e-13 (row 11 centre OUT); the verdict never reads the centre | "…the verdict is that every off-centre point falls outside the centre set… At the certificate's h = 1.1×10⁻⁹ all eight points fall outside at every row and the centre stays inside (`lemmas_M_runs/c1check_M3_cert_nov.log`), so the control discriminates there." Last paragraph: the verdict does not use the centre; row 11 at h = 1e-13 is out by 1.9×10⁻¹³ (`c1_fund_h13_nov.log`, `scan2_fund_h1e-13.txt`), absorbed from h = 10⁻¹¹ up (`c1_fund_h11_nov.log`); "The verdict rests on rows 1, 6 and 9", smallest excesses 3.2×10⁻¹⁴, 6.7×10⁻¹⁴, 1.8×10⁻¹³; row 11's moved points are outside by at least 8.9×10⁻¹³ |
| "Dropping the columns moves a point out of its set by at least 0.3 h" | false at excited 2 (0.213, 0.207) and, for any centre, a point leaves the set only past r_c | table of r_c; table of the 10 runs; "The smallest excess is 0.335 h at the fundamental centre, 0.31 h at excited 1 and 0.21 h at excited 2 for h = 10⁻⁹ and 10⁻¹¹ (0.322 h at the fundamental centre for 10⁻¹³), so 3.4, 3.1 and 2.1 times the inflation 0.1 h at h = 10⁻¹¹, and not at least 0.3 h at every centre" |
| "so the mutation fires at h = 10⁻⁹, 10⁻¹¹ and 10⁻¹³ (`step5_inventory.py`: `cover_M3_h11_*`, `cover_M3_h13_*`)" | true only at the fundamental centre (the step runs `--x=$P3`) | "So the mutation fires at the fundamental centre for h = 10⁻⁹, 10⁻¹¹ and 10⁻¹³ (… run that centre), and at the excited centres for h = 10⁻⁹ and 10⁻¹¹ but not at 10⁻¹³ (excited 2: not at 10⁻¹² either; excited 1 at 10⁻¹² was not run)… The excited zeros' coverings of record are over p̂ ± 10⁻¹¹ (§7.1), where it fires at both." |
| "…and does not with the fixed 10⁻¹¹ at h = 10⁻¹¹ (#1081)." | true | kept, with the three logs (exit 3 at all three centres) |
| "The centre trajectory alone is enclosed to about 4×10⁻¹² at |u| = 27 (`c1check_M3_cert*.log`)." | true (r_c row 11 = 4.2e-12) | folded in: "The printed set radius of `c1check_M3_cert*.log` is r_c plus the inflation (row 11: 1.42×10⁻¹¹ = 4.2×10⁻¹² + 10⁻¹¹)" |
| (none) | finding 5's option | `A_lemmas_M.md:971`: "An open choice, not applied: `nov` could also require the centre inside at every row, which would make `cover_M3_h13_c1check_nov` exit 3 and raise `C1_HMIN` to about 2×10⁻¹², where 0.1 h absorbs the centre's error." |

Status word added: "numerical evidence" ("double precision, not rigorous: numerical evidence"). No novelty claim.

### 2.2 `solver/proof/lemma6b1_cover_M.py`, `c1_tol` docstring (479-491)

Old: "Dropping the derivative columns moves a point out of its set by at least 0.3 h (rows 1, 6, 9, 11 at M = 3, h = 1e-13 to
1.1e-9, x1 at row 1 the smallest), and the double-precision error of y+ over the clean sets is at most 6.5e-15 (M = 5,
row 11). So the inflation is 0.1 h, capped at C1_TOL: …"

New: the 0.3 h sentence is replaced by the per-centre minima (0.335, 0.309, 0.213 h at row 1), the r_c condition, where nov
fires and where not, "no inflation fires it", "2.1 to 3.4 times below the excess where nov fires", and the nov verdict not
testing the centre (out at row 11 by 1.9e-13 at h = 1e-13, absorbed by 0.1 h only from h = 1.9e-12). It points to
`A_lemmas_M.md` for the logs. "x1 at row 1 the smallest" is dropped: I checked it only for the excited centres (their
h = 1e-13 logs show x1±h inside at row 1 only), not the fundamental one. The rest of the docstring is kept word for word.

### 2.3 `solver/proof/fixed_point_guards.sh`

| line | old | new |
|---|---|---|
| 9-10 | "…so --mutate=nov fires at the excited zeros' h = 1e-11 and down to h = 1e-13 (#1081); with the earlier fixed 1e-11 it does not fire at 1e-11" | "…fires at the excited zeros' h = 1e-11 and at the fundamental zero's down to h = 1e-13 (#1081); with the earlier fixed 1e-11 it does not fire at 1e-11. At the excited zeros it does not fire at 1e-13 (excited 2: nor at 1e-12): the centre set's radius does not shrink with h" |
| old 126-128 | "(h = 1e-13 and below: step5_inventory's cover_M3_h13_* and cover_M3_h11_*)" | "step5_inventory's cover_M3_h11_* and cover_M3_h13_* run the fundamental centre at 1e-11 and 1e-13. Below 1e-13 c1_tol is 1e-11 again and nothing fires. At the excited centres the control does not fire at 1e-13 (proof/A_lemmas_M.md)" |

"and below" was false: guard 6's own first control prints c1_tol(5e-14) = 1e-11, and 0.335 h < 1e-11 there. The 7 `expect`
lines and every label are unchanged, so `fixed_point_guards.log` needs no regeneration.

### 2.4 `solver/proof/step5_inventory.py` 288-290 (comment)

Added one sentence: "At the excited centres it fires at 1e-11, not at 1e-13 (proof/A_lemmas_M.md)." The old comment ("on the
fundamental centre… fires there") is true; it invites reading it as covering the excited centres. Line count +1 (no other
file cites a line of this file).

## 3. Sweep and what I left alone

`git grep -n -E "c1_tol|c1check|C1_HMIN|C1_TOL|0\.3 ?h|0\.1 ?h|centre stays|1e-13|10⁻¹³"` over `*.md *.py *.sh *.tex *.txt`,
filtered to c1check context.

| hit | decision |
|---|---|
| `lemma6b1_cover_M.py:30-32` "(1e-11, the earlier fixed value, fails the control at h <= 1e-11)" | true at all 3 centres (exit 3: `c1_fund_h11_nov_c1tol1e11.log`, `exc1_h11_new_nov_c1tol1e-11.log`, `exc2_h11_new_nov_c1tol1e-11.log`) |
| `lemma6b1_cover_M.py:476` `C1_HMIN` comment "no mutation can fire" below 1e-13 | true: tol 1e-11 against 0.335 h < 3.4e-14 |
| `proof/A_M_review.md:263-266` "centre stays inside, as it must (`c1check_nov.log`)" | describes the review's run at h = 1.1e-9; true there (stored log) |
| `notes/EXCITED_REVIEW_1079.md:253-266, 502` | records finding 10 at h = 1e-11 and "a tolerance proportional to h would restore it" / "Done in #1081": true at 1e-11 |
| `solver/proof/check_la_sites.py:98` "c1_tol(h) of 1e-14 or more" | true (the minimum is 1e-14 at h = 1e-13) |
| `step5_inventory.py` step docs "(exit 0 at h = …)" | true; steps run the fundamental centre |
| `review_1079/c1_control.sh:2-4` | states h = 1e-9 control; true |
| `README.md`, the papers, `notes/PRECISION_SURVEY.md` | no claim of this kind |

Not editable by me: the coordinator's closing comment on #1081 (7409198002) carries "fires at 1e-9, 1e-11 and 1e-13" (no
credentials). It needs a correcting comment. Files the new text cites, to copy into raw `I1081-t5/` (README first line
`# I1081-t5: …`, then `python3 make_index.py`): from `~/out1081/logs`: `c1_fund_h11_nov.log`, `c1_fund_h13_nov.log`,
`c1_exc1_h9_nov.log`, `exc1_h11_new_nov.log`, `c1_exc1_h13_nov.log`, `c1_exc2_h9_nov.log`, `exc2_h11_new_nov.log`,
`c1_exc2_h12_nov.log`, `c1_exc2_h13_nov.log`, the three `*_c1tol1e*` logs (12 logs), and the 11 `scan2_*.txt`: 23 files, with
`m5_new.log` (read by `check_quoted.py` for the docstring's 6.5e-15) 24 files, 31 KB.

## 4. Checks (all from `~/w1081b`)

| check | command | result | log (`~/out1081b/logs/`) |
|---|---|---|---|
| `check_numbers.py` checks that read an edited file | `python -c 'import check_numbers as C; …C.theorem_A5()'` (the only one that mentions `A_lemmas_M`, `lemma6b1_cover_M`; imports no hpkernel) | 28 of 28 pass; shifting each by one unit: 28 of 28 rejected; one pinned phrase removed from the text: 1 failure | `check_numbers_theorem_A5.txt` |
| `step5_inventory.py check` | `cd solver/proof && python step5_inventory.py check` | exit 0: 67 stored JSONs are step outputs, 21 are not regenerated, 0 unlisted; 33 NOTE lines (outputs with no stored counterpart); output identical before and after | `step5_inventory_check_{before,after,after2}.txt` |
| `step5_inventory.py selftest` | same, `selftest` | SELFTEST PASS | `step5_inventory_selftest_after.txt` |
| guard 6's `c1_tol` control | `PY=~/venv/bin/python ONLY='^6 c1_tol' bash fixed_point_guards.sh` | `c1_tol: 1e-11 1e-11 1e-12 1e-14 1e-11`, as expected | `guard6_c1_tol_after.txt` |
| code unchanged | `scripts/ast_same.py OLD NEW` (AST, docstrings blanked); `.sh` non-comment lines `cmp` | `lemma6b1_cover_M.py` SAME, `step5_inventory.py` SAME, `.sh` identical; control (`C1_TOL_REL` 0.1 → 0.2) DIFFERENT | `ast_same.txt` |
| prose width | `python3 wrap_prose.py proof/A_lemmas_M.md` | 15 over-long lines before and after, none in my text | `wrap_before.txt` |
| `proof_status_lint.py` (extra) | `python proof_status_lint.py` | 0 listed | `proof_status_lint_after.txt` |
| `check_la_sites.py` (extra) | `cd solver/proof && python check_la_sites.py` | 0 left, 0 stale | `check_la_sites_after.txt` |
| every quoted number against the logs | `scripts/check_quoted.py --selftest` | 124 of 124 agree; 6 of 6 planted changes (a cell, a verdict, a ratio, an r_c, a column, a log name) caught | `check_quoted.txt` |

One check_quoted item first failed: I asked exC0 to agree at 1e-6 relative; it agrees at 5e-6. The text quotes 1.9e-13 (two
digits), so I compare at two digits. No quoted number was changed to make it pass.

## 5. Not done, and why

| item | why |
|---|---|
| `check_numbers.py` full run and `--selftest` | the selftest imports hpkernel (Rust build, not allowed); I ran the one check that reads the edited files |
| push of the raw folder, correcting comment on #1081 | no credentials |
| a `check_numbers.py` item for the new numbers | needs code; the numbers live in raw files not yet pushed. `scripts/check_quoted.py` is the producing script for now |
| excited 1 at h = 1e-12; any rerun at another rtol | not run |
| `mutations_M.py --all`, a fresh `fixed_point_guards.sh` run | unneeded: no code or label changed (the 3-line log is the earlier run's) |

## 6. Discrepancies

1. **r_c at the excited zeros' h = 1e-11 is larger than at my other h.** The h = 1e-11 rows use the stored I1079 rays; the
   others use my rays. Row 11 r_c: 1.34e-11 vs 1.15e-11 (excited 1), 3.36e-11 vs 3.11e-11 (excited 2); the printed "set radius"
   1.44e-11 in `exc1_h11_new_nov.log` is 1.34e-11 + 1e-12. Within each family r_c is constant in h (my excited rays at 1e-9, 1e-13
   (excited 1) and 1e-9, 1e-12, 1e-13 (excited 2) agree to 5 digits). The table in the new text gives my 1e-9 rays.
   No verdict changes.
2. **The "double-precision error" of the centre (1.9e-13) is an attribution, not isolated.** Evidence: constant over four h,
   largest at row 11 (the longest path), `exC0` per `c1check`'s centre excess. No rerun at another rtol, and `eta_c` (7.0e-13, the
   sup-norm distance to the validated midpoint) is a different measure. The text says it, as the task did.
3. **The earlier report's estimate of excited 2's threshold, "about 3e-12", is not in the text.** Runs only bracket it between
   1e-12 and 1e-11 (excited 1: below 1e-11).
4. **Raw folder does not exist** (§0). The numbers meet AGENTS.md's "in a file with a script" only once it is pushed.
5. Not mine, seen again: `step5_inventory.py` `est` = 5 min for `cover_M3_c1check`; measured 14 s (earlier finding 7).

## 7. What each number is

| kind | numbers |
|---|---|
| bound (ball arithmetic from the stored sets) | r_c, set radii, R_full |
| estimator (double-precision path of `lemma6b1_estimate_M`, DOP853 rtol 1e-12; `c1check` says "NOT rigorous, a control") | every excess, the excess/h ratios, `exC0`; printed to 2 digits by `c1check`, 3 by `scale_scan.py`; no ± attached |
| cross-check | `check_quoted.py` re-reads the logs; it shares the logs with the text, so it checks transcription only. Whether the double path agrees with the validated column is the `rel` column of `scan2_*.txt`, from the earlier run (≤ 3.0e-6 at h = 1.1e-9; an upper bound on the C¹ remainder, not a measurement) |
| derived | "from h = 1.9e-12" and "about 2e-12" = 1.9e-13 / 0.1; an estimate from `exC0` being constant in h at four h, not run at 1e-12 |

## 8. Files

`REPORT.md`, `changes.patch`, `scripts/check_quoted.py`, `scripts/ast_same.py`, `logs/` (§4), `api_calls.txt`, `TASK.md`,
`run.log`. Worktree: 5 modified files, uncommitted.
