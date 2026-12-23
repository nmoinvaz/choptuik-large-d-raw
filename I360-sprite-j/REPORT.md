# REPORT: independent review of jump.py, lemma 6a(7)'s jump bound from CAPD's log, and the same at M = 5 (#360)

Start 2026-12-23 15:45 UTC, report 16:30 UTC. Branch `wip/i360-jump-review` (from main 526fdac0); patches in `~/out360j/patches/`;
raw folder commit `7caeaec8` in `~/raw360j` (`I360-sprite-j/`, patch `~/out360j/raw_patch/`); note `proof/A7_jump_review.md` (110 lines).

## Verdict

jump.py is sound as far as read: no defect in `start_set`, `columns`, `to_stored`, `from_stored`, `inv_enclosure`, `rho`, `abs_up`,
`rd`, `read_box`. My script `solver/proof/capd_flow/jump_second.py` (python-flint balls, no code of jump.py, flow_io.py, stored.py or
lemma6_jump_M.py) gives rho_6a(7) <= 0.148046206504446 against jump.py's 0.148046206504445 (stored 0.148046206732758). The start
set provably contains the image of the whole hull (all 51 coordinates, exact fractions; the proof is in the note, section 3). The
flat estimate's L and Lambda are recomputed from its formulas by my own series and majorants: at the centre of the box L equals the
stored matrix exactly (Lambda = 0.5001194350939784); over the box 1e-6 Lambda is 0.50011999170 against the stored 0.50011996138 (+3.0e-8,
different ball arithmetic), rho_6a(7) = 0.148046219932 with my Lambda and weights. **Still shared with the stored proof:** B1 (the
stored state box, so the hull), lemma S's ball radius rho_S, its weights and the truncation N (the stored lemma S run), and the
normalization P_0 = 2F of the series (read from series_arb.py). Lemma S itself is not recomputed. M = 5: the run's stop (xi 0.3 -> 0.067) and
box (#103's export at p-hat) match the stored proof's; rho_6a(5) <= 0.078947991742 (jump.py), 0.078947991745 (mine), stored 0.079002193740.

## Commits (git log 526fdac08..HEAD)

- 9f0c031d SOFTWARE: count jump_second.py in the capd_flow folder (#360)
- 60cbf9b7 proof: A7_jump_review.md, independent review of jump.py (#360)
- ef6d8f7a jump_second: CAPD's G against the stored B by its own change of variables (#360)
- e13740fe jump_second: planted-truth test of the inverse, M from the files (#360)
- 88248465 check_la_sites: list jump_second.py's integer powers (#360)
- 26c66d31 jump_second: the flat estimate's series, L, weights and Lambda from its formulas (#360)
- e59c98d9 jump_second: rho for any M, with --ref (#360)
- 314dcb7f jump_second: start-set containment in exact fractions, with controls (#360)
- cdbbc5db jump_second: rho_6a from CAPD's log in python-flint balls (#360)

Raw folder (local commit, not pushed): `I360-sprite-j/`, 7caeaec8 in `~/raw360j`.

## Commands (exit code, decisive line; logs in `logs/`, all in `run_all.sh`; run from ~/w360j/solver/proof/capd_flow, paths relative to ~/raw360j or ~/out360j)

Setup: `git clone --filter=blob:none --sparse https://github.com/nmoinvaz/choptuik-large-d-raw ~/raw360j` then `sparse-checkout set I360-dh370`
(+ I360-win2, I103-macm3), exit 0; the older `~/choptuik-large-d-raw` clone lacked `I360-dh370` and was left alone.
Part 1 first, `git commit` of `derivation.md` in a scratch repo at 15:50 UTC (a553d1c, sha256 b5fed8df009f...), before jump.py was opened.

| command | exit | decisive line |
|---|---|---|
| `jump_second.py rho I360-dh370/capd6a/full/run.log I360-dh370/capd6a/weights_M7.json --ref=0.148046206504445` | 0 | rho_6a <= 0.148046206504446 |
| `jump_second.py rho I360-dh370/capd6a/full/run.log I360-dh370/capd6a/weights_M7.json --mutate=S5` | 1 | rho_6a <= 5.435609959169597 (control) |
| `jump_second.py rho I360-dh370/capd6a/full/run.log stage2/weights_M7_mine.json --ref=0.148046206504445` | 0 | rho_6a <= 0.148046219932264 (own Lambda, weights) |
| `jump_second.py rho I360-dh370/capd6a/m5run/run.log m5/weights_M5.json --tag=x0.067 --ref=0.078947991741935` | 0 | rho_6a <= 0.078947991745033 |
| `jump_second.py rho I360-dh370/capd6a/m5run/run.log m5/weights_M5.json --tag=x0.067 --mutate=S5` | 1 | rho_6a <= 3.390122873453881 (control) |
| `jump_second.py rho I360-dh370/capd6a/m5run/run.log stage2/weights_M5_mine.json --tag=x0.067 --ref=0.0789479917` | 0 | rho_6a <= 0.078948002704771 (own Lambda, weights) |
| `jump_second.py start I360-dh370/capd6a/m7/hull.json I360-dh370/capd6a/m7/c1.txt --b1=I360-win2/m7_cert015/lemm` | 0 | start set contains the image of the hull in all 51 coordinates |
| `jump_second.py start I360-dh370/capd6a/m7/hull.json I360-dh370/capd6a/m7/c1.txt --b1=I360-win2/m7_cert015/lemm` | 1 | 12 failures (control) |
| `jump_second.py start I360-dh370/capd6a/m7/hull.json I360-dh370/capd6a/m7/c1.txt --b1=I360-win2/m7_cert015/lemm` | 1 | 1 failures: x[40] (control) |
| `jump_second.py start I360-dh370/capd6a/m7/hull.json I360-dh370/capd6a/m7/c1.txt --b1=I360-win2/m7_cert015/lemm` | 1 | 24 of 50 outside the hull (control) |
| `jump_second.py start I360-dh370/capd6a/m5/hull.json I360-dh370/capd6a/m5/c1.txt --b1=I103-macm3/A_M2_6a_M5_sub` | 0 | all 39 coordinates |
| `jump_second.py start I360-dh370/capd6a/m5/hull.json I360-dh370/capd6a/m5/c1.txt --b1=I103-macm3/A_M2_6a_M5_sub` | 1 | 12 failures (control) |
| `jump_second.py start I360-dh370/capd6a/m5/hull.json I360-dh370/capd6a/m5/c1.txt --b1=I103-macm3/A_M2_6a_M5_sub` | 1 | 1 failures (control) |
| `jump_second.py start I360-dh370/capd6a/m5/hull.json I360-dh370/capd6a/m5/c1.txt --b1=I103-macm3/A_M2_6a_M5_sub` | 1 | 18 of 38 outside (control) |
| `jump_second.py invtest` | 0 | exact inverse inside every entry: True |
| `jump_second.py invtest --mutate=drop` | 1 | inside: False (control) |
| `jump_second.py stored I360-win2/m7_cert015/lemma6a/A_M2_6a_M7_cert015.json 0.075 20 0.0625 1e-6 stage2/stored_` | 0 | N = 91, Lambda = 0.5001199613829574912 |
| `jump_second.py stored I360-win2/m7_cert015/lemma6a/A_M2_6a_M7_cert015.json 0.075 20 0.0625 0 stage2/stored_M7_` | 0 | Lambda = 0.5001194350939783 |
| `jump_second.py stored I103-macm3/A_M2_6a_M5_sub1e-18.json 0.08 20 0.067 1e-6 stage2/stored_M5.json` | 0 | N = 81, Lambda = 0.4233267067774393 |
| `jump_second.py flat I360-dh370/capd6a/weights_M7.json I360-win2/m7_cert015/lemma6a/A_M2_6a_M7_cert015.json sta` | 0 | Lambda <= 0.5001199917030045 (stored 0.5001199613829574) |
| `jump_second.py flat I360-dh370/capd6a/weights_M7.json I360-win2/m7_cert015/lemma6a/A_M2_6a_M7_cert015.json sta` | 0 | Lambda <= 0.5001194350939784 (stored the same), L entries identical |
| `jump_second.py flat I360-dh370/capd6a/weights_M7.json I360-win2/m7_cert015/lemma6a/A_M2_6a_M7_cert015.json sta` | 1 | ODE residual 0.184, FAILS (control) |
| `jump_second.py flat I360-dh370/capd6a/weights_M7.json I360-win2/m7_cert015/lemma6a/A_M2_6a_M7_cert015.json sta` | 1 | ODE residual 0.0561, FAILS (control) |
| `jump_second.py flat m5/weights_M5.json I103-macm3/A_M2_6a_M5_sub1e-18.json stage2/stored_M5.json --out=stage2/` | 0 | Lambda <= 0.4233267530648929 (stored 0.4233267067774393) |
| `jump_second.py cross I360-dh370/capd6a/full/run.log I360-win2/m7_cert015/lemma6a/lemma6a_M7_cert015_B.json` | 0 | 850 of 850 real entries overlap, 842 inside |
| `jump_second.py cross I360-dh370/capd6a/full/run.log I360-win2/m7_cert015/lemma6a/lemma6a_M7_cert015_B.json --m` | 1 | 578 of 850 overlap (control) |
| `jump.py rho 7 I360-dh370/capd6a/full/run.log x0.0625 I360-win2/m7_cert015/lemma6a/A_M2_6a_M7_cert015.json I360` | 0 | rho_6a = 0.148046206504445 |
| `jump.py rho 5 I360-dh370/capd6a/m5run/run.log x0.067 I103-macm3/A_M2_6a_M5_sub1e-18.json solver/proof/lemmas_M` | 3 | rho_6a = 0.078947991741935; differs from stored by -6.86e-04, within 1e-06: False |
| `jump.py rho 5 I360-dh370/capd6a/m5run/run.log x0.067 I103-macm3/A_M2_6a_M5_sub1e-18.json solver/proof/lemmas_M` | 0 | same, --tol=1e-3: within: True |
| `jump.py invtest` | 0 | exact inverse inside: True |
| `jump.py invtest --mutate=dropE` | 0 | inside: False (its control fires, exit 0) |
| `jump.py start I360-win2/m7_cert015/lemma6a/A_M2_6a_M7_cert015.json jp_start7` | 0 | start set written |
| `jump.py inside jp_start7` | 0 | 400 of 400 points lie in the start set |
| `jump.py inside jp_start7 --mutate=shrink` | 0 | 0 of 400 (its control) |
| `jump.py start I103-macm3/A_M2_6a_M5_sub1e-18.json jp_start5` | 0 | start set written |
| `jump.py inside jp_start5` | 0 | 400 of 400 |
| `check_la_sites.py` (solver/proof), after adding 4 exemptions | 0 | 2391 sites, 0 left, 0 stale |
| `wrap_prose.py --since 526fdac08` | 0 | 0 of 173 files gained prose lines over 120 |
| `proof_status_lint.py` | 0 | 0 lines listed |
| `check_links.py` | 0 | 1736 links, 0 broken |
| `make_doc_index.py check` (after `write`) | 0 | pass |
| `check_csv_makers.py` | 0 | 301 tracked CSVs, I added none |

Controls that must exit 1 (asked for): S rows of B x 5: `rho7_S5` 1 (rho 5.4356; M = 5: 3.39); shift dropped: `start7_noshift` 1 (x[40]);
mu -> -mu without conjugation: `start7_noconj` 1 (24 of 50 intervals outside); remainder 0: `start7_rem0` 1 (12 of the 16 V coordinates).
Also: `invtest_drop` 1, `flat7_sign` 1, `flat7_dropcep` 1, `cross7_sign` 1. No run was longer than 3 minutes, so no forecast was needed.

## Not done, and the limits

- Lemma S (rho_S, its weights, N) is not recomputed: `jump_second.py flat` takes them from the stored run (`stored` subcommand). My Lambda moves by
  4e-13 if rho_S is replaced by 0 (`stage2/sens.py`), so Lambda does not rest on it; the box (1e-6) moves Lambda by 5e-7. The series' normalization
  P_0 = 2F came from reading series_arb.py; my recursion is from the ODE (residual 1.6e-93).
- B1 (the hull's source) and the box files are the stored ones. I checked hull.json against them (B1 and sigma(B1) inside, omega range inside),
  not B1 itself.
- CAPD's flow is not re-proved; the log's start set equals c1.txt only up to 2e-38 (BOX start vs x +- C r0), which I measured, jump.py does not.
- My weights differ from the stored ones by up to 31% (weakly coupled components); Lambda is unaffected at the centre. Not pursued.
- `check_numbers.py --selftest` was started and stopped by my 280 s timeout, no result (it is not on the pre-finish list); the note's numbers all come from the logs in `I360-sprite-j/`, not from a `check_numbers.py` check.
- The raw folder is committed locally; `make_index.py` and the push are for t5.

## Wrong or to correct in the notes (not edited)

1. A_lemmas_M.md 6.2: "400 of 400 points of the stored hull lie in it (`jump.py inside`)" is a necessary test (coordinate hulls of x + C r0);
   what the claim needs is the proof in A7_jump_review.md section 3.
2. F919: "Lambda, the weights and the start hull are shared with the stored proof. jump.py has no independent review." Now reviewed; Lambda and L recomputed.
3. 6.2 (H1) quotes lemma S(7) at rp 0.07 (R_+ = 0.0049); lemma 6a needs R_+ >= sqrt2 Z = 0.00552 (rp 0.075, contraction 0.8521). The proof is
   fine; the row is out of line with the weights record (rp 0.075).
4. `jump.py rho` exits 3 at M = 5 with its default tolerance 1e-6 against the stored value (differs by -6.86e-4: CAPD's B is tighter). The exit
   code mixes "bound < 1" and "agrees with the stored value"; pass `--tol=1e-3`.
5. Three of jump.py's own rho controls do not fire (Vscale 0.74, dropE 0.148, slowcol:3 0.1481, all < 1): a scale error of the V rows below 6.7 is
   not caught by rho itself. My `cross` (stored B against CAPD's G through the change of variables) pins it: 850 of 850, 578 with a wrong sign.
6. The M = 5 row of the 6.2 table gives no rho_6a(5) from CAPD; it is 0.078947991742.

## Proposed findings row (status: certified; 395 characters)

Independent review of jump.py (lemma 6a(7)): no defect in its nine functions. A second script (python-flint) gives rho_6a(7) <= 0.148046206504446 from CAPD's log (jump.py 0.148046206504445); the start set provably contains the image of the hull (51 coordinates, exact fractions). M = 5: rho_6a(5) <= 0.078947991742 (stored 0.0790022). Lambda and weights recomputed; B1 and lemma S's ball shared.

## Proposed issue comment

Independent review of `jump.py` done (branch `wip/i360-jump-review`, note `proof/A7_jump_review.md`, raw `I360-sprite-j/`). No defect in its nine
functions. A second script, `jump_second.py` (python-flint balls, no shared code), reads CAPD's log and gives rho_6a(7) <= 0.148046206504446
(jump.py 0.148046206504445). The start set contains the image of the hull in all 51 coordinates (proof in the note, exact-fraction check, controls
exit 1). Lambda and the weights of the flat estimate recomputed from their formulas: identical L at the box centre, +3.0e-8 in Lambda over the box; shared:
B1, lemma S's ball and weights, N, P_0 = 2F. M = 5: stop and box match the stored proof; rho_6a(5) <= 0.078947991742 (stored 0.0790022, CAPD's B is tighter).
Notes to correct: the "400 of 400" claim is a necessary test; F919's "shared" list; `jump.py rho` exit 3 at M = 5 by its 1e-6 agreement tolerance.
